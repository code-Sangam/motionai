#!/usr/bin/env python3
"""
query_sfx.py — Search and filter the organized SFX/SFX-CATALOG.json library.

Usage:
    python scripts/query_sfx.py --categories
    python scripts/query_sfx.py --pro-only --category "Ui Sound Effects" --limit 20
    python scripts/query_sfx.py --pro-only --recommended card-pop --limit 15
    python scripts/query_sfx.py --pro-only --search "smooth whoosh" --limit 15
    python scripts/query_sfx.py --pro-only --tier curated-premium
"""

import argparse
import json
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = SKILL_ROOT / "SFX" / "SFX-CATALOG.json"

TIER_ORDER = {
    "curated-premium": 0,
    "saas-ui": 1,
    "pro-motion": 2,
    "cinematic-pro": 3,
    "general": 4,
    "foley": 5,
    "meme-avoid-for-pro": 9,
}


def load_catalog():
    if not CATALOG_PATH.exists():
        print(f"ERROR: Catalog not found at {CATALOG_PATH}", file=sys.stderr)
        sys.exit(1)
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description="Query motionai organized SFX library")
    parser.add_argument("--categories", action="store_true", help="Show category counts & sizes")
    parser.add_argument("--category", type=str, default="", help="Filter by category substring")
    parser.add_argument("--search", type=str, default="", help="Search filename/path/use_case keywords")
    parser.add_argument("--recommended", type=str, default="", help="Filter by recommended_for tag")
    parser.add_argument("--tier", type=str, default="", help="Filter by tier (e.g. curated-premium, saas-ui)")
    parser.add_argument("--pro-only", action="store_true", help="Exclude meme/anime/cartoon SFX")
    parser.add_argument("--ext", type=str, default="", help="Filter by extension (e.g. .wav, .mp3)")
    parser.add_argument("--limit", type=int, default=30, help="Max results to print (default: 30)")
    parser.add_argument("--json", action="store_true", help="Output JSON array")
    args = parser.parse_args()

    cat = load_catalog()

    if args.categories:
        print(f"Total organized SFX: {cat['total_files']} ({cat['total_size_mb']} MB)")
        print(f"Curated premium originals: {cat.get('curated_premium_count', 0)}\n")
        for name, info in sorted(cat["categories"].items()):
            flag = " [AVOID IN PRO]" if name in cat.get("selection_policy", {}).get("avoid_categories_in_pro_videos", []) else ""
            print(f"  {name:24s}  {info['count']:5d} files  {info['size_mb']:7.1f} MB{flag}")
        return

    items = cat["items"]
    if args.pro_only:
        items = [x for x in items if not x.get("avoid_in_pro", False)]
    if args.category:
        q = args.category.lower()
        items = [x for x in items if q in x["category"].lower()]
    if args.tier:
        q = args.tier.lower()
        items = [x for x in items if q == x["tier"].lower()]
    if args.ext:
        q = args.ext.lower()
        if not q.startswith("."):
            q = "." + q
        items = [x for x in items if x["ext"].lower() == q]
    if args.recommended:
        q = args.recommended.lower()
        items = [x for x in items if any(q in r.lower() for r in x.get("recommended_for", []))]
    if args.search:
        tokens = [t for t in args.search.lower().split() if t]
        items = [
            x for x in items
            if all(
                t in f"{x['path']} {x['name']} {x['use_case']} {' '.join(x.get('recommended_for', []))}".lower()
                for t in tokens
            )
        ]

    items.sort(key=lambda x: (TIER_ORDER.get(x["tier"], 8), x["category"], x["name"].lower()))
    shown = items[: args.limit]

    if args.json:
        print(json.dumps(shown, indent=2, ensure_ascii=False))
        return

    print(f"Matches: {len(items)} (showing {len(shown)})\n")
    for x in shown:
        avoid = " [AVOID PRO]" if x.get("avoid_in_pro") else ""
        print(f"  [{x['tier']}] SFX/{x['path']}  ({x['size_kb']} KB){avoid}")
        print(f"      use: {x['use_case']} | tags: {', '.join(x.get('recommended_for', []))}")


if __name__ == "__main__":
    main()
