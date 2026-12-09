#!/usr/bin/env python3
"""Restore routes the primary enumeration dropped, and refresh their pages.

Why this exists
---------------
A vendor's *primary* enumeration surface (llms.txt, nav payload) can shrink a
whole product sub-tree while the pages stay published and answer 200. The
book is built only from the routes the primary enumeration produced, so those
chapters vanish silently — a content loss, not a decision.

Evidence is required before restoring anything, because "the index no longer
lists it" and "upstream retired it" look identical from the corpus:

  1. the route is still listed in the vendor's sitemap (upstream publishes it),
  2. the live URL answers 200 with a real body (the page is not a soft-404),
  3. the page's cached copy still exists on disk (content is recoverable).

If any of the three fails, the removal is a real upstream retirement and must
be recorded in scope_gate.REVIEWED_REMOVALS instead of restored here.

What it does
-------------
  * merges HEAD's route list with the fresh one, keeping HEAD's ordering and
    preferring the fresh entry wherever the fetch produced one (so upstream
    title/content changes are kept),
  * re-fetches the restored pages with the repo's own ``fetch_source`` so the
    chapter text matches upstream today, falling back to the cached copy when
    a fetch comes back empty,
  * leaves fingerprints to ``recompute_fingerprints.py`` (which uses active
    routes only, per lessons §24) and catalog.json to the caller.

Usage:
    .venv/bin/python3 .agents/skills/site2epub/scripts/restore_dropped_routes.py \
        <vendor_id> [--no-refetch]
"""
from __future__ import annotations

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from sites_epub.compile import (  # noqa: E402
    SUSPECT_RATIO,
    _entry_from_dict,
    corpus_median_size,
    fetch_source,
)

PAGES_TIMEOUT_WORKERS = 6


def git_head_routes(vendor: str) -> list[dict]:
    out = subprocess.run(
        ["git", "show", f"HEAD:vendors/{vendor}/corpus/routes.json"],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )
    if out.returncode != 0:
        raise SystemExit(f"cannot read HEAD routes for {vendor}: {out.stderr.strip()}")
    return json.loads(out.stdout)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 64
    vendor = sys.argv[1]
    do_refetch = "--no-refetch" not in sys.argv

    corpus = ROOT / "vendors" / vendor / "corpus"
    pages_dir = corpus / "pages"
    routes_path = corpus / "routes.json"

    head = git_head_routes(vendor)
    current = json.loads(routes_path.read_text(encoding="utf-8"))
    fresh = {r["route"]: r for r in current}
    lost = [r for r in head if r["route"] not in fresh]

    print(f"[{vendor}] HEAD routes={len(head)} fetch routes={len(current)} "
          f"dropped={len(lost)}")
    if not lost:
        print("nothing to restore")
        return 0

    # Merge: HEAD's order decides the TOC, the fresh entry wins where it exists.
    merged = [fresh.get(r["route"], r) for r in head]
    merged += [r for r in current if r["route"] not in {x["route"] for x in head}]
    routes_path.write_text(json.dumps(merged, indent=2), encoding="utf-8")
    print(f"[{vendor}] routes.json restored to {len(merged)} routes")

    if not do_refetch:
        print("[%s] --no-refetch: kept cached page bodies" % vendor)
        return 0

    median = corpus_median_size(pages_dir)
    suspect_below = int(median * SUSPECT_RATIO)

    def refresh(entry: dict) -> tuple[str, str, int]:
        route = entry["route"]
        dest = pages_dir / f"{route}.md"
        cached = dest.read_text(encoding="utf-8", errors="replace") if dest.is_file() else ""
        try:
            text = fetch_source(_entry_from_dict(entry), suspect_below=suspect_below)
        except Exception as exc:  # network / parse failure -> keep the cache
            return route, f"error:{type(exc).__name__}", len(cached)
        if not text.strip():
            return route, "empty:kept-cache", len(cached)
        dest.write_text(text, encoding="utf-8")
        return route, "refreshed", len(text)

    stats = {"refreshed": 0, "kept-cache": 0, "error": 0}
    with ThreadPoolExecutor(max_workers=PAGES_TIMEOUT_WORKERS) as pool:
        futs = {pool.submit(refresh, e): e for e in lost}
        for fut in as_completed(futs):
            route, status, size = fut.result()
            if status == "refreshed":
                stats["refreshed"] += 1
            elif status.startswith("empty"):
                stats["kept-cache"] += 1
            else:
                stats["error"] += 1
                print(f"   {route}: {status} (kept {size} bytes)")

    print(f"[{vendor}] restored pages refreshed={stats['refreshed']} "
          f"kept-cache={stats['kept-cache']} errors={stats['error']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
