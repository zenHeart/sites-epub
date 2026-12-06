#!/usr/bin/env python3
"""Regression tests for the cursor enumeration after xAI moved the docs.

Regression (lessons §44 / §48, 2026-12-02 .. 2026-12-07): xAI acquired Cursor
and moved Cursor's documentation onto ``docs.grok.com``. The old cursor
adapter read ``cursor.com/llms.txt``, which now serves the *merged* xAI index,
so two things broke at once:

* Cursor's own doc routes disappeared — every ``Cursor: *`` group vanished and
  the book fell from 538 routes to 149 (blog / workflows / guides only).
* xAI's adapter swallowed Cursor's pages into the grok book, where
  ``Grok Product`` grew from 7 to 391 and grok's own groups disappeared.

``fetch`` reported ``ok: true`` for both vendors throughout, so only a
route-count comparison against the previous version catches this.

These tests pin the three properties the fix has to hold:

1. Cursor's pages are enumerated from the two live surfaces
   (``build/agents-window/llms.txt`` and the host sitemap).
2. The route names Cursor used before the move are preserved, so the
   fingerprint cache still hits and unchanged pages are not re-fetched.
3. ``build/agents-window/**`` is Cursor's; the sibling ``build/**`` subtree is
   xAI's own Terminal UI documentation and must not be collected into the
   cursor book.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from sites_epub.cursor_nav import (  # noqa: E402
    CURSOR_LLMS,
    CURSOR_PREFIX,
    parse_cursor_llms,
    parse_cursor_sitemap,
    parse_cursor_site_sitemap,
    parse_release_notes,
    route_for_tail,
)

# The live shape of https://docs.grok.com/build/agents-window/llms.txt,
# captured 2026-12-07. Sections are Cursor's own; the link URLs point at the
# merged host.
LLMS_FIXTURE = """
# Grok Build — Agents Window

> Documentation for the Agents Window, the Grok Build editor surface.

## Agents Window

- [Get started](https://docs.grok.com/build.md)
- [Get started — Quickstart](https://docs.grok.com/build/agents-window/get-started/quickstart.md)
- [Agent overview](https://docs.grok.com/build/agents-window/agent/overview.md)

## Cloud Agents

- [Cloud Agent](https://docs.grok.com/build/agents-window/cloud-agent.md)
- [Cloud Agent — Setup](https://docs.grok.com/build/agents-window/cloud-agent/setup.md)

## Learn

- [Learn](https://docs.grok.com/build/agents-window/learn.md)
- [How AI models work](https://docs.grok.com/build/agents-window/learn/how-ai-models-work.md)

## Help

- [Help center](https://docs.grok.com/build/agents-window/help.md)
- [Account and billing — Billing](https://docs.grok.com/build/agents-window/help/account-and-billing/billing.md)

## Machine-readable resources

- [llms-full.txt](https://docs.grok.com/llms-full.txt)
"""

# The live shape of https://docs.grok.com/sitemap.xml: Cursor's subtree, the
# sibling xAI build subtree, and xAI's own trees.
SITEMAP_FIXTURE = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://docs.grok.com/build/agents-window/get-started/quickstart</loc></url>
<url><loc>https://docs.grok.com/build/agents-window/models/claude-sonnet-5-5</loc></url>
<url><loc>https://docs.grok.com/build/agents-window/help/account-and-billing/billing</loc></url>
<url><loc>https://docs.grok.com/build/agents-window/learn/agents</loc></url>
<url><loc>https://docs.grok.com/build/overview</loc></url>
<url><loc>https://docs.grok.com/build/features/plan-mode</loc></url>
<url><loc>https://docs.grok.com/grok/overview</loc></url>
</urlset>
"""

# The live shape of https://cursor.com/sitemap.xml: the pages that did NOT
# move to docs.grok.com (workflows, guides, changelog) plus marketing pages.
SITE_SITEMAP_FIXTURE = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://cursor.com/workflows/autonomous-agents</loc></url>
<url><loc>https://cursor.com/workflows/autonomous-agents/add-test-coverage</loc></url>
<url><loc>https://cursor.com/guides/ai-code-review</loc></url>
<url><loc>https://cursor.com/changelog</loc></url>
<url><loc>https://cursor.com/blog/agent-sdk</loc></url>
<url><loc>https://cursor.com/pricing</loc></url>
<url><loc>https://cursor.com/enterprise</loc></url>
<url><loc>https://cursor.com/terms-of-service</loc></url>
</urlset>
"""

# The links the release-notes index carries (probed 2026-12-07).
RELEASE_NOTES_FIXTURE = """
<a href="/docs/release-notes">Release notes</a>
<a href="/docs/release-notes/agents-window">Agents Window</a>
<a href="/docs/release-notes/ide">IDE</a>
<a href="/docs/release-notes/origin-cli">Origin CLI</a>
<a href="/docs/release-notes/rss.xml">RSS</a>
"""


class RouteForTailTests(unittest.TestCase):
    """The route name is derived from the tail, so old route names survive."""

    def test_help_and_keep_their_namespace(self):
        self.assertEqual(route_for_tail("help/account-and-billing/billing"),
                         "help/account-and-billing/billing")

    def test_learn_keeps_its_namespace(self):
        self.assertEqual(route_for_tail("learn/agents"), "learn/agents")

    def test_everything_else_lives_under_docs(self):
        self.assertEqual(route_for_tail("get-started/quickstart"),
                         "docs/get-started/quickstart")
        self.assertEqual(route_for_tail("agent/overview"), "docs/agent/overview")
        self.assertEqual(route_for_tail("agent-sdk/changelog"),
                         "docs/agent-sdk/changelog")

    def test_help_prefix_is_not_treated_as_a_plain_docs_tail(self):
        # "help/..." must not become "docs/help/...".
        self.assertNotIn("docs/help", route_for_tail("help/account-and-billing/billing"))


class ParseCursorLlmsTests(unittest.TestCase):
    def test_sections_become_cursor_groups(self):
        entries = parse_cursor_llms(LLMS_FIXTURE)
        groups = {e.group for e in entries}
        self.assertIn("Cursor: Agents Window", groups)
        self.assertIn("Cursor: Cloud Agents", groups)
        self.assertIn("Cursor: Help Center", groups)
        self.assertIn("Cursor: Learn", groups)

    def test_old_route_names_are_preserved(self):
        entries = parse_cursor_llms(LLMS_FIXTURE)
        routes = {e.route for e in entries}
        # These are Cursor's pre-move route names — the fingerprint cache is
        # keyed on them, so keeping them avoids re-fetching unchanged pages.
        self.assertIn("docs/get-started/quickstart", routes)
        self.assertIn("docs/agent/overview", routes)
        self.assertIn("docs/cloud-agent/setup", routes)
        self.assertIn("learn/how-ai-models-work", routes)
        self.assertIn("help/account-and-billing/billing", routes)

    def test_titles_come_from_the_index(self):
        entries = parse_cursor_llms(LLMS_FIXTURE)
        by_route = {e.route: e for e in entries}
        self.assertEqual(by_route["docs/get-started/quickstart"].title,
                         "Get started — Quickstart")
        self.assertEqual(by_route["help/account-and-billing/billing"].title,
                         "Account and billing — Billing")

    def test_routes_point_at_the_real_html_page(self):
        entries = parse_cursor_llms(LLMS_FIXTURE)
        by_route = {e.route: e for e in entries}
        entry = by_route["docs/agent/overview"]
        self.assertEqual(entry.html_url,
                         "https://docs.grok.com/build/agents-window/agent/overview")
        self.assertEqual(entry.md_url,
                         "https://docs.grok.com/build/agents-window/agent/overview.md")

    def test_duplicate_routes_are_collapsed(self):
        text = LLMS_FIXTURE + (
            "\n- [Quickstart again](https://docs.grok.com"
            "/build/agents-window/get-started/quickstart.md)\n"
        )
        entries = parse_cursor_llms(text)
        routes = [e.route for e in entries]
        self.assertEqual(routes.count("docs/get-started/quickstart"), 1)


class ParseCursorSitemapTests(unittest.TestCase):
    def test_cursor_subtree_is_collected(self):
        entries = parse_cursor_sitemap(SITEMAP_FIXTURE)
        routes = {e.route for e in entries}
        self.assertIn("docs/get-started/quickstart", routes)
        self.assertIn("docs/models/claude-sonnet-5-5", routes)
        self.assertIn("help/account-and-billing/billing", routes)
        self.assertIn("learn/agents", routes)

    def test_sibling_build_subtree_belongs_to_xai_not_cursor(self):
        # build/overview and build/features/* are xAI's own Terminal UI docs.
        # Collecting them into the cursor book would re-create §48's bug in
        # mirror image (grok's pages showing up in cursor).
        entries = parse_cursor_sitemap(SITEMAP_FIXTURE)
        routes = {e.route for e in entries}
        self.assertNotIn("docs/overview", routes)
        self.assertNotIn("docs/features/plan-mode", routes)
        for entry in entries:
            self.assertIn(CURSOR_PREFIX, entry.html_url)

    def test_non_cursor_trees_are_ignored(self):
        entries = parse_cursor_sitemap(SITEMAP_FIXTURE)
        routes = {e.route for e in entries}
        self.assertNotIn("grok/overview", routes)


class ParseCursorSiteSitemapTests(unittest.TestCase):
    """The pages that stayed on cursor.com (workflows / guides / changelog)."""

    def test_workflows_and_guides_are_collected(self):
        entries = parse_cursor_site_sitemap(SITE_SITEMAP_FIXTURE)
        routes = {e.route for e in entries}
        self.assertIn("workflows/autonomous-agents/add-test-coverage", routes)
        self.assertIn("guides/ai-code-review", routes)
        self.assertIn("changelog", routes)

    def test_marketing_paths_are_ignored(self):
        entries = parse_cursor_site_sitemap(SITE_SITEMAP_FIXTURE)
        routes = {e.route for e in entries}
        self.assertNotIn("pricing", routes)
        self.assertNotIn("enterprise", routes)
        self.assertNotIn("terms-of-service", routes)

    def test_the_workflow_hub_is_skipped(self):
        # It is a client-rendered shell with no body of its own.
        entries = parse_cursor_site_sitemap(SITE_SITEMAP_FIXTURE)
        routes = {e.route for e in entries}
        self.assertNotIn("workflows/autonomous-agents", routes)

    def test_no_md_twin_is_claimed(self):
        entries = parse_cursor_site_sitemap(SITE_SITEMAP_FIXTURE)
        for entry in entries:
            self.assertEqual(entry.md_url, entry.html_url)


class ParseReleaseNotesTests(unittest.TestCase):
    def test_product_pages_are_collected_from_the_index(self):
        entries = parse_release_notes(RELEASE_NOTES_FIXTURE)
        routes = {e.route for e in entries}
        self.assertIn("docs/release-notes", routes)
        self.assertIn("docs/release-notes/ide", routes)
        self.assertIn("docs/release-notes/origin-cli", routes)

    def test_the_feed_is_not_a_page(self):
        entries = parse_release_notes(RELEASE_NOTES_FIXTURE)
        for entry in entries:
            self.assertFalse(entry.route.endswith(".xml"))


class LiveSurfaceTests(unittest.TestCase):
    """The two enumeration surfaces are the ones upstream actually serves."""

    def test_surfaces_point_at_the_merged_host(self):
        self.assertEqual(CURSOR_LLMS,
                         "https://docs.grok.com/build/agents-window/llms.txt")


if __name__ == "__main__":
    unittest.main()
