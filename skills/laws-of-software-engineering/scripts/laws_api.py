#!/usr/bin/env python3
"""Search and inspect the Laws of Software Engineering corpus.

Examples:
  python3 scripts/laws_api.py list
  python3 scripts/laws_api.py search --category Architecture --query distributed
  python3 scripts/laws_api.py show --slug brooks-law
  python3 scripts/laws_api.py sync
"""

from __future__ import annotations

import argparse
import json
import sys
import textwrap
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

BASE_URL = "https://lawsofsoftwareengineering.com"
API_URL = f"{BASE_URL}/api.json"
TIMEOUT_SECONDS = 15
USER_AGENT = "laws-of-software-engineering-skill/1.0"
CATEGORY_ORDER = [
    "Architecture",
    "Teams",
    "Planning",
    "Quality",
    "Scale",
    "Design",
    "Decisions",
]

SKILL_ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT_PATH = SKILL_ROOT / "references" / "law-catalog.json"


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return json.load(response)


def normalize_live_corpus(corpus: dict) -> dict:
    normalized = {
        "source": API_URL,
        "generated": corpus.get("generated"),
        "author": corpus.get("author"),
        "count": corpus.get("count", 0),
        "laws": [],
    }
    for law in corpus.get("laws", []):
        url = law.get("url", "").rstrip("/")
        normalized["laws"].append(
            {
                "slug": law.get("slug"),
                "title": law.get("title"),
                "category": law.get("group"),
                "experience": law.get("experience"),
                "url": f"{url}/" if url else "",
                "markdown_url": f"{url}/index.md" if url else "",
            }
        )
    return normalized


def load_snapshot() -> dict:
    with SNAPSHOT_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_corpus() -> tuple[dict, str]:
    try:
        return fetch_json(API_URL), "live"
    except (urllib.error.URLError, TimeoutError, OSError):
        if SNAPSHOT_PATH.exists():
            return load_snapshot(), "snapshot"
        raise


def wrap(text: str, prefix: str = "  ") -> str:
    return textwrap.fill(text, width=88, initial_indent=prefix, subsequent_indent=prefix)


def cmd_list(args: argparse.Namespace) -> int:
    corpus, mode = load_corpus()
    laws = corpus.get("laws", [])
    category_counts = Counter()
    for law in laws:
        category_counts[law.get("group") or law.get("category") or "Unknown"] += 1

    if args.json:
        payload = {
            "mode": mode,
            "count": len(laws),
            "categories": {key: category_counts[key] for key in CATEGORY_ORDER if key in category_counts},
        }
        print(json.dumps(payload, indent=2))
        return 0

    print(f"Corpus mode: {mode}")
    print(f"Total laws: {len(laws)}")
    for category in CATEGORY_ORDER:
        if category in category_counts:
            print(f"- {category}: {category_counts[category]}")
    return 0


def match_query(law: dict, query: str) -> bool:
    if not query:
        return True
    haystack = " ".join(
        [
            law.get("title", ""),
            law.get("description", ""),
            law.get("overview", ""),
        ]
    ).lower()
    return query.lower() in haystack


def cmd_search(args: argparse.Namespace) -> int:
    corpus, mode = load_corpus()
    laws = corpus.get("laws", [])
    matches = []
    for law in laws:
        category = law.get("group") or law.get("category")
        experience = law.get("experience")
        if args.category and category != args.category:
            continue
        if args.experience and experience != args.experience:
            continue
        if not match_query(law, args.query or ""):
            continue
        matches.append(law)
        if len(matches) >= args.limit:
            break

    if args.json:
        print(json.dumps({"mode": mode, "count": len(matches), "laws": matches}, indent=2))
        return 0

    print(f"Corpus mode: {mode}")
    print(f"Matches: {len(matches)}")
    for law in matches:
        title = law.get("title", "<untitled>")
        slug = law.get("slug", "<no-slug>")
        category = law.get("group") or law.get("category") or "<no-category>"
        experience = law.get("experience", "<no-level>")
        print(f"- {slug} | {title} | {category} | {experience}")
        if law.get("description"):
            print(wrap(law["description"]))
        if law.get("url"):
            print(f"  {law['url']}")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    corpus, mode = load_corpus()
    laws = corpus.get("laws", [])
    target = next((law for law in laws if law.get("slug") == args.slug), None)
    if target is None:
        print(f"Law not found: {args.slug}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"mode": mode, "law": target}, indent=2))
        return 0

    print(f"Corpus mode: {mode}")
    print(target.get("title", "<untitled>"))
    print(f"Slug: {target.get('slug', '')}")
    print(f"Category: {target.get('group') or target.get('category') or ''}")
    print(f"Experience: {target.get('experience', '')}")
    if target.get("description"):
        print()
        print("Definition")
        print(wrap(target["description"], prefix=""))
    if target.get("takeaways"):
        print()
        print("Takeaways")
        for takeaway in target["takeaways"]:
            print(wrap(f"- {takeaway}", prefix=""))
    if target.get("overview"):
        print()
        print("Overview")
        print(wrap(target["overview"], prefix=""))
    if target.get("examples"):
        print()
        print("Examples")
        print(wrap(target["examples"], prefix=""))
    if target.get("origins"):
        print()
        print("Origins")
        print(wrap(target["origins"], prefix=""))
    if target.get("related"):
        print()
        print("Related")
        print(", ".join(target["related"]))
    if target.get("further_reading"):
        print()
        print("Further reading")
        for item in target["further_reading"]:
            if isinstance(item, dict):
                title = item.get("title", "<untitled>")
                url = item.get("url", "")
                print(f"- {title} — {url}")
    if target.get("url"):
        print()
        print(f"HTML: {target['url']}")
    markdown_url = target.get("markdown_url")
    if not markdown_url and target.get("url"):
        markdown_url = target["url"].rstrip("/") + "/index.md"
    if markdown_url:
        print(f"Markdown: {markdown_url}")
    return 0


def cmd_sync(_args: argparse.Namespace) -> int:
    corpus = fetch_json(API_URL)
    normalized = normalize_live_corpus(corpus)
    SNAPSHOT_PATH.write_text(json.dumps(normalized, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(normalized['laws'])} laws to {SNAPSHOT_PATH}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="List category counts.")
    list_parser.add_argument("--json", action="store_true", help="Emit JSON.")
    list_parser.set_defaults(func=cmd_list)

    search_parser = subparsers.add_parser("search", help="Search the corpus.")
    search_parser.add_argument("--query", help="Case-insensitive search text.")
    search_parser.add_argument("--category", choices=CATEGORY_ORDER, help="Filter by category.")
    search_parser.add_argument(
        "--experience",
        choices=["junior", "mid", "senior"],
        help="Filter by experience level.",
    )
    search_parser.add_argument("--limit", type=int, default=10, help="Maximum results.")
    search_parser.add_argument("--json", action="store_true", help="Emit JSON.")
    search_parser.set_defaults(func=cmd_search)

    show_parser = subparsers.add_parser("show", help="Show one law by slug.")
    show_parser.add_argument("--slug", required=True, help="Law slug, e.g. brooks-law.")
    show_parser.add_argument("--json", action="store_true", help="Emit JSON.")
    show_parser.set_defaults(func=cmd_show)

    sync_parser = subparsers.add_parser(
        "sync", help="Refresh the minimal offline snapshot in references/law-catalog.json."
    )
    sync_parser.set_defaults(func=cmd_sync)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
