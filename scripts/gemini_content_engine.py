import datetime
import json
import os
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from google import genai
from google.genai import errors, types

UPGRADE_BATCH_SIZE = 2
GEMINI_SPACING_SECONDS = 18
GROQ_SPACING_SECONDS = 2
STATE_FILE = Path("scripts/upgrade_state.json")
AUDIT_FILE = Path("content_priority_audit.md")
SITEMAP_FILE = Path("sitemap.xml")
TARGET_DIRS = ["tools", "tactics", "cvs", "earn", "credit"]
SKIP_FILES = {"index.html"}

ALREADY_DONE_MANUALLY = [
    "earn/how-to-get-free-target-gift-cards-target-circle.html",
    "cvs/cvs-coupon-center-not-printing.html",
]

AFFILIATE_POOL = {
    "coupon_wallet": {
        "label": "Accordion Coupon & Receipt Organizer Wallet",
        "url": "https://www.amazon.com/dp/B07K88K67M?tag=savingstactic-20",
        "note": "Keep paper manufacturer coupons, store reward slips, and itemized receipts sorted by date and category instead of losing them in a bag.",
    },
    "kitchen_scale": {
        "label": "Digital Kitchen Scale (Ounces & Grams)",
        "url": "https://www.amazon.com/dp/B004164SRA?tag=savingstactic-20",
        "note": "Helpful when checking net weight against shelf unit prices or spotting shrinkflation on bulk and pantry items.",
    },
    "storage_bins": {
        "label": "Stackable Clear Pantry & Stock-Up Bins",
        "url": "https://www.amazon.com/dp/B08CZ82464?tag=savingstactic-20",
        "note": "Useful when stocking up on a sale cycle so you can see what you already have on hand before buying more.",
    },
    "solar_power": {
        "label": "Portable Power Station & Backup Gear",
        "url": "https://www.amazon.com/dp/B0B71R1Y9M?tag=savingstactic-20",
        "note": "Practical backup power when comparing emergency prep costs and outage readiness.",
    },
    "ibotta": {
        "label": "Ibotta (referral code: jiiycks)",
        "url": "https://ibotta.onelink.me/iUfE/8cc13c64?friend_code=jiiycks",
        "note": "Check item-specific offers and receipt/linked-account rules before buying; code jiiycks can be entered during sign-up where eligible.",
    },
    "fetch": {
        "label": "Fetch (referral code: M9PDUJ)",
        "url": "https://referral.fetch.com/vvv3/referralemail",
        "note": "Scan eligible grocery and retail receipts for points; referral code M9PDUJ applies to qualifying new accounts.",
    },
    "upside": {
        "label": "Upside (referral code: 83P69)",
        "url": "https://upside.app.link/5oQtMmg836b",
        "note": "Claim the offer in the app before paying at participating gas stations or restaurants and check in/submit the receipt within the window; code 83P69.",
    },
    "rakuten": {
        "label": "Rakuten Cash Back",
        "url": "https://www.rakuten.com/r/WAYLON40",
        "note": "Activate shopping trips before checking out online and watch out for exclusions like gift cards or excluded brands.",
    },
    "prizerebel": {
        "label": "PrizeRebel Rewards",
        "url": "https://www.prizerebel.com/index.php?r=1801489",
        "note": "Compare payout minimums, qualification rates, and time spent per dollar before treating surveys or offers as extra cash.",
    },
}

BANNED_PHRASES = [
    r"\bin today's fast-paced\b",
    r"\bin conclusion\b",
    r"\bdelve into\b",
    r"\bunlock the secrets?\b",
    r"\bgame-?changer\b",
    r"\blook no further\b",
    r"\b100%\s+free\s+money\b",
    r"\bguaranteed\s+cash\b",
    r"\bclaim\s+(your\s+)?free\b",
    r"\bact\s+now\b",
    r"\bget\s+rich\b",
    r"!{2,}",
]

PRACTITIONER_SYSTEM_RULES = """
You are a veteran couponer, grocery math tracker, and practical deal editor writing for SavingsTactic.com.
Your writing sounds like a real, experienced shopper who knows how registers, loyalty apps, spend thresholds, exclusions, and receipt rebates behave in real life—never like an AI template or a pushy ad.

HOW A REAL COUPONER & SHOPPER WRITES:
- Give the direct answer right away in the opening lines so someone standing in the aisle or checking a receipt gets immediate clarity.
- Explain real mechanics clearly: spend vs. reward thresholds, store vs. manufacturer rules, limit per transaction or loyalty account, excluded categories (like gift cards, alcohol, tobacco, or tax), and what happens if an item is returned or a coupon doesn't attach.
- Show concrete dollar-and-cent or per-unit math (for example, shelf price minus coupon/reward divided by net units or ounces) so the reader sees actual net cost, not vague hype.
- Never use robotic AI phrasing, cliché transitions, or exaggerated guarantees ("In today's fast-paced world", "In conclusion", "Delve into", "Unlock the secrets", "Game-changer", "Look no further", "guaranteed", "100% free money").
- Vary paragraph lengths and structure naturally—use clear H2 headings, at least one clean HTML <table>, worked math, and practical "Watch-Outs at Checkout" notes without making every section look identical.

VISUAL & TECHNICAL DESIGN SYSTEM (TAILWIND CDN + GOOGLE FONTS):
- Output ONLY complete, valid HTML starting with <!DOCTYPE html> and ending with </html> (no markdown fences).
- Load Google Fonts for Newsreader, Plus Jakarta Sans, and JetBrains Mono, plus <script src="https://cdn.tailwindcss.com"></script>.
- Use bg-slate-50 text-slate-800 on <body>, crisp white cards (bg-white border border-slate-200 rounded-2xl), emerald-700 primary accents/CTAs, and emerald-950 for the Shopper Toolkit callout. Never use legacy bg-blue-600 or bg-gray-50 classes.
- Include <link rel="canonical" href="https://www.savingstactic.com/...">, a specific meta description, and valid JSON-LD (@graph with Article and BreadcrumbList).
- Include the Shopper Toolkit callout linking to /tools/grocery-unit-price-calculator.html and the newsletter form (action="https://2a1fb247.sibforms.com/serve/MUIFAGkJe4oLNt1pk848WoRGu5xI05BpDiWX1DPuNkVgOVvSEKxOqRgl6VtvDZyG4cIltSteYCSvxjcs6tT6RBkuI5B7G-8gzOOrbSJU6PVdqCuLlkeXzgPS1dBikYkRZj_4vCLNwLJnwCXiveTJQbg3IGGhriG54OclSktcyblQozqrkml2GYsPffFySt9tHtvFxkiAWEVEj5Mmkg==").
- Include an Editorial & Affiliate Disclosure in the footer.

AFFILIATE & REFERRAL LINK RULES:
- Every amazon.com link MUST include ?tag=savingstactic-20.
- Every external affiliate/referral link MUST include target="_blank" rel="nofollow sponsored noopener".
- Only include the specific recommendations provided in the prompt for that article (at most 2), woven naturally into helpful shopper context—never forced or loud.
"""


class QuotaExceededError(Exception):
    pass


def choose_archetype(rel_path: str) -> str:
    lower = rel_path.lower()
    if lower.startswith("tools/") or "calculator" in lower or "utilization" in lower:
        return "interactive-utility"
    if any(
        k in lower
        for k in [
            "not-printing",
            "not-working",
            "not-tracking",
            "disappeared",
            "fail",
            "expired",
            "return",
            "refund",
            "cancel",
            "did-not-pick-up",
            "price-higher",
        ]
    ):
        return "diagnostic-playbook"
    if any(k in lower for k in ["vs-", "stacking", "hacks", "gift-card", "fuel-points", "penny-shopping", "clearance"]):
        return "comparative-field-guide"
    return "editorial-how-to"


def select_affiliate_matches(rel_path: str, text_hint: str = "") -> list[dict]:
    """Selects up to 2 context-relevant affiliate/referral items based on topic."""
    s = f"{rel_path} {text_hint}".lower()

    if any(k in s for k in ["credit-utilization", "build-credit", "security-deposit"]):
        return []

    if any(k in s for k in ["solar", "power-outage", "emergency-food-water"]):
        return [AFFILIATE_POOL["solar_power"]]

    if any(k in s for k in ["fuel-points", "gas-cash-back", "upside"]):
        picks = [AFFILIATE_POOL["upside"]]
        if any(k in s for k in ["grocery", "receipt", "kroger"]):
            picks.append(AFFILIATE_POOL["ibotta"])
        return picks[:2]

    if any(k in s for k in ["unit-price", "price-book", "shrinkflation", "grocery-rebate"]):
        return [AFFILIATE_POOL["kitchen_scale"], AFFILIATE_POOL["ibotta"]]

    if any(k in s for k in ["ibotta", "fetch", "receipt"]):
        return [AFFILIATE_POOL["ibotta"], AFFILIATE_POOL["fetch"]]

    if any(k in s for k in ["panel", "survey", "reward"]):
        return [AFFILIATE_POOL["prizerebel"], AFFILIATE_POOL["fetch"]]

    if any(k in s for k in ["cvs", "extrabucks", "walgreens", "register-rewards", "coupon", "publix", "dollar-general", "kroger", "target", "walmart", "aldi", "sams"]):
        if "not-printing" in s or "not-working" in s or "disappeared" in s:
            return [AFFILIATE_POOL["coupon_wallet"]]
        return [AFFILIATE_POOL["coupon_wallet"], AFFILIATE_POOL["ibotta"]]

    return [AFFILIATE_POOL["rakuten"]]


def format_affiliate_brief(matches: list[dict]) -> str:
    if not matches:
        return "No affiliate or referral links needed for this topic; focus purely on clear rules, math, and internal SavingsTactic links."
    lines = ["Use ONLY these relevant recommendations (maximum 2, placed calmly where helpful):"]
    for item in matches[:2]:
        lines.append(f"- {item['label']}: {item['url']} — Context: {item['note']}")
    return "\n".join(lines)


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


def lint_html(html_str: str) -> list[str]:
    problems = []
    if "<!DOCTYPE html>" not in html_str or "</html>" not in html_str:
        problems.append("Missing DOCTYPE or closing html tag")
    if len(html_str) < 2800:
        problems.append("HTML length too short")
    if re.search(r"\b(bg-blue-600|text-blue-600|bg-gray-50|text-gray-800)\b", html_str):
        problems.append("Contains legacy blue/gray styling classes")
    if "application/ld+json" not in html_str:
        problems.append("Missing JSON-LD schema")
    if "<table" not in html_str.lower():
        problems.append("Missing comparison or diagnostic HTML table")

    amazon_links = re.findall(r'href=["\'](https?://(?:www\.)?amazon\.com/[^"\']*)["\']', html_str, flags=re.IGNORECASE)
    for url in amazon_links:
        if "tag=savingstactic-20" not in url:
            problems.append(f"Amazon link missing tag=savingstactic-20: {url}")

    external_promo_links = re.findall(
        r'<a\b([^>]*)href=["\'](https?://(?:www\.)?(?:amazon\.com|ibotta\.onelink\.me|referral\.fetch\.com|rakuten\.com|upside\.app\.link|prizerebel\.com)[^"\']*)["\']([^>]*)>',
        html_str,
        flags=re.IGNORECASE,
    )
    if len(external_promo_links) > 2:
        problems.append(f"Too many affiliate/referral links ({len(external_promo_links)}); keep to at most 2")
    for before, _, after in external_promo_links:
        attrs = f"{before} {after}".lower()
        if "sponsored" not in attrs or "nofollow" not in attrs:
            problems.append("Affiliate/referral link missing nofollow sponsored attributes")

    for pat in BANNED_PHRASES:
        if re.search(pat, html_str, flags=re.IGNORECASE):
            problems.append(f"Matched banned/AI cliché pattern: {pat}")

    return problems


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


def call_groq(prompt: str, system_instruction: str | None = None, temperature: float = 0.5) -> str | None:
    groq_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not groq_key:
        return None

    model = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile").strip()
    messages = []
    if system_instruction:
        messages.append({"role": "system", "content": system_instruction})
    messages.append({"role": "user", "content": prompt})

    payload = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }).encode("utf-8")

    req = urllib.request.Request(
        "[https://api.groq.com/openai/v1/chat/completions](https://api.groq.com/openai/v1/chat/completions)",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {groq_key}",
            "User-Agent": "SavingsTactic-CouponEngine/1.1",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            time.sleep(GROQ_SPACING_SECONDS)
            return data["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"Groq request fallback ({e}); continuing with Gemini.")
        return None


def call_gemini(
    client: genai.Client,
    model_id: str,
    prompt: str,
    system_instruction: str | None = None,
    use_search: bool = False,
    temperature: float = 0.55,
) -> str:
    tools = [types.Tool(google_search=types.GoogleSearch())] if use_search else None
    config = types.GenerateContentConfig(
        system_instruction=system_instruction,
        tools=tools,
        temperature=temperature,
        http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=1)),
    )
    try:
        resp = client.models.generate_content(
            model=model_id,
            contents=prompt,
            config=config,
        )
    except errors.APIError as e:
        if e.code == 429 or "RESOURCE_EXHAUSTED" in str(e):
            raise QuotaExceededError(f"Gemini API rate/quota limit (429): {e}") from e
        raise
    time.sleep(GEMINI_SPACING_SECONDS)
    return resp.text or ""


def generate_with_craft_check(client: genai.Client, main_model: str, lite_model: str, prompt: str) -> str | None:
    raw_text = call_gemini(
        client,
        main_model,
        prompt,
        system_instruction=PRACTITIONER_SYSTEM_RULES,
        use_search=True,
        temperature=0.55,
    )
    candidate = extract_html(raw_text)
    issues = lint_html(candidate)
    if not issues:
        return candidate

    refine_prompt = f"""
Fix these exact issues in the HTML below while preserving all helpful shopper guidance, tables, and any interactive calculator scripts:
Issues to fix: {", ".join(issues)}

HTML TO FIX:
{candidate}
"""
    refined_text = call_groq(refine_prompt, system_instruction=PRACTITIONER_SYSTEM_RULES, temperature=0.4)
    if not refined_text:
        refined_text = call_gemini(
            client,
            lite_model,
            refine_prompt,
            system_instruction=PRACTITIONER_SYSTEM_RULES,
            use_search=False,
            temperature=0.4,
        )

    refined = extract_html(refined_text)
    if "<!DOCTYPE html>" in refined and "</html>" in refined and len(refined) >= 2500:
        return refined
    return None


def upgrade_article(client: genai.Client, main_model: str, lite_model: str, rel_path: str, today_str: str) -> bool:
    file_path = Path(rel_path)
    original_html = file_path.read_text(encoding="utf-8", errors="ignore")
    archetype = choose_archetype(rel_path)
    affiliate_matches = select_affiliate_matches(rel_path, original_html[:1500])
    affiliate_brief = format_affiliate_brief(affiliate_matches)

    prompt = f"""
Upgrade `{rel_path}` (canonical URL: [https://www.savingstactic.com/](https://www.savingstactic.com/){rel_path}) using layout archetype: `{archetype}`.
Today's date is {today_str} (label as December 2026).
Use Google Search grounding to check current store rules, spend thresholds, app mechanics, and real-world edge cases.

ARCHETYPE STRUCTURE:
- `diagnostic-playbook`: Open with a direct 2-sentence answer, then provide a clean HTML diagnostic table (Symptom | Likely Cause | Practical Fix) plus checkout/app checks and edge cases.
- `comparative-field-guide`: Open with a direct answer, then provide a side-by-side HTML comparison table, worked dollar-and-cent math, and real trade-offs.
- `interactive-utility`: Keep every existing calculator/interactive script working cleanly, surround it with clear instructions and worked examples, and keep the tool front-and-center.
- `editorial-how-to`: Open with a direct answer, organize with clear H2 sections, include a concrete numerical example and a structured table, and detail real-world pitfalls.

AFFILIATE & INTERNAL LINKING PLAN:
{affiliate_brief}
- Include 2–3 natural internal links to relevant SavingsTactic pages (/tools/grocery-unit-price-calculator.html, /cvs/, /earn/, /tactics/, /credit/).
- Aim for ~850–1,150 words of clear, natural, practitioner-grade prose.

EXISTING HTML:
{original_html}
"""

    new_html = generate_with_craft_check(client, main_model, lite_model, prompt)
    if not new_html:
        print(f"Skipping write for {rel_path}: failed craft validation.")
        return False

    file_path.write_text(new_html, encoding="utf-8")
    print(f"Upgraded ({archetype}): {rel_path}")
    return True


def create_daily_longtail_article(
    client: genai.Client, main_model: str, lite_model: str, existing_pages: list[str], today_str: str
) -> str | None:
    existing_list = "\n".join(f"- {p}" for p in existing_pages)

    plan_prompt = f"""
We run SavingsTactic.com, a practical couponing, grocery unit-price math, cashback receipt stacking, and no-deposit credit education site.
Today's date is {today_str}. Pick one specific, high-intent long-tail search query real shoppers ask in 2026 that does NOT overlap with existing URLs below.

EXISTING URLS (DO NOT DUPLICATE):
{existing_list}

Return ONLY valid JSON:
{{
  "folder": "tactics",
  "slug": "specific-long-tail-keyword-slug.html",
  "target_keyword": "exact long-tail search phrase",
  "title": "Clear, Practical Shopper Title | Savings Tactic",
  "angle": "2 sentences describing the exact checkout/app/math problem solved and concrete example"
}}
Allowed values for "folder": "tactics", "cvs", "earn", or "credit".
"""

    raw_plan = call_groq(plan_prompt, temperature=0.65)
    if not raw_plan:
        raw_plan = call_gemini(
            client,
            lite_model,
            plan_prompt,
            system_instruction=None,
            use_search=False,
            temperature=0.65,
        )

    raw_plan = raw_plan.strip()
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

    archetype = choose_archetype(rel_path)
    hint = f"{plan.get('target_keyword', '')} {plan.get('title', '')} {plan.get('angle', '')}"
    affiliate_brief = format_affiliate_brief(select_affiliate_matches(rel_path, hint))

    article_prompt = f"""
Create a practical, deeply helpful HTML guide for SavingsTactic.com using layout archetype: `{archetype}`.
- Path: `{rel_path}`
- Canonical URL: `https://www.savingstactic.com/{rel_path}`
- Target Long-Tail Query: `{plan.get('target_keyword')}`
- Title: `{plan.get('title')}`
- Editorial Angle: `{plan.get('angle')}`
- Date: {today_str} (label as December 2026)

Use Google Search grounding to verify real-world store rules, thresholds, and app mechanics.
Include ~950–1,250 words of experienced shopper guidance, a structured HTML table, worked dollar-and-cent math, internal links to /tools/grocery-unit-price-calculator.html and relevant hub pages, and follow this affiliate brief:
{affiliate_brief}
"""

    new_html = generate_with_craft_check(client, main_model, lite_model, article_prompt)
    if not new_html:
        print(f"Skipping new article {rel_path}: failed craft validation.")
        return None

    out_path = Path(rel_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(new_html, encoding="utf-8")
    append_to_sitemap(rel_path, today_str)
    print(f"Created new long-tail article ({archetype}): {rel_path}")
    return rel_path


def main() -> None:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is missing.")

    main_model = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash").strip()
    lite_model = os.environ.get("GEMINI_LITE_MODEL", "gemini-3.5-flash-lite").strip()
    client = genai.Client(api_key=api_key)
    today_str = datetime.date.today().isoformat()

    root = Path(".")
    state = load_state()
    upgraded_set = set(state["upgraded"])

    candidates = [p for p in get_ordered_candidates(root) if p not in upgraded_set]
    batch = candidates[:UPGRADE_BATCH_SIZE]

    try:
        for rel_path in batch:
            if upgrade_article(client, main_model, lite_model, rel_path, today_str):
                upgraded_set.add(rel_path)

        all_pages = get_all_existing_pages(root)
        new_article = create_daily_longtail_article(client, main_model, lite_model, all_pages, today_str)
        if new_article:
            state["created"].append(new_article)
            upgraded_set.add(new_article)
    except QuotaExceededError as qe:
        print(f"Stopped gracefully due to API quota/rate limit: {qe}")
    finally:
        state["upgraded"] = sorted(upgraded_set)
        save_state(state)


if __name__ == "__main__":
    main()
