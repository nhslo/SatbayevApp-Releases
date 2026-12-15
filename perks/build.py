#!/usr/bin/env python3
"""Build the legacy catalogue and the item index from independent JSON files."""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent
LANGS = {"ru", "kz", "en"}
ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LEGACY = {"id", "order", "name", "provider", "kind", "category", "regions",
          "price", "priceNote", "color", "logo", "url", "summary",
          "description", "includes", "benefits", "steps", "requirements"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"{path}: duplicate JSON key {key}")
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def labels(value):
    require(isinstance(value, dict) and set(value) == LANGS and
            all(isinstance(v, str) and v.strip() for v in value.values()),
            "Expected nonempty ru, kz and en labels")


def taxonomy(value):
    require(isinstance(value, dict) and set(value) == {"id", "title"},
            "Invalid category or region")
    require(isinstance(value["id"], str) and ID.fullmatch(value["id"]),
            "Invalid category or region ID")
    labels(value["title"])


def build():
    settings = read(ROOT / "settings.json")
    require(type(settings["version"]) is int and settings["version"] >= 1, "Invalid version")
    require(date.fromisoformat(settings["updated"]).isoformat() == settings["updated"],
            "Invalid catalogue date")
    categories = {}
    for path in sorted((ROOT / "categories").glob("*.json")):
        value = read(path)
        taxonomy(value)
        require(path.stem == value["id"], f"{path}: category filename mismatch")
        require(value["id"] not in categories, f"{path}: duplicate category")
        categories[value["id"]] = value
    order = settings["categoryOrder"]
    require(len(order) == len(set(order)) and set(order) == set(categories),
            "categoryOrder must list each category exactly once")
    regions = settings["regions"]
    for region in regions:
        taxonomy(region)
    region_ids = {r["id"] for r in regions}
    require(len(region_ids) == len(regions), "Duplicate region IDs")

    schema = read(ROOT / "schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    items, seen, orders = [], set(), set()
    for path in sorted((ROOT / "items").rglob("*.json")):
        item = read(path)
        errors = sorted(validator.iter_errors(item), key=lambda e: str(list(e.path)))
        require(not errors, f"{path}: " + "; ".join(e.message for e in errors))
        key = item["id"]
        cat = item["category"]
        require(cat in categories, f"{path}: unknown category")
        require(path == ROOT / "items" / cat / (key + ".json"), f"{path}: item path mismatch")
        require(key not in seen, f"{path}: duplicate ID")
        require(item["order"] not in orders, f"{path}: duplicate order")
        require(set(item["regions"]) <= region_ids, f"{path}: unknown region")
        for url in [item["url"], *item.get("sources", [])]:
            parsed = urlsplit(url)
            require(parsed.scheme == "https" and parsed.hostname and not parsed.username,
                    f"{path}: invalid HTTPS URL")
        logo = ROOT / item["logo"]
        require(logo.is_file() and logo.resolve().is_relative_to(ROOT / "logos"),
                f"{path}: missing or invalid logo")
        require(ElementTree.parse(logo).getroot().tag.split("}")[-1] == "svg",
                f"{path}: logo is not SVG")
        if "expiresAt" in item:
            require(date.fromisoformat(item["expiresAt"]) >= date.fromisoformat(settings["updated"]),
                    f"{path}: offer expired before catalogue date")
        seen.add(key)
        orders.add(item["order"])
        items.append(item)
    items.sort(key=lambda item: item["order"])
    shared = {"version": settings["version"], "updated": settings["updated"],
              "categories": [categories[key] for key in order], "regions": regions}
    # Keep the v1 mobile contract; richer editorial metadata stays in item files.
    legacy = {**shared, "perks": [{k: v for k, v in item.items() if k in LEGACY} for item in items]}
    index = {**shared, "items": [{"id": item["id"], "category": item["category"],
               "order": item["order"], "path": f"items/{item['category']}/{item['id']}.json"}
              for item in items]}
    return {"perks.json": legacy, "index.json": index}, len(items)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated files differ")
    args = parser.parse_args()
    try:
        outputs, count = build()
        stale = []
        for filename, data in outputs.items():
            path = ROOT / filename
            expected = encode(data)
            if args.check:
                if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                    stale.append(filename)
            else:
                path.write_text(expected, encoding="utf-8", newline="\n")
        require(not stale, "Regenerate stale files: " + ", ".join(stale))
        print(f"Validated {count} perks; catalogue {'up to date' if args.check else 'generated'}.")
    except (ValueError, OSError, KeyError, TypeError, ElementTree.ParseError) as exc:
        print(f"Perks error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
