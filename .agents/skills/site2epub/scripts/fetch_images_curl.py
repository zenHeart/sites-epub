#!/usr/bin/env python3
"""Re-run ONLY the image phase of `sites_epub fetch` with curl instead of urllib.

Why this exists — lessons §49.4:
    The image stage of `fetch_vendor` downloads images with urllib, which reads
    the macOS system proxy (Clash 127.0.0.1:7890). On this machine that path
    parks dozens of sockets in CLOSE_WAIT and writes zero bytes: the fetch
    appears to hang after the page phase is already complete. Plain curl
    through the very same proxy returns 200 in 1-5s.

    The page phase (routes.json / corpus/pages/ / fingerprints.json) has
    already landed on disk by then, so the image phase is the only thing left
    to redo. This script redoes exactly that and nothing else.

What it mirrors from compile.py's image phase:
    * the URL set (blog pages via extract_article, everything else via
      extract_page, plus collect_source_image_urls), deduped in order;
    * the local file naming (local_name_for_url, then guess_ext when the URL
      carries no extension);
    * the >2.5 MB downscale rule;
    * the image-map.json format (json.dumps(..., indent=2), no trailing newline).

The one deliberate difference is the transport: curl instead of urllib.

`-f` IS LOAD-BEARING:
    urllib raises HTTPError on 4xx/5xx, so the reference fetch never maps a
    404/403 URL. Without `-f`, curl exits 0 and writes the error page body as
    if it were an image. Measured on grok (2026-12-09): without `-f` this
    script added 2299 bogus map entries and wrote 2298 HTML error pages into
    the corpus, 1318 of them the §22 srcset pseudo-URLs. Corpus images are
    tracked by git, so those would have been committed. With `-f` the same run
    produced +1 legitimate entry and 0 garbage files.

Usage:
    python3 .agents/skills/site2epub/scripts/fetch_images_curl.py <vendor_id>
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from sites_epub.compile import extract_page  # noqa: E402
from sites_epub.images import (  # noqa: E402
    collect_source_image_urls,
    guess_ext,
    is_chrome_image,
    local_name_for_url,
)

MAX_BYTES = 2_500_000
WORKERS = 8


def collect_urls(entries: list[dict], pages_dir: Path) -> list[str]:
    """The URL set, in the same order compile.py builds it."""
    urls: list[str] = []
    seen: set[str] = set()
    for entry in entries:
        p = pages_dir / f"{entry['route']}.md"
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        kind = "html" if text.lstrip().lower().startswith("<!") else "md"
        img_list: list[str] = []
        try:
            if entry.get("kind") == "blog" and kind == "html":
                from sites_epub.blog_article import extract_article

                img_list = list(extract_article(text, url=entry["html_url"]).image_urls)
            else:
                img_list = list(
                    extract_page(
                        text,
                        route=entry["route"],
                        group=entry["group"],
                        url=entry["html_url"],
                        kind=kind,
                    ).image_urls
                )
        except Exception:
            img_list = []
        for item in collect_source_image_urls(text, entry["html_url"]):
            if item not in img_list:
                img_list.append(item)
        for u in img_list:
            if u not in seen:
                seen.add(u)
                urls.append(u)
    return urls


def fetch_with_curl(url: str) -> tuple[bytes | None, str | None]:
    with tempfile.NamedTemporaryFile(delete=False) as tf:
        tmp = Path(tf.name)
    try:
        res = subprocess.run(
            [
                # -f is REQUIRED: urllib raises HTTPError on 4xx/5xx, so the
                # reference fetch never maps a 404/403 URL. Without -f, curl
                # exits 0 and saves the error page body as if it were an image.
                "curl", "-ksSLf", "--max-time", "60", "--retry", "2", "--retry-delay", "1",
                "-o", str(tmp), "-w", "%{content_type}", url,
            ],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            return None, None
        ctype = (res.stdout or "").strip() or None
        data = tmp.read_bytes()
        if not data:
            return None, None
        # A text/html payload is never a valid image in this corpus: the
        # committed maps have 0 non-image entries. This only guards against a
        # 200 SPA fallback being stored as an image.
        if ctype and ctype.split(";")[0].strip().lower() in ("text/html", "application/json"):
            return None, None
        return data, ctype
    except Exception:
        return None, None
    finally:
        tmp.unlink(missing_ok=True)


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {Path(sys.argv[0]).name} <vendor_id>", file=sys.stderr)
        return 64
    vendor_id = sys.argv[1]
    corpus = ROOT / "vendors" / vendor_id / "corpus"
    pages_dir = corpus / "pages"
    image_dir = corpus / "images"
    map_path = corpus / "image-map.json"
    if not (corpus / "routes.json").is_file():
        print(f"no corpus for vendor {vendor_id}", file=sys.stderr)
        return 66

    entries = json.loads((corpus / "routes.json").read_text(encoding="utf-8"))
    urls = collect_urls(entries, pages_dir)
    print(f"[{vendor_id}] routes={len(entries)} image urls={len(urls)}", flush=True)

    image_map: dict[str, str] = {}
    if map_path.is_file():
        image_map = json.loads(map_path.read_text(encoding="utf-8"))

    def one_img(url: str) -> tuple[str, str | None]:
        if is_chrome_image(url):
            return url, None
        name = local_name_for_url(url)
        mapped = image_map.get(url)
        cached = image_dir / mapped if mapped else image_dir / name
        if cached.is_file() and cached.stat().st_size > 0:
            return url, cached.name
        data, ctype = fetch_with_curl(url)
        if data is None or not data:
            return url, None
        if len(data) > MAX_BYTES:
            from sites_epub.compile import downscale_image_bytes

            data = downscale_image_bytes(data)
            if not data or len(data) > MAX_BYTES:
                return url, None
        if not Path(name).suffix:
            name = name + guess_ext(ctype, url)
        (image_dir / name).write_bytes(data)
        return url, name

    resolved = 0
    failed = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for url, name in pool.map(one_img, urls):
            if name:
                image_map[url] = name
                resolved += 1
            else:
                failed += 1

    # NOTE: deliberately NO "drop entries whose file is missing" cleanup.
    # compile.py keeps stale map entries (claude has 19, gemini 20 at HEAD),
    # so pruning them here would silently change the book for those vendors.

    map_path.write_text(json.dumps(image_map, indent=2), encoding="utf-8")
    print(
        f"[{vendor_id}] image phase done: map entries={len(image_map)} "
        f"resolved={resolved} failed/skipped={failed}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
