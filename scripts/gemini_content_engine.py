import datetime
import html
import json
import os
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from google import genai
from google.genai import errors, types

UPGRADE_BATCH_SIZE = 2
GEMINI_SPACING_SECONDS = 18
GROQ_SPACING_SECONDS = 2
OPENROUTER_SPACING_SECONDS = 2
MAX_FAILURES_PER_TARGET = 2

STATE_FILE = Path("scripts/upgrade_state.json")
AUDIT_FILE = Path("content_priority_audit.md")
SITEMAP_FILE = Path("sitemap.xml")
TARGET_DIRS = ["tools", "tactics", "rewards", "earn", "credit"]
SKIP_FILES = {"index.html"}

ALREADY_DONE_MANUALLY = [
    "earn/how-to-get-free-target-gift-cards-target-circle.html",
    "rewards/cvs-coupon-center-not-printing.html",
]

HANDOFF_STATE: dict[str, str] = {}

APPROVED_AMAZON_ASINS = frozenset({"B07K88K67M", "B0B71R1Y9M", "B004164SRA"})
APPROVED_AMAZON_URLS = frozenset(
    f"https://www.amazon.com/dp/{asin}?tag=savingstactic-20"
    for asin in APPROVED_AMAZON_ASINS
)

AFFILIATE_POOL = {
    "coupon_wallet": {
        "label": "accordion coupon and receipt organizer wallet",
        "url": "https://www.amazon.com/dp/B07K88K67M?tag=savingstactic-20",
        "note": "Weave naturally into advice about keeping paper coupons, ExtraBucks/Register Rewards slips, and itemized receipts sorted by expiration date.",
    },
    "kitchen_scale": {
        "label": "digital kitchen scale",
        "url": "https://www.amazon.com/dp/B004164SRA?tag=savingstactic-20",
        "note": "Weave naturally into advice about weighing net ounces/grams to catch shrinkflation or verify bulk unit prices.",
    },
    "solar_power": {
        "label": "portable solar power station",
        "url": "https://www.amazon.com/dp/B0B71R1Y9M?tag=savingstactic-20",
        "note": "Weave naturally into emergency outage preparedness and backup power cost comparisons.",
    },
    "ibotta": {
        "label": "Ibotta (referral code jiiycks)",
        "url": "https://ibotta.onelink.me/iUfE/8cc13c64?friend_code=jiiycks",
        "note": "Mention naturally when discussing stacking item-level grocery rebates on top of store sales or digital coupons; note code jiiycks.",
    },
    "fetch": {
        "label": "Fetch (referral code M9PDUJ)",
        "url": "https://referral.fetch.com/vvv3/referralemail",
        "note": "Mention naturally when discussing scanning itemized receipts for baseline points; note code M9PDUJ.",
    },
    "rakuten": {
        "label": "Rakuten",
        "url": "https://www.rakuten.com/r/WAYLON40",
        "note": "Mention naturally for online pickup/shipped orders where a portal cash-back trip can stack with store promos.",
    },
    "prizerebel": {
        "label": "PrizeRebel",
        "url": "https://www.prizerebel.com/index.php?r=1801489",
        "note": "Mention naturally when comparing consumer survey/offer panels and realistic payout thresholds.",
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
    r"\bwithout breaking the bank\b",
    r"\btake your .* to the next level\b",
    r"\bnavigating the world of\b",
    r"!{2,}",
]

EDITORIAL_DESIGN_SYSTEM = """
You are the Managing Editor and Principal Design Engineer of SavingsTactic.com.
Design and write like an independent consumer-savings publication with calm editorial craft: warm paper surfaces, forest-ink typography, ruled dividers, concrete register/unit math, and zero AI template clichés.

ANTI-AI EDITORIAL CRAFT (CRITICAL):
- Vary sentence length and paragraph rhythm naturally. Mix crisp 1–2 sentence paragraphs with 3–4 sentence paragraphs that explain why a rule behaves a certain way.
- Never wrap every section in a bordered card or badge pill. Let prose sit cleanly on the page (max-w-3xl, space-y-6), separated by subtle hairlines or headings, using containers only for: (1) a concise Receipt / Unit Ledger summary, (2) a clean HTML comparison/rule table, (3) an interactive calculator, or (4) the Shopper Reference strip.
- Avoid repetitive "Bold Lead-In:" bullet lists. Write flowing prose paragraphs first, and use lists only when genuinely helpful.
- Open straight with the practical answer and concrete numbers—no throat-clearing intros, hype, or stock transitions.
- Show concrete register/app/unit math (e.g., Shelf Price -> Store/Digital Coupon -> Reward/Rebate -> Net Out-of-Pocket) along with real exceptions like spend thresholds, exclusions, and return clawbacks.
- Never use banned phrases: "In today's fast-paced", "In conclusion", "Delve into", "Unlock the secrets", "Game-changer", "Look no further", "Without breaking the bank", "Take your ... to the next level", "Navigating the world of", "guaranteed", "100% free money".





- Keep any email signup or cheat-sheet form conversational and human ("Grocery & Deal Notes", "Want the ounce & stock-up cheat sheet?", "Send it over") rather than sounding like a generic SaaS lead-magnet template.

- State the site's purpose plainly when introducing unit math: "Our goal is to do the hard math to help you save money and take the confusion out of shopping."

EXACT VISUAL & RHYTHM LOCK (CRITICAL — MATCH THIS ON ALL PAGES):
- Typography: Use Helvetica Neue / Helvetica / Arial for headings (font-heading) and Arial / Helvetica for body copy (font-sans), with system monospace for numbers. Do NOT load Google Fonts.
- Palette: Crisp white (bg-white) canvas, slate-50/100 ruled surfaces, border-slate-200 borders, #111827 charcoal ink, #0F3D68 editorial navy links/buttons, and #B45309 warm amber category kickers.
- Header: Use the custom SVG emblem (navy rounded square with white ledger lines + upward tick and amber dot) beside "SavingsTactic", and label the primary tool button "Deal Math Tool" linking to /tools/grocery-unit-price-calculator.html.
- Visuals & Rhythm: Include a clean inline <svg> comparison chart or diagram where helpful, present calculator/math totals as a natural inline summary line rather than stacked dashboard cards, and write flowing paragraphs with varied lengths.

ANTI-TEMPLATE & MOBILE TABLE PRECISION (CRITICAL):
- Do NOT repeat the exact same section skeleton on every block. Vary paragraph lengths, omit decorative cards where plain editorial prose on the #F7F5F0 canvas is cleaner, and avoid formulaic AI headings.
- Keep product names, capacities, and wattage ratings on a single line inside tables using whitespace-nowrap on those cells/links so mobile viewports scroll horizontally cleanly instead of breaking model names or numbers mid-line.
- Limit em-dashes (—) to at most 1–2 per section so sentences read naturally rather than over-polished.

MOBILE & CONTRAST HARDENING (CRITICAL):
- Wrap EVERY <table> inside <div class="w-full overflow-x-auto my-6 border border-[#1C1B18]/15 rounded"> and give the table min-w-[560px] w-full text-left border-collapse so mobile viewports never crush column labels into narrow vertical strips.
- Never put dark text on dark green (#143628) or dark charcoal backgrounds: any text or subheading inside a dark surface MUST use light ink (text-[#F7F5F0] or text-white/85).
- For the newsletter email input, style it cleanly with bg-white text-[#1C1B18] placeholder-[#1C1B18]/55 so placeholder text is always legible.
- Never include personal names ("Waylon Aho"); always attribute articles to "SavingsTactic Editorial Desk".

BESPOKE DESIGN & PAGE ARCHITECTURE:
- Output ONLY complete, valid HTML starting with <!DOCTYPE html> and ending with </html> (no markdown fences).
- Load Google Fonts (Fraunces, Plus Jakarta Sans, JetBrains Mono) and <script src="https://cdn.tailwindcss.com"></script> configured with fontFamily serif/sans/mono.
- Palette: bg-[#F7F5F0] text-[#1C1B18] paper canvas, white or #F2EFE9 ruled surfaces with border-[#1C1B18]/15, #143628 forest ink/accents, and #143628 dark reference strip. Never use bg-blue-600, bg-gray-50, or loud badge-pill clutter.
- Header: Sticky top bar with Savings Tactic wordmark, links to /tools/, /tactics/, /rewards/, /earn/, /credit/, and CTA button to /tools/grocery-unit-price-calculator.html.
- Author & Verification Byline under H1: Link to /authors.html ("By SavingsTactic Editorial Desk") and /editorial-guidelines.html ("Verified by SavingsTactic Research Desk • Updated Dec 2026").
- Include a compact "On This Page" jump-link Table of Contents (<nav aria-label="Table of Contents">) linking to main H2 section IDs.
- Include at least one clean HTML <table> AND a worked math breakdown ledger using tabular monospace numbers.
- Include the Shopper Reference callout linking to /tools/grocery-unit-price-calculator.html and the newsletter form (action="https://2a1fb247.sibforms.com/serve/MUIFAGkJe4oLNt1pk848WoRGu5xI05BpDiWX1DPuNkVgOVvSEKxOqRgl6VtvDZyG4cIltSteYCSvxjcs6tT6RBkuI5B7G-8gzOOrbSJU6PVdqCuLlkeXzgPS1dBikYkRZj_4vCLNwLJnwCXiveTJQbg3IGGhriG54OclSktcyblQozqrkml2GYsPffFySt9tHtvFxkiAWEVEj5Mmkg==").
- Footer: Include links to /about.html, /editorial-guidelines.html, /affiliate-disclosure.html, /deals-disclaimer.html, /authors.html, /privacy.html, /terms.html, and /contact.html, plus a concise FTC disclosure. 
- Never print "(affiliate link)" or "(affiliate)" inline next to affiliate or referral links; rely on the page footer disclosure instead.

- Never print "(affiliate link)" or "(affiliate)" inline next to affiliate or referral links; rely on the page footer disclosure instead.
Do NOT print raw query-string affiliate tags (like tag=savingstactic-20) inside visible prose.
- Include <link rel="canonical" href="https://www.savingstactic.com/...">, meta description, and valid JSON-LD (@graph with Article referencing SavingsTactic Editorial Desk and BreadcrumbList).

CONTEXTUAL AFFILIATE INTEGRATION:
- Every amazon.com URL MUST contain ?tag=savingstactic-20.
- Every external affiliate/referral link MUST have target="_blank" rel="nofollow sponsored noopener".
- Weave the assigned links (maximum 2) naturally inside helpful sentences or a quiet inline note—never as a banner ad.
"""


class QuotaExceededError(Exception):
    pass


def _is_valid_http_url(url: str) -> bool:
    parsed = urlparse((url or "").strip())
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def _build_handoff_prompt(task_key: str, base_prompt: str, prior_note: str | None) -> str:
    handoff_memory = HANDOFF_STATE.get(task_key, "")
    parts = [base_prompt]
    if handoff_memory or prior_note:
        handoff_lines = [
            "CONTEXT HANDOFF (model switched mid-task; preserve all established facts, numbers, and rules):",
        ]
        if handoff_memory:
            handoff_lines.append(f"- Prior context/draft summary: {handoff_memory[:900]}")
        if prior_note:
            handoff_lines.append(f"- Switch reason / refinement note: {prior_note[:500]}")
        parts.append("\n".join(handoff_lines))
    return "\n\n".join(parts)


def _record_handoff_progress(task_key: str, summary: str) -> None:
    cleaned = " ".join((summary or "").split())
    if cleaned:
        HANDOFF_STATE[task_key] = cleaned[:900]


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
    s = f"{rel_path} {text_hint}".lower()

    if any(k in s for k in ["credit-utilization", "build-credit", "security-deposit"]):
        return []

    if any(k in s for k in ["solar", "power-outage", "emergency-food-water"]):
        return [AFFILIATE_POOL["solar_power"]]

    if any(k in s for k in ["fuel-points", "gas-cash-back", "upside"]):
        picks = []
        if any(k in s for k in ["grocery", "receipt", "kroger"]):
            picks.append(AFFILIATE_POOL["ibotta"])
        return picks[:2]

    if any(k in s for k in ["unit-price", "price-book", "shrinkflation", "grocery-rebate"]):
        return [AFFILIATE_POOL["kitchen_scale"], AFFILIATE_POOL["ibotta"]]

    if any(k in s for k in ["ibotta", "fetch", "receipt"]):
        return [AFFILIATE_POOL["ibotta"], AFFILIATE_POOL["fetch"]]

    if any(k in s for k in ["panel", "survey", "reward"]):
        return [AFFILIATE_POOL["prizerebel"], AFFILIATE_POOL["fetch"]]

    if any(k in s for k in ["cvs", "extrabucks", "rewards", "walgreens", "register-rewards", "coupon", "publix", "dollar-general", "kroger", "target", "walmart", "aldi", "sams"]):
        if "not-printing" in s or "not-working" in s or "disappeared" in s:
            return [AFFILIATE_POOL["coupon_wallet"]]
        return [AFFILIATE_POOL["coupon_wallet"], AFFILIATE_POOL["ibotta"]]

    return [AFFILIATE_POOL["rakuten"]]


def format_affiliate_brief(matches: list[dict]) -> str:
    if not matches:
        return "Do NOT include any external affiliate or referral links on this page; keep focus 100% on pure educational rules and internal SavingsTactic tools."
    lines = ["Weave ONLY these context-matched links (max 2) naturally into the prose where they genuinely help:"]
    for item in matches[:2]:
        lines.append(f"- {item['label']}: {item['url']} — How to weave: {item['note']}")
    return "\n".join(lines)


def extract_html(text: str) -> str:
    cleaned = text.strip()
    cleaned = re.sub(r"^```html\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"^```\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    start = cleaned.find("<!DOCTYPE html>")
    end = cleaned.rfind("</html>")
    if start != -1 and end != -1:
        out = cleaned[start : end + 7]
        return re.sub(r"\bWaylon\s+Aho\b", "SavingsTactic Editorial Desk", out)
    return re.sub(r"\bWaylon\s+Aho\b", "SavingsTactic Editorial Desk", cleaned)


class _HrefCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.hrefs: list[str] = []

    def _collect(self, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name.lower() == "href" and value is not None:
                self.hrefs.append(value.strip())

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._collect(attrs)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._collect(attrs)


def _amazon_hrefs(html_str: str) -> list[str]:
    parser = _HrefCollector()
    parser.feed(html_str)
    parser.close()
    amazon_hrefs = []
    for href in parser.hrefs:
        parsed = urlparse(href)
        hostname = (parsed.hostname or "").lower().rstrip(".")
        if not hostname:
            # Scheme-less hrefs such as www.amazon.com/dp/... parse as a path.
            leading = href.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0]
            hostname = leading.split(":", 1)[0].lower().rstrip(".")
        if hostname == "amazon.com" or hostname.endswith(".amazon.com") or hostname == "amzn.to":
            amazon_hrefs.append(href)
    return amazon_hrefs


def lint_html(html_str: str) -> list[str]:
    problems = []
    if "<!DOCTYPE html>" not in html_str or "</html>" not in html_str:
        problems.append("Missing DOCTYPE or closing html tag")
    if len(html_str) < 3200:
        problems.append("HTML length too short for an authoritative guide")
    if re.search(r"\b(bg-blue-600|text-blue-600|bg-gray-50|text-gray-800)\b", html_str):
        problems.append("Contains legacy blue/gray styling classes")
    if "application/ld+json" not in html_str:
        problems.append("Missing JSON-LD schema")
    if "<table" not in html_str.lower():
        problems.append("Missing HTML table")
    if "/authors.html" not in html_str or "/affiliate-disclosure.html" not in html_str:
        problems.append("Missing byline/footer links to /authors.html or /affiliate-disclosure.html")
    html_without_href_values = re.sub(
        r"(\bhref\s*=\s*)([\"']).*?\2",
        r"\1\2\2",
        html_str,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if re.search(r"tag=savingstactic-20", html_without_href_values):
        problems.append("Avoid printing raw tag=savingstactic-20 in visible text")

    bold_colon_bullets = re.findall(r"<li[^>]*>\s*<(?:strong|b)>[^<]{2,60}:</(?:strong|b)>", html_str, flags=re.IGNORECASE)
    if len(bold_colon_bullets) > 6:
        problems.append(f"Too many repetitive 'Bold Lead-In:' bullet items ({len(bold_colon_bullets)}); convert most into natural editorial prose paragraphs")

    for url in _amazon_hrefs(html_str):
        if url not in APPROVED_AMAZON_URLS:
            problems.append(f"Amazon link is not an approved exact URL: {url}")

    external_promo_links = re.findall(
        r'<a\b([^>]*)href=["\'](https?://(?:www\.)?(?:amazon\.com|ibotta\.onelink\.me|referral\.fetch\.com|rakuten\.com|upside\.app\.link|prizerebel\.com)[^"\']*)["\']([^>]*)>',
        html_str,
        flags=re.IGNORECASE,
    )
    if len(external_promo_links) > 5:
        problems.append(f"Too many affiliate/referral links ({len(external_promo_links)}); keep to at most 2")
    for before, _, after in external_promo_links:
        attrs = f"{before} {after}".lower()
        if "sponsored" not in attrs or "nofollow" not in attrs:
            problems.append("Affiliate/referral link missing nofollow sponsored attributes")

    for pat in BANNED_PHRASES:
        if re.search(pat, html_str, flags=re.IGNORECASE):
            problems.append(f"Matched banned/AI cliché pattern: {pat}")

    if re.search(r"\bWaylon\s+Aho\b", html_str):
        problems.append("Contains personal author name instead of SavingsTactic Editorial Desk")
    if re.search(r"[\(\[]\s*affiliate(?:\s+link)?\s*[\)\]]", html_str, flags=re.IGNORECASE):
        problems.append("Contains inline (affiliate link) label")
    if re.search(r"[\(\[]\s*affiliate(?:\s+link)?\s*[\)\]]", html_str, flags=re.IGNORECASE):
        problems.append("Contains inline (affiliate link) label")
    if re.search(r">\s*(?:Unit\s+Price\s+Calc(?:ulator)?|Unit\s+Calculator)\s*<", html_str, flags=re.IGNORECASE):
        problems.append("Uses robotic Unit Price Calc label instead of Deal Math Tool")
    if "<svg" not in html_str:
        problems.append("Missing custom inline SVG emblem/visual")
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
    url = f"https://www.savingstactic.com/{rel_path}"
    raw_xml = SITEMAP_FILE.read_text(encoding="utf-8")
    if url in raw_xml:
        return

    ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
    tree = ET.parse(SITEMAP_FILE)
    root = tree.getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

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
    out = resp.text or ""
    if not out.strip():
        raise RuntimeError(f"Empty response from Gemini model {model_id}")
    return out


def _call_openai_compat(
    *,
    endpoint: str,
    api_key: str,
    model: str,
    prompt: str,
    system_instruction: str | None = None,
    temperature: float = 0.5,
    sleep_after: float = 2.0,
    extra_headers: dict[str, str] | None = None,
) -> str:
    clean_key = (api_key or "").strip()
    clean_endpoint = (endpoint or "").strip()
    if not clean_key or not _is_valid_http_url(clean_endpoint):
        raise ValueError(f"Missing API key or invalid endpoint '{clean_endpoint}' for model '{model}'")

    messages = []
    if system_instruction:
        messages.append({"role": "system", "content": system_instruction})
    messages.append({"role": "user", "content": prompt})

    payload = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }).encode("utf-8")

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {clean_key}",
        "User-Agent": "SavingsTactic-EditorialEngine/2.5",
    }
    if extra_headers:
        headers.update(extra_headers)

    req = urllib.request.Request(clean_endpoint, data=payload, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    time.sleep(sleep_after)
    choices = data.get("choices") or []
    if not choices:
        raise RuntimeError(f"Empty choices returned by {model}")
    content = (choices[0].get("message") or {}).get("content") or ""
    if not content.strip():
        raise RuntimeError(f"Blank content returned by {model}")
    return content


def build_model_chain(
    client: genai.Client | None,
    main_model: str,
    lite_model: str,
    *,
    prefer_lite: bool = False,
    use_search: bool = True,
) -> list[dict]:
    chain: list[dict] = []

    gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
    groq_key = os.environ.get("GROQ_API_KEY", "").strip()
    openrouter_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    cerebras_key = os.environ.get("CEREBRAS_API_KEY", "").strip()
    mistral_key = os.environ.get("MISTRAL_API_KEY", "").strip()

    gemini_candidates = (
        [lite_model, main_model, "gemini-3.5-flash-lite", "gemini-3.6-flash"]
        if prefer_lite
        else [main_model, lite_model, "gemini-3.6-flash", "gemini-3.5-flash-lite"]
    )
    seen_gemini = set()
    if client is not None and gemini_key:
        for gm in gemini_candidates:
            gm = (gm or "").strip()
            if gm and gm not in seen_gemini:
                seen_gemini.add(gm)
                chain.append({
                    "id": f"gemini:{gm}",
                    "provider": "gemini",
                    "model": gm,
                    "use_search": use_search and not prefer_lite,
                })

    if cerebras_key:
        cm = os.environ.get("CEREBRAS_MODEL", "llama-3.3-70b").strip()
        if cm:
            chain.append({
                "id": f"cerebras:{cm}",
                "provider": "openai_compat",
                "endpoint": "https://api.cerebras.ai/v1/chat/completions",
                "api_key": cerebras_key,
                "model": cm,
                "sleep": 2.0,
            })

    if mistral_key:
        mm = os.environ.get("MISTRAL_MODEL", "mistral-small-latest").strip()
        if mm:
            chain.append({
                "id": f"mistral:{mm}",
                "provider": "openai_compat",
                "endpoint": "https://api.mistral.ai/v1/chat/completions",
                "api_key": mistral_key,
                "model": mm,
                "sleep": 2.0,
            })

    groq_primary = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b").strip()
    if groq_key:
        for qm in [groq_primary, "llama-3.3-70b-versatile", "llama-3.1-8b-instant"]:
            if qm:
                chain.append({
                    "id": f"groq:{qm}",
                    "provider": "openai_compat",
                    "endpoint": "https://api.groq.com/openai/v1/chat/completions",
                    "api_key": groq_key,
                    "model": qm,
                    "sleep": GROQ_SPACING_SECONDS,
                })

    or_primary = os.environ.get("OPENROUTER_MODEL", "openrouter/free").strip()
    if openrouter_key:
        for om in [or_primary, "openrouter/free"]:
            if om:
                chain.append({
                    "id": f"openrouter:{om}",
                    "provider": "openai_compat",
                    "endpoint": "https://openrouter.ai/api/v1/chat/completions",
                    "api_key": openrouter_key,
                    "model": om,
                    "sleep": OPENROUTER_SPACING_SECONDS,
                    "extra_headers": {
                        "HTTP-Referer": "https://www.savingstactic.com/",
                        "X-Title": "Savings Tactic Editorial Engine",
                    },
                })

    return chain


def run_with_rotation_and_handoff(
    *,
    task_key: str,
    client: genai.Client | None,
    chain: list[dict],
    prompt: str,
    system_instruction: str | None = None,
    temperature: float = 0.55,
    cooldown_ids: set[str] | None = None,
    fail_counts: dict[str, int] | None = None,
) -> tuple[str, str | None]:
    cooldown_ids = cooldown_ids if cooldown_ids is not None else set()
    fail_counts = fail_counts if fail_counts is not None else {}
    switch_note: str | None = None

    for target in chain:
        tid = target["id"]
        if tid in cooldown_ids:
            continue

        composed_prompt = _build_handoff_prompt(task_key, prompt, switch_note)
        try:
            if target["provider"] == "gemini":
                text = call_gemini(
                    client,
                    target["model"],
                    composed_prompt,
                    system_instruction=system_instruction,
                    use_search=target.get("use_search", False),
                    temperature=temperature,
                )
            else:
                text = _call_openai_compat(
                    endpoint=target["endpoint"],
                    api_key=target["api_key"],
                    model=target["model"],
                    prompt=composed_prompt,
                    system_instruction=system_instruction,
                    temperature=temperature,
                    sleep_after=target.get("sleep", 2.0),
                    extra_headers=target.get("extra_headers"),
                )

            if text and text.strip():
                _record_handoff_progress(task_key, text[:900])
                print(f"[{tid}] succeeded for {task_key}")
                return text, tid
        except Exception as exc:
            fail_counts[tid] = fail_counts.get(tid, 0) + 1
            err_str = str(exc)
            is_rate_or_server = (
                "429" in err_str
                or "RESOURCE_EXHAUSTED" in err_str
                or "500" in err_str
                or "502" in err_str
                or "503" in err_str
                or "504" in err_str
            )
            if is_rate_or_server or fail_counts[tid] >= MAX_FAILURES_PER_TARGET:
                cooldown_ids.add(tid)
                print(f"[{tid}] cooled down after error: {err_str[:180]}")
            else:
                print(f"[{tid}] transient error: {err_str[:180]}")
            switch_note = f"Previous target {tid} failed ({err_str[:140]}); continue cleanly with full context."

    return "", None


def generate_with_craft_check(
    client: genai.Client | None,
    main_model: str,
    lite_model: str,
    prompt: str,
    task_key: str,
    cooldown_ids: set[str],
    fail_counts: dict[str, int],
) -> str | None:
    chain = build_model_chain(client, main_model, lite_model, prefer_lite=False, use_search=True)
    raw_text, used_id = run_with_rotation_and_handoff(
        task_key=task_key,
        client=client,
        chain=chain,
        prompt=prompt,
        system_instruction=EDITORIAL_DESIGN_SYSTEM,
        temperature=0.55,
        cooldown_ids=cooldown_ids,
        fail_counts=fail_counts,
    )

    candidate = extract_html(raw_text) if raw_text else ""
    if not candidate:
        print(f"All models failed or returned empty output for {task_key}; skipping write so existing content stays safe.")
        return None

    issues = lint_html(candidate)
    if not issues:
        return candidate

    _record_handoff_progress(task_key, candidate[:900])
    refine_prompt = f"""
Refine the HTML below to resolve these specific editorial and design issues while preserving all factual shopper substance, worked math, and any interactive calculator scripts:
Issues to fix: {"; ".join(issues)}

HTML TO REFINE:
{candidate}
"""
    refined_text, _ = run_with_rotation_and_handoff(
        task_key=f"{task_key}:refine",
        client=client,
        chain=chain,
        prompt=refine_prompt,
        system_instruction=EDITORIAL_DESIGN_SYSTEM,
        temperature=0.4,
        cooldown_ids=cooldown_ids,
        fail_counts=fail_counts,
    )

    refined = extract_html(refined_text or "")
    refined_issues = lint_html(refined) if refined else ["Empty refinement output"]
    if not refined_issues:
        return refined

    if not lint_html(candidate):
        print(f"Refinement pass did not improve {task_key} ({'; '.join(refined_issues)}); keeping validated candidate HTML.")
        return candidate

    print(f"Refined HTML for {task_key} failed validation ({'; '.join(refined_issues)}); skipping write.")
    return None


def upgrade_article(
    client: genai.Client | None,
    main_model: str,
    lite_model: str,
    rel_path: str,
    today_str: str,
    cooldown_ids: set[str],
    fail_counts: dict[str, int],
) -> bool:
    file_path = Path(rel_path)
    original_html = file_path.read_text(encoding="utf-8", errors="ignore")
    _record_handoff_progress(rel_path, f"Upgrading existing file {rel_path}. Preserve all interactive scripts/calculators if present.")

    archetype = choose_archetype(rel_path)
    affiliate_matches = select_affiliate_matches(rel_path, original_html[:1500])
    affiliate_brief = format_affiliate_brief(affiliate_matches)

    prompt = f"""
Upgrade `{rel_path}` (canonical URL: https://www.savingstactic.com/{rel_path}) using layout archetype: `{archetype}`.
Today's date is {today_str} (label as Dec 2026).

ARCHETYPE STRUCTURE:
- `diagnostic-playbook`: Open with a direct 2-sentence answer, a compact Table of Contents, a clean HTML diagnostic table (Symptom | Likely Cause | Practical Fix), and natural narrative paragraphs explaining register/app edge cases.
- `comparative-field-guide`: Open with a direct verdict, a compact Table of Contents, a side-by-side HTML comparison table, a worked receipt-math block, and natural prose paragraphs covering trade-offs.
- `interactive-utility`: Keep every existing calculator/interactive script working cleanly, surround it with clear instructions and worked examples, and keep the tool front-and-center.
- `editorial-how-to`: Open with a direct answer, a compact Table of Contents, crisp H2 sections in natural narrative prose, a structured HTML table, a worked math breakdown block, and real checkout watch-outs.

AFFILIATE & INTERNAL LINKING PLAN:
{affiliate_brief}
- Include 2–3 natural internal links to relevant SavingsTactic pages (/tools/grocery-unit-price-calculator.html, /rewards/, /earn/, /tactics/, /credit/, /editorial-guidelines.html).
- Aim for ~900–1,200 words of authoritative, human-sounding editorial prose.

EXISTING HTML:
{original_html}
"""

    new_html = generate_with_craft_check(
        client,
        main_model,
        lite_model,
        prompt,
        task_key=rel_path,
        cooldown_ids=cooldown_ids,
        fail_counts=fail_counts,
    )
    if not new_html:
        print(f"Skipping write for {rel_path}: no valid AI output.")
        return False

    file_path.write_text(new_html, encoding="utf-8")
    print(f"Upgraded ({archetype}): {rel_path}")
    return True


def create_daily_longtail_article(
    client: genai.Client | None,
    main_model: str,
    lite_model: str,
    existing_pages: list[str],
    today_str: str,
    cooldown_ids: set[str],
    fail_counts: dict[str, int],
) -> str | None:
    existing_list = "\n".join(f"- {p}" for p in existing_pages)

    plan_prompt = f"""
We run SavingsTactic.com, an authoritative consumer savings, grocery unit-price math, coupon stacking, cashback receipt stacking, and no-deposit credit education publication.
Today's date is {today_str}. Identify one specific, high-intent long-tail search query real shoppers ask in 2026 that does NOT overlap with existing URLs below.

EXISTING URLS (DO NOT DUPLICATE):
{existing_list}

Return ONLY valid JSON:
{{
  "folder": "tactics",
  "slug": "specific-long-tail-keyword-slug.html",
  "target_keyword": "exact long-tail search phrase",
  "title": "Clear, Authoritative Shopper Title | Savings Tactic",
  "angle": "2 sentences describing the exact checkout/app/math problem solved and concrete example"
}}
Allowed values for "folder": "tactics", "rewards", "earn", or "credit".
"""

    plan_chain = build_model_chain(client, main_model, lite_model, prefer_lite=True, use_search=True)
    raw_plan, _ = run_with_rotation_and_handoff(
        task_key="longtail-plan",
        client=client,
        chain=plan_chain,
        prompt=plan_prompt,
        system_instruction=None,
        temperature=0.65,
        cooldown_ids=cooldown_ids,
        fail_counts=fail_counts,
    )

    plan = None
    if raw_plan:
        cleaned_plan = raw_plan.strip()
        cleaned_plan = re.sub(r"^```json\s*", "", cleaned_plan, flags=re.IGNORECASE)
        cleaned_plan = re.sub(r"^```\s*", "", cleaned_plan)
        cleaned_plan = re.sub(r"\s*```$", "", cleaned_plan)
        json_match = re.search(r"\{.*\}", cleaned_plan, flags=re.DOTALL)
        if json_match:
            try:
                plan = json.loads(json_match.group(0))
            except Exception:
                plan = None

    if not plan:
        print("Could not generate a valid long-tail topic plan from available models; skipping new article today.")
        return None

    folder = plan.get("folder", "tactics").strip().strip("/")
    if folder not in {"tactics", "rewards", "earn", "credit"}:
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
    matches = select_affiliate_matches(rel_path, hint)
    affiliate_brief = format_affiliate_brief(matches)

    _record_handoff_progress(rel_path, f"Keyword: {plan.get('target_keyword')} | Angle: {plan.get('angle')}")

    article_prompt = f"""
Create an authoritative, bespoke HTML guide for SavingsTactic.com using layout archetype: `{archetype}`.
- Path: `{rel_path}`
- Canonical URL: https://www.savingstactic.com/{rel_path}
- Target Long-Tail Query: `{plan.get('target_keyword')}`
- Title: `{plan.get('title')}`
- Editorial Angle: `{plan.get('angle')}`
- Date: {today_str} (label as Dec 2026)

Include ~950–1,250 words of natural narrative editorial prose, a compact Table of Contents, a structured HTML table, a worked math breakdown block, internal links to /tools/grocery-unit-price-calculator.html and relevant section pages, and follow this affiliate brief:
{affiliate_brief}
"""

    new_html = generate_with_craft_check(
        client,
        main_model,
        lite_model,
        article_prompt,
        task_key=rel_path,
        cooldown_ids=cooldown_ids,
        fail_counts=fail_counts,
    )
    if not new_html:
        print(f"Skipping new article {rel_path}: no valid AI output.")
        return None

    out_path = Path(rel_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(new_html, encoding="utf-8")
    append_to_sitemap(rel_path, today_str)
    print(f"Created new long-tail article ({archetype}): {rel_path}")
    return rel_path


def main() -> None:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    main_model = os.environ.get("GEMINI_MODEL", "gemini-3.6-flash").strip()
    lite_model = os.environ.get("GEMINI_LITE_MODEL", "gemini-3.5-flash-lite").strip()
    client = genai.Client(api_key=api_key) if api_key else None
    today_str = datetime.date.today().isoformat()

    cooldown_ids: set[str] = set()
    fail_counts: dict[str, int] = {}

    root = Path(".")
    state = load_state()
    upgraded_set = set(state["upgraded"])

    candidates = [p for p in get_ordered_candidates(root) if p not in upgraded_set]
    batch = candidates[:UPGRADE_BATCH_SIZE]

    for rel_path in batch:
        if upgrade_article(client, main_model, lite_model, rel_path, today_str, cooldown_ids, fail_counts):
            upgraded_set.add(rel_path)

    all_pages = get_all_existing_pages(root)
    new_article = create_daily_longtail_article(
        client, main_model, lite_model, all_pages, today_str, cooldown_ids, fail_counts
    )
    if new_article:
        state["created"].append(new_article)
        upgraded_set.add(new_article)

    state["upgraded"] = sorted(upgraded_set)
    save_state(state)


if __name__ == "__main__":
    main()
