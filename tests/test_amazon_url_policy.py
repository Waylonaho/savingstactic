import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch


MODULE_PATH = Path(__file__).parents[1] / "scripts" / "gemini_content_engine.py"
google = types.ModuleType("google")
google_genai = types.ModuleType("google.genai")
google_genai.Client = type("Client", (), {})
google_genai.errors = types.ModuleType("google.genai.errors")
google_genai.types = types.ModuleType("google.genai.types")
google.genai = google_genai
sys.modules.setdefault("google", google)
sys.modules.setdefault("google.genai", google_genai)
sys.modules.setdefault("google.genai.errors", google_genai.errors)
sys.modules.setdefault("google.genai.types", google_genai.types)
spec = importlib.util.spec_from_file_location("gemini_content_engine", MODULE_PATH)
engine = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(engine)


APPROVED_URLS = tuple(engine.APPROVED_AMAZON_URLS)
APPROVED_URL = next(url for url in APPROVED_URLS if "B0DHH3JRLR" in url)
AMAZON_HOST = "amazon" + ".com"
UNAPPROVED_ASIN = "B08" + "CZ82464"
INVALID_URL = f"https://www.{AMAZON_HOST}/dp/{UNAPPROVED_ASIN}?tag=savingstactic-20"


def negative_urls() -> dict[str, str]:
    base = f"https://www.{AMAZON_HOST}/dp/B0DHH3JRLR"
    return {
        "search": f"https://www.{AMAZON_HOST}/s?k=storage+bins&tag=savingstactic-20",
        "wrong tag": f"{base}?tag=other-tag",
        "extra params": f"{base}?tag=savingstactic-20&ref=extra",
        "whitespace around equals": f"{base}?tag=other-tag",
        "protocol-relative": f"//www.{AMAZON_HOST}/dp/{UNAPPROVED_ASIN}?tag=savingstactic-20",
        "shortened": f"https://amzn.{ 'to' }/d/short-link",
        "scheme-less": f"www.{AMAZON_HOST}/dp/{UNAPPROVED_ASIN}?tag=savingstactic-20",
    }


def html_with_amazon(url: str, *, href_syntax: str = "quoted") -> str:
    if href_syntax == "unquoted":
        href = f"href={url}"
    elif href_syntax == "spaced":
        href = f"href = \"{url}\""
    else:
        href = f'href="{url}"'
    return (
        '<!DOCTYPE html><html><head><script type="application/ld+json">{}</script>'
        '</head><body><a '
        + href
        + ' rel="nofollow sponsored noopener" target="_blank">product</a>'
        '<a href="/authors.html">authors</a>'
        '<a href="/affiliate-disclosure.html">disclosure</a>'
        '<table><tr><td>Reference</td></tr></table><svg></svg>'
        + (" editorial content" * 400)
        + "</body></html>"
    )


class AmazonUrlPolicyTests(unittest.TestCase):
    def test_approved_and_retired_asins(self):
        self.assertEqual(engine.APPROVED_AMAZON_ASINS, {"B0DHH3JRLR", "B0CZDX262N", "B004164SRA"})
        for retired_asin in ("B07K88K67M", "B0B71R1Y9M"):
            url = f"https://www.{AMAZON_HOST}/dp/{retired_asin}?tag=savingstactic-20"
            issues = engine.lint_html(html_with_amazon(url))
            self.assertTrue(any("not an approved exact URL" in issue for issue in issues), issues)

    def test_lint_accepts_only_exact_approved_amazon_url(self):
        for approved_url in APPROVED_URLS:
            with self.subTest(url=approved_url):
                approved_issues = engine.lint_html(html_with_amazon(approved_url))
                self.assertFalse(
                    any("Amazon link" in issue for issue in approved_issues), approved_issues
                )

        invalid_issues = engine.lint_html(html_with_amazon(INVALID_URL))
        self.assertTrue(
            any("not an approved exact URL" in issue for issue in invalid_issues),
            invalid_issues,
        )

    def test_lint_rejects_amazon_href_forms_that_regex_extraction_missed(self):
        cases = negative_urls()
        for label, url in cases.items():
            with self.subTest(case=label):
                href_syntax = "spaced" if label == "whitespace around equals" else (
                    "unquoted" if label == "protocol-relative" else "quoted"
                )
                issues = engine.lint_html(html_with_amazon(url, href_syntax=href_syntax))
                self.assertTrue(
                    any("not an approved exact URL" in issue for issue in issues),
                    (label, issues),
                )

    def test_lint_decodes_html_character_references_in_href(self):
        encoded_path = APPROVED_URL.replace("/", "&#x2F;", 1)
        issues = engine.lint_html(html_with_amazon(encoded_path))
        self.assertFalse(any("Amazon link" in issue for issue in issues), issues)

    def test_upside_selection_has_no_personal_referral_destination(self):
        self.assertEqual(engine.select_affiliate_matches("fuel-points-guide"), [])

        grocery_matches = engine.select_affiliate_matches(
            "gas-cash-back-and-grocery-receipts"
        )
        self.assertEqual([match["label"] for match in grocery_matches], ["Ibotta (referral code jiiycks)"])
        self.assertTrue(
            all(
                "upside" not in str(match).lower()
                and "83p69" not in str(match).lower()
                for match in grocery_matches
            ),
            grocery_matches,
        )

    def test_generator_refuses_invalid_refinement_and_fallback(self):
        invalid_html = html_with_amazon(INVALID_URL)
        with patch.object(engine, "build_model_chain", return_value=[]), patch.object(
            engine,
            "run_with_rotation_and_handoff",
            side_effect=[(invalid_html, "offline"), (invalid_html, "offline-refine")],
        ):
            result = engine.generate_with_craft_check(
                client=None,
                main_model="offline-main",
                lite_model="offline-lite",
                prompt="offline test",
                task_key="offline-amazon-policy",
                cooldown_ids=set(),
                fail_counts={},
            )

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
