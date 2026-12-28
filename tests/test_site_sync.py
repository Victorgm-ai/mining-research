"""Regression checks for the Dec 27 website/profile synchronization.

Run from the repository root: python -m unittest discover -s tests -p test_site_sync.py
"""
import csv
import unittest
from decimal import Decimal

import web_page


class TestSiteSync(unittest.TestCase):
    def test_banyan_headline_matches_chart_and_sources(self):
        path = web_page.ROOT / "byn"
        with (path / "headline.csv").open(encoding="utf-8", newline="") as handle:
            headline = {r["key"]: r for r in csv.DictReader(handle)}
        with (path / "resource_history.csv").open(encoding="utf-8", newline="") as handle:
            resource = next(r for r in csv.DictReader(handle) if r["year"] == "2026")
        total = Decimal(resource["indicated_moz"]) + Decimal(resource["inferred_moz"])
        self.assertEqual(total, Decimal("8.624"))
        self.assertEqual(headline["resource"]["value"], f"{total} Moz")
        self.assertIn("Inferred is not a reserve", headline["resource"]["label"])
        self.assertIn("57,435,752", headline["cash"]["source"])
        self.assertIn("BanyanGoldCorp.-FS-June-30-2026.pdf", headline["cash"]["source"])
        self.assertNotIn("financialfilings.com", headline["cash"]["source"])

        _, markup = web_page.build("byn", "v3", "Dec 27, 2026")
        for item in ('class="wp-block-group jmr-profile"', 'class="jmr-stamp"',
                     'class="jmr-disclosure"', 'data-label="Figure"',
                     '<div class="tot">8.624</div>', "8.624 Moz", "57,435,752"):
            self.assertIn(item, markup)
        self.assertNotIn("financialfilings.com", markup)

    def test_descriptive_source_links_are_escaped(self):
        text = web_page.linkify("Release & filing | https://example.com/resource?a=1&b=2")
        self.assertIn('href="https://example.com/resource?a=1&amp;b=2"', text)
        self.assertIn(">Release &amp; filing</a>", text)
        self.assertNotIn("· link", text)
        multiple = web_page.linkify("Sources | https://example.com/technical-report.pdf | https://example.com/financial-statements.pdf")
        self.assertIn(">Technical report</a>", multiple)
        self.assertIn(">Financial statements</a>", multiple)
        self.assertNotIn(">link ", multiple)
        self.assertEqual(web_page.linkify("<unverified>"), "&lt;unverified&gt;")


if __name__ == "__main__":
    unittest.main()
