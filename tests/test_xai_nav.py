#!/usr/bin/env python3
"""Regression tests for the grok enumeration after xAI moved its properties.

Regression (lessons §44 / §48, 2026-12-02 .. 2026-12-07): xAI bought Cursor,
moved Cursor's documentation onto ``docs.grok.com`` and moved its own web
properties around at the same time. The grok adapter read the merged index and
the ``x.ai`` host, so:

* the grok book swallowed Cursor's documentation (``Grok Product`` grew from 7
  to 391) while grok's own groups — News, Bot Guides, Grok Bot, X Subscription,
  Build, Grok, Grok Voice, xAI Changelog — collapsed to almost nothing;
* the open-platform trees (``developers/``, ``cookbook/``) leaked into the
  book through the primary index, which has no policy layer of its own — the
  范围铁律 (product book, not API book) only guarded the second-source pass.

These tests pin the four properties the fix has to hold:

1. ``build/agents-window/**`` is Cursor's and never enters the grok book.
2. The open-platform trees are cut out of the book.
3. xAI's own trees keep their pre-move route names, so the fingerprint cache
   still hits and unchanged pages are not downloaded again.
4. The product site is read from both grok.com and spacexsi.com, one route per
   news slug.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from sites_epub.xai_nav import (  # noqa: E402
    CURSOR_PREFIX,
    parse_grok_docs_llms,
    parse_grok_docs_sitemap,
    parse_grok_site,
)

# The live shape of https://docs.grok.com/llms.txt, captured 2026-12-07.
# The sections are the merged index: xAI's own trees, the open-platform trees
# and Cursor's tree, all on one host.
DOCS_LLMS_FIXTURE = """
# xAI Documentation

## API

- [Quickstart](https://docs.grok.com/developers/quickstart.md)
- [Model capabilities](https://docs.grok.com/developers/model-capabilities/text/generate-text.md)

## API Reference

- [Inference](https://docs.grok.com/developers/rest-api-reference/inference.md)

## Grok Build — Terminal UI

- [Overview](https://docs.grok.com/build/overview.md)
- [Plan mode](https://docs.grok.com/build/features/plan-mode.md)

## Grok Build — Agents Window

- [Get started](https://docs.grok.com/build/agents-window/get-started/quickstart.md)
- [Agent overview](https://docs.grok.com/build/agents-window/agent/overview.md)

## Grok Bot

- [Overview](https://docs.grok.com/grok-bot/overview.md)

## Grok

- [Overview](https://docs.grok.com/grok/overview.md)

## The X Subscription

- [Overview](https://docs.grok.com/x-subscription/overview.md)

## Agent SDK

- [Agent SDK](https://docs.grok.com/build/agents-window/agent-sdk.md)

## Cookbook

- [Live interpreter](https://docs.grok.com/cookbook/examples/live-interpreter.md)

## Machine-readable resources

- [openapi.json](https://docs.grok.com/openapi.json)
"""

DOCS_SITEMAP_FIXTURE = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://docs.grok.com/build/overview</loc></url>
<url><loc>https://docs.grok.com/build/features/plan-mode</loc></url>
<url><loc>https://docs.grok.com/build/agents-window/help/billing</loc></url>
<url><loc>https://docs.grok.com/grok-bot/overview</loc></url>
<url><loc>https://docs.grok.com/grok/overview</loc></url>
<url><loc>https://docs.grok.com/x-subscription/overview</loc></url>
<url><loc>https://docs.grok.com/developers/quickstart</loc></url>
<url><loc>https://docs.grok.com/console/billing</loc></url>
<url><loc>https://docs.grok.com/overview</loc></url>
</urlset>
"""

SITE_SITEMAP_FIXTURE = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://grok.com/news/grok-1212</loc></url>
<url><loc>https://grok.com/news/api</loc></url>
<url><loc>https://grok.com/guides/bot</loc></url>
<url><loc>https://grok.com/guides/bot/engineering</loc></url>
<url><loc>https://grok.com/product/build</loc></url>
<url><loc>https://grok.com/product/voice/cloning</loc></url>
<url><loc>https://grok.com/help/account-and-billing</loc></url>
<url><loc>https://grok.com/help/account-and-billing/cancel</loc></url>
<url><loc>https://grok.com/pricing</loc></url>
<url><loc>https://grok.com/stories/basis</loc></url>
<url><loc>https://grok.com/solutions/sales</loc></url>
</urlset>
"""

SPACEXSI_SITEMAP_FIXTURE = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://spacexsi.com/news/grok-4-7</loc></url>
<url><loc>https://spacexsi.com/legal/terms-of-service</loc></url>
<url><loc>https://spacexsi.com/careers</loc></url>
</urlset>
"""

# The open-platform API product pages on the marketing site (probed 2026-12-07).
API_PRODUCT_FIXTURE = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://grok.com/product/api</loc></url>
<url><loc>https://grok.com/product/api/chat</loc></url>
<url><loc>https://grok.com/product/api/imagine</loc></url>
<url><loc>https://grok.com/product/build</loc></url>
</urlset>
"""


class DocsLlmsTests(unittest.TestCase):
    def setUp(self):
        self.entries = parse_grok_docs_llms(DOCS_LLMS_FIXTURE)
        self.routes = {e.route for e in self.entries}

    def test_cursor_subtree_is_excluded(self):
        # The whole point of the fix: grok must not absorb Cursor's docs.
        self.assertNotIn("build/agents-window/get-started/quickstart", self.routes)
        self.assertNotIn("build/agents-window/agent/overview", self.routes)
        for entry in self.entries:
            self.assertNotIn(CURSOR_PREFIX, entry.html_url)

    def test_open_platform_trees_are_excluded(self):
        # 范围铁律: 调这个厂商的 API 的文档出局.
        self.assertNotIn("developers/quickstart", self.routes)
        self.assertNotIn("developers/model-capabilities/text/generate-text", self.routes)
        self.assertNotIn("developers/rest-api-reference/inference", self.routes)
        self.assertNotIn("cookbook/examples/live-interpreter", self.routes)

    def test_non_page_files_are_excluded(self):
        self.assertNotIn("openapi.json", self.routes)

    def test_xai_trees_are_kept_with_their_old_route_names(self):
        self.assertIn("build/overview", self.routes)
        self.assertIn("build/features/plan-mode", self.routes)
        self.assertIn("grok-bot/overview", self.routes)
        self.assertIn("grok/overview", self.routes)
        self.assertIn("x-subscription/overview", self.routes)

    def test_groups_are_named_after_the_tree(self):
        by_route = {e.route: e for e in self.entries}
        self.assertEqual(by_route["grok-bot/overview"].group, "Grok Bot")
        self.assertEqual(by_route["grok/overview"].group, "Grok")
        self.assertEqual(by_route["x-subscription/overview"].group, "X Subscription")
        self.assertEqual(by_route["build/overview"].group, "Build")


class DocsSitemapTests(unittest.TestCase):
    def test_the_sitemap_is_the_second_surface(self):
        entries = parse_grok_docs_sitemap(DOCS_SITEMAP_FIXTURE)
        routes = {e.route for e in entries}
        self.assertIn("overview", routes)
        self.assertIn("build/features/plan-mode", routes)

    def test_the_same_policy_applies(self):
        entries = parse_grok_docs_sitemap(DOCS_SITEMAP_FIXTURE)
        routes = {e.route for e in entries}
        self.assertNotIn("build/agents-window/help/billing", routes)
        self.assertNotIn("developers/quickstart", routes)
        self.assertNotIn("console/billing", routes)


class SiteTests(unittest.TestCase):
    def setUp(self):
        self.entries = parse_grok_site(SITE_SITEMAP_FIXTURE, "grok.com")
        self.by_route = {e.route: e for e in self.entries}

    def test_news_routes_keep_their_old_names(self):
        self.assertIn("news/grok-1212", self.by_route)
        self.assertEqual(self.by_route["news/grok-1212"].kind, "blog")

    def test_api_announcements_are_excluded(self):
        self.assertNotIn("news/api", self.by_route)

    def test_guides_keep_their_old_route_names(self):
        self.assertIn("bot/guides", self.by_route)
        self.assertIn("bot-guides/engineering", self.by_route)

    def test_product_and_help_pages_are_routed(self):
        self.assertIn("product/build", self.by_route)
        self.assertIn("product/voice/cloning", self.by_route)
        self.assertIn("help/account-and-billing/cancel", self.by_route)

    def test_marketing_pages_are_not_collected(self):
        for route in ("pricing", "stories/basis", "solutions/sales"):
            self.assertNotIn(route, self.by_route)

    def test_the_api_product_page_is_out_of_the_book(self):
        # grok.com/product/api/* is the open-platform API product page, so it
        # is out of the book per the scope rule.
        entries = parse_grok_site(API_PRODUCT_FIXTURE, "grok.com")
        routes = {e.route for e in entries}
        self.assertNotIn("product/api", routes)
        self.assertNotIn("product/api/chat", routes)
        self.assertIn("product/build", routes)

    def test_no_md_twin_is_claimed(self):
        # Neither grok.com nor spacexsi.com publishes a .md twin.
        for entry in self.entries:
            self.assertEqual(entry.md_url, entry.html_url)


class SpacexsiTests(unittest.TestCase):
    def test_the_older_half_of_the_news_is_collected(self):
        entries = parse_grok_site(SPACEXSI_SITEMAP_FIXTURE, "spacexsi.com")
        routes = {e.route for e in entries}
        self.assertIn("news/grok-4-7", routes)

    def test_corporate_and_legal_pages_are_not_collected(self):
        entries = parse_grok_site(SPACEXSI_SITEMAP_FIXTURE, "spacexsi.com")
        routes = {e.route for e in entries}
        self.assertNotIn("legal/terms-of-service", routes)
        self.assertNotIn("careers", routes)

    def test_the_two_hosts_share_the_news_route_namespace(self):
        grok = {e.route for e in parse_grok_site(SITE_SITEMAP_FIXTURE, "grok.com")}
        space = {e.route for e in parse_grok_site(SPACEXSI_SITEMAP_FIXTURE, "spacexsi.com")}
        self.assertFalse(grok & space)


if __name__ == "__main__":
    unittest.main()
