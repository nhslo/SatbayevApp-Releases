#!/usr/bin/env python3
"""Validate the item files and build perks.json (v1 app contract) and index.json."""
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
LANGS = ("ru", "kz", "en")
ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

# Fields the released app reads as they are. Everything else is either folded
# into one of these by legacy() or stays in the item files only. `kind` is left
# out on purpose: without it the app labels a row with its category, so the
# label always matches the filter above the list.
LEGACY = ("id", "order", "name", "provider", "category", "regions",
          "price", "priceNote", "color", "logo", "url", "summary",
          "description", "includes", "benefits", "steps", "requirements")
DURATION = {"ru": "Срок: {}", "kz": "Мерзімі: {}", "en": "Term: {}"}
RENEWAL = {"ru": "Продление: {}", "kz": "Ұзарту: {}", "en": "Renewal: {}"}

PLACEHOLDER = re.compile(
    r"\b(?:todo|tbd|fixme|lorem|ipsum|placeholder|changeme|xxx+)\b|example\.(?:com|org)"
    r"|\{\{|<[a-z]+>|\?\?\?", re.I)
QUOTED = re.compile(r"«[^»]*»|“[^”]*”")
CYRILLIC = re.compile(r"[Ѐ-ӿ]")
NUMBER = re.compile(r"\d+(?:[\s .,]\d+)*")
DAY = re.compile(r"\b(\d{2})\.(\d{2})\.(\d{4})\b")
OPEN_ENDED = re.compile(r"бессрочн|навсегда|мерзімсіз|мәңгі|forever|unlimited|lifetime", re.I)

MAX_CATALOGUE = 1024 * 1024  # The app refuses larger downloads.
MAX_SVG = 24 * 1024
MAX_PNG = 64 * 1024
SVG_TAGS = {"svg", "title", "desc", "defs", "g", "path", "rect", "circle", "ellipse",
            "line", "polyline", "polygon", "linearGradient", "radialGradient", "stop",
            "clipPath", "use"}
SVG_SHAPES = {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon", "use"}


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
    raw = path.read_bytes()
    require(not raw.startswith(b"\xef\xbb\xbf"), f"{path}: remove the UTF-8 BOM")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path}: not UTF-8 ({exc.reason})") from exc
    require("�" not in text, f"{path}: broken characters")
    try:
        return json.loads(text, object_pairs_hook=unique)
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: {exc}") from exc


def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def day(value, what):
    """A strict YYYY-MM-DD date."""
    try:
        parsed = date.fromisoformat(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{what}: bad date {value!r}") from exc
    require(parsed.isoformat() == value, f"{what}: bad date {value!r}")
    return parsed


def taxonomy(value):
    require(isinstance(value, dict) and set(value) == {"id", "title"},
            "Invalid category or region")
    require(isinstance(value["id"], str) and ID.fullmatch(value["id"]),
            "Invalid category or region ID")
    title = value["title"]
    require(isinstance(title, dict) and set(title) == set(LANGS) and
            all(isinstance(v, str) and v.strip() for v in title.values()),
            f"{value['id']}: expected nonempty ru, kz and en titles")


def texts(item):
    """Every localized value as (field, {ru, kz, en}); list rows one by one."""
    for field, value in item.items():
        if not (isinstance(value, dict) and set(value) == set(LANGS)):
            continue
        if isinstance(value["ru"], list):
            sizes = {lang: len(value[lang]) for lang in LANGS}
            require(len(set(sizes.values())) == 1,
                    f"{field}: ru, kz and en have different lengths {sizes}")
            for index in range(sizes["ru"]):
                yield f"{field}[{index}]", {lang: value[lang][index] for lang in LANGS}
        else:
            yield field, value


def numbers(text):
    """Digits of a text without separators, so 3,999 and 3 999 match."""
    return sorted(re.sub(r"\D", "", n) for n in NUMBER.findall(text))


def check_texts(item):
    for field, value in texts(item):
        for lang, text in value.items():
            require(text.strip(), f"{field}.{lang}: blank text")
            require(text == text.strip() and "  " not in text,
                    f"{field}.{lang}: stray spaces")
            require(not PLACEHOLDER.search(text), f"{field}.{lang}: placeholder text")
        require(not CYRILLIC.search(QUOTED.sub("", value["en"])),
                f"{field}.en: not translated to English")
        words = re.findall(r"[^\W\d_]{2,}", QUOTED.sub("", value["ru"]))
        russian = sum(1 for word in words if CYRILLIC.search(word))
        require(russian < 3 or value["ru"] != value["kz"],
                f"{field}.kz: same text as Russian")
        found = {lang: numbers(text) for lang, text in value.items()}
        require(found["ru"] == found["kz"] == found["en"],
                f"{field}: numbers differ between languages {found}")


def site(url):
    """The registrable part of a host, good enough for the sites we link to."""
    return ".".join(urlsplit(url).hostname.split(".")[-2:])


def check_offer(item, updated):
    urls = [item["url"], *item["sources"]]
    for url in urls:
        parsed = urlsplit(url)
        require(parsed.scheme == "https" and parsed.hostname and "." in parsed.hostname
                and not parsed.username and " " not in url, f"invalid HTTPS URL {url}")
    require(site(item["url"]) in {site(url) for url in item["sources"]},
            "sources must include the official site of the offer")
    paid = item["price"] in ("discount", "student")
    require(not paid or "priceNote" in item, "a paid offer needs priceNote")
    if paid and not re.search(r"\d", item["priceNote"]["ru"]):
        require(item.get("priceUnknown"),
                "a paid offer needs a price, or priceUnknown: true")
    require(not (item.get("priceUnknown") and item["price"] == "free"),
            "priceUnknown makes no sense for a free offer")
    require(item["autoRenewal"] != "yes" or item["paymentRequired"] == "yes",
            "automatic renewal means a payment method is required")

    require(day(item["lastVerified"], "lastVerified") <= updated,
            "lastVerified is later than the catalogue date")
    ends = item.get("expiresAt")
    shown = {f"{y}-{m}-{d}" for d, m, y in DAY.findall(item["duration"]["ru"])}
    if ends:
        require(day(ends, "expiresAt") >= updated, "offer expired before the catalogue date")
        for lang in LANGS:
            require(not OPEN_ENDED.search(item["duration"][lang]),
                    f"duration.{lang} promises no end, but expiresAt is set")
        require(shown <= {ends}, "duration names another date than expiresAt")
    else:
        require(not shown, "duration names an end date, but expiresAt is missing")


def check_svg(path):
    raw = path.read_bytes()
    require(len(raw) <= MAX_SVG, f"{path.name}: SVG is larger than {MAX_SVG} bytes")
    require(b"<!DOCTYPE" not in raw and b"<!ENTITY" not in raw, f"{path.name}: DOCTYPE in SVG")
    try:
        root = ElementTree.fromstring(raw)
    except ElementTree.ParseError as exc:
        raise ValueError(f"{path.name}: broken SVG ({exc})") from exc
    require(root.tag == "{http://www.w3.org/2000/svg}svg", f"{path.name}: not an SVG")
    try:
        x, y, width, height = map(float, root.get("viewBox", "").replace(",", " ").split())
    except ValueError as exc:
        raise ValueError(f"{path.name}: viewBox is missing or invalid") from exc
    require(width > 0 and height > 0, f"{path.name}: empty viewBox")
    require(.8 <= width / height <= 1.25, f"{path.name}: viewBox must be close to a square")
    ids = {element.get("id") for element in root.iter()}
    shapes, fills = 0, set()
    for element in root.iter():
        tag = element.tag.split("}")[-1]
        require(tag in SVG_TAGS, f"{path.name}: <{tag}> is not allowed")
        shapes += tag in SVG_SHAPES
        for name, value in element.attrib.items():
            name = name.split("}")[-1]
            require(not name.lower().startswith("on"), f"{path.name}: event handler {name}")
            require(name != "href" or value.startswith("#"), f"{path.name}: external link")
            require(not re.search(r"javascript:|data:|https?:", value, re.I),
                    f"{path.name}: external content in {name}")
            for target in re.findall(r"url\(\s*['\"]?([^)'\"]*)", value):
                require(target.startswith("#") and target[1:] in ids,
                        f"{path.name}: bad reference {target}")
            if name in ("fill", "stroke") and value not in ("none", "currentColor"):
                fills.add(value.lower())
        if not path.name.endswith(".color.svg") and tag == "rect":
            covers = (float(element.get("width", "0").rstrip("%")) >= width and
                      float(element.get("height", "0").rstrip("%")) >= height)
            require(not covers, f"{path.name}: the app tints one-colour SVG files, "
                                "so a background turns into a solid square")
    require(shapes, f"{path.name}: nothing to draw")
    require(path.name.endswith(".color.svg") or len(fills) < 2,
            f"{path.name}: several colours, name the file *.color.svg")


def check_png(path):
    raw = path.read_bytes()
    require(raw[:8] == b"\x89PNG\r\n\x1a\n" and raw[12:16] == b"IHDR",
            f"{path.name}: not a PNG")
    require(len(raw) <= MAX_PNG, f"{path.name}: PNG is larger than {MAX_PNG} bytes")
    width = int.from_bytes(raw[16:20], "big")
    height = int.from_bytes(raw[20:24], "big")
    require(width == height and 144 <= width <= 512,
            f"{path.name}: PNG must be a square of 144 to 512 px")


def check_logos(root, used):
    files = {p.name: p for p in sorted((root / "logos").iterdir())}
    for name in sorted(used):
        require(name in files, f"missing logo {name}")
        (check_png if name.endswith(".png") else check_svg)(files[name])
    unused = sorted(set(files) - used)
    require(not unused, "unused logos: " + ", ".join(unused))
    contents = {}
    for name, path in files.items():
        twin = contents.setdefault(path.read_bytes(), name)
        require(twin == name, f"{name} repeats {twin}")


def legacy(item):
    """One offer in the v1 contract, with the terms old app versions would miss."""
    result = {key: item[key] for key in LEGACY if key in item}
    result["benefits"] = {
        lang: [*item["benefits"][lang], DURATION[lang].format(item["duration"][lang]),
               RENEWAL[lang].format(item["renewal"][lang])] for lang in LANGS}
    result["requirements"] = {
        lang: [row for field in ("eligibility", "verification", "requirements", "restrictions")
               for row in item.get(field, {}).get(lang, [])] for lang in LANGS}
    if "expiresAt" in item:
        result["until"] = item["expiresAt"]
    return result


def build(root=ROOT):
    settings = read(root / "settings.json")
    require(set(settings) == {"version", "updated", "categoryOrder", "regions"},
            "settings.json: unexpected or missing fields")
    require(type(settings["version"]) is int and settings["version"] >= 1, "Invalid version")
    updated = day(settings["updated"], "settings.json updated")

    categories = {}
    for path in sorted((root / "categories").glob("*.json")):
        value = read(path)
        taxonomy(value)
        require(path.stem == value["id"], f"{path}: category filename mismatch")
        categories[value["id"]] = value
    order = settings["categoryOrder"]
    require(len(order) == len(set(order)) and set(order) == set(categories),
            "categoryOrder must list each category exactly once")
    regions = settings["regions"]
    for region in regions:
        taxonomy(region)
    region_ids = {r["id"] for r in regions}
    require(len(region_ids) == len(regions), "Duplicate region IDs")

    schema = read(root / "schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    items, seen, orders, titles = [], set(), set(), set()
    for path in sorted((root / "items").rglob("*")):
        if path.is_dir():
            continue
        require(path.suffix == ".json", f"{path}: unexpected file")
        item = read(path)
        errors = sorted(validator.iter_errors(item), key=lambda e: str(list(e.path)))
        require(not errors, f"{path}: " + "; ".join(
            f"{'.'.join(map(str, e.path)) or 'item'}: {e.message}" for e in errors))
        key, cat = item["id"], item["category"]
        require(cat in categories, f"{path}: unknown category {cat}")
        require(path == root / "items" / cat / f"{key}.json", f"{path}: item path mismatch")
        require(key not in seen, f"{path}: duplicate ID")
        require(item["order"] not in orders, f"{path}: duplicate order")
        require(set(item["regions"]) <= region_ids, f"{path}: unknown region")
        # The app titles list rows with the provider, so it has to be unique.
        title = item["provider"].casefold()
        require(title not in titles, f"{path}: provider {item['provider']} is already used")
        try:
            check_texts(item)
            check_offer(item, updated)
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc
        seen.add(key)
        orders.add(item["order"])
        titles.add(title)
        items.append(item)
    empty = set(categories) - {item["category"] for item in items}
    require(not empty, "empty categories: " + ", ".join(sorted(empty)))
    check_logos(root, {item["logo"].split("/", 1)[1] for item in items if "logo" in item})

    items.sort(key=lambda item: item["order"])
    shared = {"version": settings["version"], "updated": settings["updated"],
              "categories": [categories[key] for key in order], "regions": regions}
    catalogue = {**shared, "perks": [legacy(item) for item in items]}
    require(len(encode(catalogue).encode("utf-8")) < MAX_CATALOGUE,
            "perks.json is too large for the app")
    index = {**shared, "items": [
        {"id": item["id"], "category": item["category"], "order": item["order"],
         "path": f"items/{item['category']}/{item['id']}.json"} for item in items]}
    return {"perks.json": catalogue, "index.json": index}, items


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated files differ")
    args = parser.parse_args(argv)
    try:
        outputs, items = build(root)
        stale = []
        for filename, data in outputs.items():
            path = root / filename
            expected = encode(data)
            if args.check:
                if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                    stale.append(filename)
            else:
                path.write_text(expected, encoding="utf-8", newline="\n")
        require(not stale, "Regenerate stale files: " + ", ".join(stale))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"Perks error: {exc}", file=sys.stderr)
        return 1
    for item in items:
        if "logo" not in item:
            print(f"Note: {item['id']} has no logo, the app shows a letter.")
        if "expiresAt" in item and date.fromisoformat(item["expiresAt"]) < date.today():
            print(f"Note: {item['id']} has ended, the app hides it.")
    print(f"Validated {len(items)} perks; catalogue {'up to date' if args.check else 'generated'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
