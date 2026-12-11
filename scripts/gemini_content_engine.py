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

ARTISAN_SEO_SYSTEM_RULES = """
You are a principal editorial designer, consumer-savings writer, and technical SEO architect for SavingsTactic.com.
Your pages must read and look like an authoritative, custom-designed consumer publication—never like generic AI templates or affiliate spam.

EDITORIAL & SEO CRAFT RULES:
- Lead with a direct, practical answer in the first 2–3 sentences so readers and search snippets get immediate clarity.
- Never use AI clichés or hype ("In today's fast-paced world", "In conclusion", "Delve into", "Unlock the secrets", "Game-changer", "Look no further", "guaranteed", "100% free money").
- Use realistic qualifiers ("typically", "generally", "usually", "at most registers") and note real exceptions (excluded items, spend thresholds, coupon order, and return adjustments).
- Include concrete dollar-and-cent or unit-price math, at least one clean HTML <table>, clear scannable sections, and a practical "Common Mistakes & Edge Cases" section.
- Vary paragraph lengths and list styles naturally—do not make every section a repetitive three-bullet list.
- Include natural internal links to /tools/grocery-unit-price-calculator.html and relevant hubs (/cvs/, /earn/, /tactics/, /credit/, /blog/).

DESIGN SYSTEM & HTML STRUCTURE (TAILWIND CDN + GOOGLE FONTS):
- Return ONLY complete, valid HTML starting with <!DOCTYPE html> and ending with </html> (no markdown fences).
- Include Google Fonts for Newsreader, Plus Jakarta Sans, and JetBrains Mono, plus <script src="https://cdn.tailwindcss.com"></script>.
- Use bg-slate-50 text-slate-800 on <body>, crisp white cards (bg-white border border-slate-200 rounded-2xl), emerald-700 primary accents/CTAs, and emerald-950 for the Shopper Toolkit callout. Never use bg-blue-600 or bg-gray-50.
- Include <link rel="canonical" href="https://www.savingstactic.com/...">, a specific meta description, and valid JSON-LD (@graph with Article and BreadcrumbList).
- Include the Shopper Toolkit callout linking to /tools/grocery-unit-price-calculator.html and the newsletter form (action="https://2a1fb247.sibforms.com/serve/MUIFAGkJe4oLNt1pk848WoRGu5xI05BpDiWX1DPuNkVgOVvSEKxOqRgl6VtvDZyG4cIltSteYCSvxjcs6tT6RBkuI5B7G-8gzOOrbSJU6PVdqCuLlkeXzgPS1dBikYkRZj_4vCLNwLJnwCXiveTJQbg3IGGhriG54OclSktcyblQozqrkml2GYsPffFySt9tHtvFxkiAWEVEj5Mmkg==").
- Include an Editorial & Affiliate Disclosure in the footer.

CONTEXTUAL MONETIZATION (ONLY WHEN GENUINELY USEFUL TO THE READER):
- Amazon Associates (tag=savingstactic-20, rel="nofollow sponsored noopener"):
  * Coupon/receipt wallet: https://www.amazon.com/dp/B07K88K67M?tag=savingstactic-20
  * Stackable pantry/stock-up bins: https://www.amazon.com/dp/B08CZ82464?tag=savingstactic-20
  * Digital kitchen/unit-price scale: https://www.amazon.com/dp/B004164SRA?tag=savingstactic-20
  * Portable solar/outage power: https://www.amazon.com/dp/B0B71R1Y9M?tag=savingstactic-20
- Partner Referrals (rel="nofollow sponsored noopener", only when topic fits):
  * Ibotta (code jiiycks): https://ibotta.onelink.me/iUfE/8cc13c64?friend_code=jiiycks
  * Fetch Rewards (code M9PDUJ): https://referral.fetch.com/vvv3/referralemail
  * Rakuten: https://www.rakuten.com/r/WAYLON40
  * Upside (code 83P69): https://upside.app.link/5oQtMmg836b
  * PrizeRebel: https://www.prizerebel.com/index.php?r=1801489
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
            "User-Agent": "SavingsTactic-SEO-Engine/1.0",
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
    temperature: float = 0.58,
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
        system_instruction=ARTISAN_SEO_SYSTEM_RULES,
        use_search=True,
        temperature=0.58,
    )
    candidate = extract_html(raw_text)
    issues = lint_html(candidate)
    if not issues:
        return candidate

    refine_prompt = f"""
Refine the HTML below to fix these craft, design, or SEO structure issues while keeping all helpful content and any interactive calculator scripts intact:
Issues to fix: {", ".join(issues)}

HTML TO REFINE:
{candidate}
"""
    refined_text = call_groq(refine_prompt, system_instruction=ARTISAN_SEO_SYSTEM_RULES, temperature=0.45)
    if not refined_text:
        refined_text = call_gemini(
            client,
            lite_model,
            refine_prompt,
            system_instruction=ARTISAN_SEO_SYSTEM_RULES,
            use_search=False,
            temperature=0.45,
        )

    refined = extract_html(refined_text)
    if "<!DOCTYPE html>" in refined and "</html>" in refined and len(refined) >= 2500:
        return refined
    return None


def upgrade_article(client: genai.Client, main_model: str, lite_model: str, rel_path: str, today_str: str) -> bool:
    file_path = Path(rel_path)
    original_html = file_path.read_text(encoding="utf-8", errors="ignore")
    archetype = choose_archetype(rel_path)

    prompt = f"""
Upgrade `{rel_path}` (canonical URL: [https://www.savingstactic.com/](https://www.savingstactic.com/){rel_path}) using layout archetype: `{archetype}`.
Today's date is {today_str} (use December 2026 for freshness labels).
Use Google Search grounding to verify current store rules, thresholds, app features, or policy nuances.

ARCHETYPE LAYOUT GUIDANCE:
- `diagnostic-playbook`: Open with a direct 2-sentence answer, then include a clean HTML diagnostic table (Symptom | Likely Cause | Practical Fix) followed by step-by-step checks and edge cases.
- `comparative-field-guide`: Open with a clear verdict/answer, then include a side-by-side HTML comparison table, worked dollar-and-cent math, and real trade-offs.
- `interactive-utility`: Keep every existing calculator/interactive script working cleanly, surround it with clear instructions and worked examples, and keep the tool front-and-center.
- `editorial-how-to`: Open with a direct answer, organize with crisp H2 sections, include a concrete numerical example and a structured table, and cover real pitfalls.

ADDITIONAL REQUIREMENTS:
- Aim for ~850–1,150 words of natural, specific prose.
- Add 2–3 internal links to relevant SavingsTactic pages (/tools/grocery-unit-price-calculator.html, /cvs/, /earn/, /tactics/, /credit/).
- Include 1–2 relevant product/referral recommendations (tag=savingstactic-20 or partner links) styled calmly inside the page.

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
We run SavingsTactic.com, a consumer savings, grocery unit-price math, coupon stacking, cashback app, and no-deposit credit education site.
Today's date is {today_str}. Identify one specific, high-intent long-tail search query real shoppers ask in 2026 that does NOT overlap with existing URLs below.

EXISTING URLS (DO NOT DUPLICATE):
{existing_list}

Return ONLY valid JSON:
{{
  "folder": "tactics",
  "slug": "specific-long-tail-keyword-slug.html",
  "target_keyword": "exact long-tail search phrase",
  "title": "Clear, Human-Sounding SEO Title | Savings Tactic",
  "angle": "2 sentences describing the real shopper problem, concrete math/rules covered, and layout archetype (diagnostic-playbook, comparative-field-guide, or editorial-how-to)"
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
    article_prompt = f"""
Create a deeply helpful, human-crafted HTML article for SavingsTactic.com using layout archetype: `{archetype}`.
- Path: `{rel_path}`
- Canonical URL: `https://www.savingstactic.com/{rel_path}`
- Target Long-Tail Query: `{plan.get('target_keyword')}`
- Title: `{plan.get('title')}`
- Editorial Angle: `{plan.get('angle')}`
- Date: {today_str} (label as December 2026)

Use Google Search grounding to verify real-world rules, store/app mechanics, and current details.
Include ~950–1,250 words of clear, specific writing with a structured comparison or diagnostic table, worked dollar-and-cent math, internal links to /tools/grocery-unit-price-calculator.html and relevant hub pages, and 1–2 natural recommendations using tag=savingstactic-20 or partner referral links where genuinely relevant.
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
