import datetime
import json
import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from google import genai
from google.genai import types

UPGRADE_BATCH_SIZE = 3
STATE_FILE = Path("scripts/upgrade_state.json")
AUDIT_FILE = Path("content_priority_audit.md")
SITEMAP_FILE = Path("sitemap.xml")
TARGET_DIRS = ["tools", "tactics", "cvs", "earn", "credit"]
SKIP_FILES = {"index.html"}

ALREADY_DONE_MANUALLY = [
    "earn/how-to-get-free-target-gift-cards-target-circle.html",
    "cvs/cvs-coupon-center-not-printing.html",
]

BRAND_AND_STYLE_RULES = """
You are a senior consumer-savings editor and technical SEO strategist writing for SavingsTactic.com.
Write like a sharp, practical, trustworthy human shopper—never like a hype-filled marketer or generic AI.

STRICT EDITORIAL & TONE RULES:
- Never use robotic filler ("In today's fast-paced world", "In conclusion", "Delve into", "Unlock the secrets", "Game-changer", "Look no further").
- Never make absolute guarantees ("always", "never", "100%", "guaranteed", "free money"). Use realistic, accurate qualifiers ("typically", "generally", "usually", "at most registers") and explain real exceptions (like store return clawbacks, spend thresholds, and excluded items).
- Start with a concrete, direct answer in the first paragraph so readers immediately get what they came for.
- Use worked dollar-and-cent examples, comparison tables, and scannable step-by-step checklists.
- Keep sentences varied and natural; include practical watch-outs that prove real register/app experience.

VISUAL & TECHNICAL HTML REQUIREMENTS (TAILWIND CDN):
- Return ONLY complete, valid HTML starting with <!DOCTYPE html> and ending with </html> (no markdown fences).
- Use Tailwind CSS via <script src="https://cdn.tailwindcss.com"></script>.
- Color system: bg-slate-50 text-slate-800 body, white cards with border-slate-200 rounded-2xl, emerald-700 primary buttons/accents, emerald-950 dark callout box. Do NOT use old bg-blue-600 or bg-gray-50 classes.
- Include the standard SavingsTactic sticky header (<header>) with links to /tools/, /tactics/, /cvs/, /earn/, /credit/, /blog/, and /tools/grocery-unit-price-calculator.html.
- Include canonical link (<link rel="canonical" href="https://www.savingstactic.com/...">), meta description, and valid JSON-LD schema (@graph with Article and BreadcrumbList).
- Include the Free Shopper Toolkit callout linking to /tools/grocery-unit-price-calculator.html and the Brevo newsletter form (action="https://2a1fb247.sibforms.com/serve/MUIFAGkJe4oLNt1pk848WoRGu5xI05BpDiWX1DPuNkVgOVvSEKxOqRgl6VtvDZyG4cIltSteYCSvxjcs6tT6RBkuI5B7G-8gzOOrbSJU6PVdqCuLlkeXzgPS1dBikYkRZj_4vCLNwLJnwCXiveTJQbg3IGGhriG54OclSktcyblQozqrkml2GYsPffFySt9tHtvFxkiAWEVEj5Mmkg==").
- Include an honest Editorial & Affiliate Disclosure in the footer.

MONETIZATION & AFFILIATE LINKS (ONLY USE WHERE GENUINELY RELEVANT TO THE TOPIC):
- Amazon Associates (tag=savingstactic-20, rel="nofollow sponsored noopener"):
  * Receipt/coupon storage: https://www.amazon.com/dp/B07K88K67M?tag=savingstactic-20 (Accordion Coupon & Receipt Organizer Wallet)
  * Bulk/pantry stock-up storage: https://www.amazon.com/dp/B08CZ82464?tag=savingstactic-20 (Heavy-Duty Stackable Clear Storage Bins)
  * Household/unit-price kitchen scale: https://www.amazon.com/dp/B004164SRA?tag=savingstactic-20 (Digital Kitchen Food Scale for Oz/Gram Unit Checks)
  * Emergency/outage gear: https://www.amazon.com/dp/B0B71R1Y9M?tag=savingstactic-20 (Portable Solar Power Station)
- Partner Referral Programs (rel="nofollow sponsored noopener", only when topic fits):
  * Ibotta (code jiiycks): https://ibotta.onelink.me/iUfE/8cc13c64?friend_code=jiiycks
  * Fetch Rewards (code M9PDUJ): https://referral.fetch.com/vvv3/referralemail
  * Rakuten: https://www.rakuten.com/r/WAYLON40
  * Upside (code 83P69): https://upside.app.link/5oQtMmg836b
  * PrizeRebel: https://www.prizerebel.com/index.php?r=1801489
"""


def extract_html(text: str) -> str:
    cleaned = text.strip()
    cleaned = re.sub(r"^```html\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"^```\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    start = cleaned.find("<!DOCTYPE html>")
    end = cleaned.rfind("</html>")
    if start != -1 and end != -1:
        return cleaned[start : end + 7]
    return cleaned


def get_all_existing_pages(root: Path) -> list[str]:
    pages = []
    for folder in TARGET_DIRS:
        d = root / folder
        if d.exists():
            for f in sorted(d.rglob("*.html")):
                if f.name not in SKIP_FILES:
                    pages.append(f.as_posix())
    return pages


def get_ordered_candidates(root: Path) -> list[str]:
    ordered = []
    if AUDIT_FILE.exists():
        audit_text = AUDIT_FILE.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r"`([^`]+\.html)`", audit_text):
            p = m.group(1).strip()
            if (root / p).exists() and p not in ordered:
                ordered.append(p)
    for rel in get_all_existing_pages(root):
        if rel not in ordered:
            ordered.append(rel)
    return ordered


def load_state() -> dict:
    if STATE_FILE.exists():
        try:
            data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            upgraded = set(data.get("upgraded", [])) | set(ALREADY_DONE_MANUALLY)
            return {
                "upgraded": sorted(upgraded),
                "created": data.get("created", []),
            }
        except Exception:
            pass
    return {"upgraded": sorted(set(ALREADY_DONE_MANUALLY)), "created": []}


def save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def append_to_sitemap(rel_path: str, lastmod: str) -> None:
    if not SITEMAP_FILE.exists():
        return
    url = f"[https://www.savingstactic.com/](https://www.savingstactic.com/){rel_path}"
    raw_xml = SITEMAP_FILE.read_text(encoding="utf-8")
    if url in raw_xml:
        return

    ET.register_namespace("", "[http://www.sitemaps.org/schemas/sitemap/0.9](http://www.sitemaps.org/schemas/sitemap/0.9)")
    tree = ET.parse(SITEMAP_FILE)
    root = tree.getroot()
    ns = "{[http://www.sitemaps.org/schemas/sitemap/0.9](http://www.sitemaps.org/schemas/sitemap/0.9)}"

    url_el = ET.SubElement(root, f"{ns}url")
    loc_el = ET.SubElement(url_el, f"{ns}loc")
    loc_el.text = url
    mod_el = ET.SubElement(url_el, f"{ns}lastmod")
    mod_el.text = lastmod
    freq_el = ET.SubElement(url_el, f"{ns}changefreq")
    freq_el.text = "monthly"
    prio_el = ET.SubElement(url_el, f"{ns}priority")
    prio_el.text = "0.80"

    ET.indent(tree, space="  ")
    tree.write(SITEMAP_FILE, encoding="utf-8", xml_declaration=True)


def upgrade_article(client: genai.Client, model_id: str, rel_path: str, today_str: str) -> bool:
    file_path = Path(rel_path)
    original_html = file_path.read_text(encoding="utf-8", errors="ignore")

    prompt = f"""
Upgrade the existing SavingsTactic page at `{rel_path}` (canonical URL: [https://www.savingstactic.com/](https://www.savingstactic.com/){rel_path}).
Today's date is {today_str}. Use Google Search grounding to double-check current store policies, thresholds, or app rules mentioned on this page so every detail is accurate and helpful.

GOALS FOR THIS UPGRADE:
1. Keep any working interactive JavaScript calculator or tool logic intact if this page contains one!
2. Expand thin sections into 800–1,100 words of genuinely useful, plain-English shopper guidance with concrete dollar examples, a quick-scan comparison or rules table, and common pitfalls to avoid.
3. Include 2–3 natural internal links to relevant SavingsTactic tools or hub pages (such as /tools/grocery-unit-price-calculator.html, /cvs/, /earn/, /tactics/, or /credit/).
4. Include 1–2 genuinely helpful, context-matched product or referral recommendations (using tag=savingstactic-20 or the listed referral links) without sounding salesy.
5. Set the updated date to December 2026 and follow all visual, schema, and anti-AI-cliché rules.

EXISTING HTML TO UPGRADE:
{original_html}
"""

    response = client.models.generate_content(
        model=model_id,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=BRAND_AND_STYLE_RULES,
            tools=[types.Tool(google_search=types.GoogleSearch())],
            temperature=0.6,
        ),
    )

    new_html = extract_html(response.text or "")
    if "<!DOCTYPE html>" not in new_html or "</html>" not in new_html or len(new_html) < 2500:
        print(f"Skipping write for {rel_path}: invalid or unexpectedly short HTML output.")
        return False

    file_path.write_text(new_html, encoding="utf-8")
    print(f"Upgraded via Gemini: {rel_path}")
    return True


def create_daily_longtail_article(
    client: genai.Client, model_id: str, existing_pages: list[str], today_str: str
) -> str | None:
    existing_list = "\n".join(f"- {p}" for p in existing_pages)

    plan_prompt = f"""
We run SavingsTactic.com, a consumer savings, grocery unit-price math, coupon stacking, cashback app, and no-deposit credit education site.
Today's date is {today_str}. Use Google Search to find a high-intent, specific long-tail search query that real shoppers search for in 2026 (for example: specific store pickup coupon quirks, receipt app stacking limits, shrinkflation unit-price traps, gas cashback stacking, or statement-date credit utilization tactics) that is NOT already covered by our existing URLs below.

EXISTING URLS (DO NOT DUPLICATE):
{existing_list}

Respond with ONLY valid JSON in this exact format:
{{
  "folder": "tactics",
  "slug": "specific-long-tail-keyword-slug.html",
  "target_keyword": "exact long-tail search phrase",
  "title": "Human-friendly SEO Title | Savings Tactic",
  "angle": "2-sentence summary of the specific problem solved and concrete example to include"
}}
Allowed values for "folder": "tactics", "cvs", "earn", or "credit".
"""

    plan_resp = client.models.generate_content(
        model=model_id,
        contents=plan_prompt,
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())],
            temperature=0.7,
        ),
    )

    raw_plan = (plan_resp.text or "").strip()
    raw_plan = re.sub(r"^```json\s*", "", raw_plan, flags=re.IGNORECASE)
    raw_plan = re.sub(r"^```\s*", "", raw_plan)
    raw_plan = re.sub(r"\s*```$", "", raw_plan)

    try:
        plan = json.loads(raw_plan)
    except Exception as e:
        print(f"Could not parse article plan JSON: {e}")
        return None

    folder = plan.get("folder", "tactics").strip().strip("/")
    if folder not in {"tactics", "cvs", "earn", "credit"}:
        folder = "tactics"

    slug = re.sub(r"[^a-z0-9\-]", "", plan.get("slug", "").lower().replace(".html", ""))
    if not slug:
        return None
    rel_path = f"{folder}/{slug}.html"

    if Path(rel_path).exists() or rel_path in existing_pages:
        print(f"Planned slug already exists: {rel_path}")
        return None

    article_prompt = f"""
Write a complete, deeply researched, human-sounding HTML article for SavingsTactic.com.
- File path: `{rel_path}`
- Canonical URL: `https://www.savingstactic.com/{rel_path}`
- Target Long-Tail Query: `{plan.get('target_keyword')}`
- Page Title: `{plan.get('title')}`
- Editorial Angle: `{plan.get('angle')}`
- Date: {today_str}

Use Google Search grounding to verify current store rules, app terms, or policy details so the guide is accurate and grounded in real shopper experience.
Include:
1. A direct, practical answer in the first 2–3 sentences.
2. 900–1,200 words organized with clear H2 sections, a worked dollar-and-cent math example, a quick-reference HTML table, and a "What Usually Goes Wrong at Checkout / In the App" troubleshooting section.
3. Natural internal links to /tools/grocery-unit-price-calculator.html and relevant hub pages (/earn/, /cvs/, /tactics/, /credit/).
4. 1–2 relevant, non-pushy recommendations from our Amazon Associates (tag=savingstactic-20) or partner referral catalog where they genuinely help the reader.
"""

    art_resp = client.models.generate_content(
        model=model_id,
        contents=article_prompt,
        config=types.GenerateContentConfig(
            system_instruction=BRAND_AND_STYLE_RULES,
            tools=[types.Tool(google_search=types.GoogleSearch())],
            temperature=0.65,
        ),
    )

    new_html = extract_html(art_resp.text or "")
    if "<!DOCTYPE html>" not in new_html or "</html>" not in new_html or len(new_html) < 3000:
        print(f"Skipping new article {rel_path}: invalid or too short HTML.")
        return None

    out_path = Path(rel_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(new_html, encoding="utf-8")
    append_to_sitemap(rel_path, today_str)
    print(f"Created new long-tail article: {rel_path}")
    return rel_path


def main() -> None:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is missing.")

    model_id = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash").strip()
    client = genai.Client(api_key=api_key)
    today_str = datetime.date.today().isoformat()

    root = Path(".")
    state = load_state()
    upgraded_set = set(state["upgraded"])

    candidates = [p for p in get_ordered_candidates(root) if p not in upgraded_set]
    batch = candidates[:UPGRADE_BATCH_SIZE]

    for rel_path in batch:
        if upgrade_article(client, model_id, rel_path, today_str):
            upgraded_set.add(rel_path)

    all_pages = get_all_existing_pages(root)
    new_article = create_daily_longtail_article(client, model_id, all_pages, today_str)
    if new_article:
        state["created"].append(new_article)
        upgraded_set.add(new_article)

    state["upgraded"] = sorted(upgraded_set)
    save_state(state)


if __name__ == "__main__":
    main()
