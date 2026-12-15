#!/usr/bin/env python3
"""Report the state of every link in the catalogue. Never changes any file.

Sites that answer 401, 403, 429 or with a server error are alive but closed to
scripts, so they are listed for a manual check and do not fail the run. Only a
404 or 410 repeated on every attempt fails it, and only with --strict.

Usage: python perks/check_links.py [--strict] [--timeout 20] [--retries 2]
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
GONE = {404, 410}
AGENT = "Mozilla/5.0 (compatible; perks-link-check)"


def fetch(url, timeout):
    """The final status and address; raises OSError when there is no answer."""
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.geturl()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.geturl() or url


def check(url, timeout=20, retries=2, get=fetch, sleep=time.sleep):
    """(state, detail): ok, moved, manual or gone."""
    statuses = []
    for attempt in range(retries + 1):
        if attempt:
            sleep(2 ** attempt)
        try:
            status, final = get(url, timeout)
        except (OSError, ValueError) as exc:
            statuses.append(None)
            detail = f"no answer: {exc}"
            continue
        statuses.append(status)
        if 200 <= status < 300:
            there, here = urlsplit(final), urlsplit(url)
            same = (there.hostname, there.path.rstrip("/")) == (here.hostname, here.path.rstrip("/"))
            return ("ok", str(status)) if same else ("moved", final)
        detail = f"HTTP {status}"
        if status not in GONE and status < 500:
            return "manual", detail
    return ("gone" if set(statuses) <= GONE else "manual"), detail


def links(root=ROOT):
    result = {}
    for path in sorted((root / "items").rglob("*.json")):
        item = json.loads(path.read_text(encoding="utf-8"))
        for url in dict.fromkeys([item["url"], *item["sources"]]):
            result.setdefault(url, []).append(item["id"])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--strict", action="store_true", help="Fail on confirmed 404 or 410")
    parser.add_argument("--timeout", type=float, default=20)
    parser.add_argument("--retries", type=int, default=2)
    args = parser.parse_args()
    found = links()
    with ThreadPoolExecutor(8) as pool:
        states = list(pool.map(lambda u: check(u, args.timeout, args.retries), found))
    totals = {}
    for (url, ids), (state, detail) in sorted(zip(found.items(), states), key=lambda r: r[1][0]):
        totals[state] = totals.get(state, 0) + 1
        if state != "ok":
            print(f"{state:6} {url} -> {detail} [{', '.join(ids)}]")
    print(f"{len(found)} links: " + ", ".join(f"{k} {v}" for k, v in sorted(totals.items())))
    return 1 if args.strict and totals.get("gone") else 0


if __name__ == "__main__":
    sys.exit(main())
