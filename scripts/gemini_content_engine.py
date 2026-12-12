import datetime
import html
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
OPENROUTER_SPACING_SECONDS = 2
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
        "label": "accordion coupon and receipt organizer wallet",
        "url": "https://www.amazon.com/dp/B07K88K67M?tag=savingstactic-20",
        "note": "Weave naturally into advice about keeping paper coupons, ExtraBucks/Register Rewards slips, and itemized receipts sorted by expiration date.",
    },
    "kitchen_scale": {
        "label": "digital kitchen scale",
        "url": "https://www.amazon.com/dp/B004164SRA?tag=savingstactic-20",
        "note": "Weave naturally into advice about weighing net ounces/grams to catch shrinkflation or verify bulk unit prices.",
    },
    "storage_bins": {
        "label": "stackable clear pantry bins",
        "url": "https://www.amazon.com/dp/B08CZ82464?tag=savingstactic-20",
        "note": "Weave naturally into advice about organizing stock-up sale purchases so items get used before expiring.",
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
    "upside": {
        "label": "Upside (referral code 83P69)",
        "url": "https://upside.app.link/5oQtMmg836b",
        "note": "Mention naturally when discussing fuel cash-back stacking or gas station offers; note claiming the offer before paying and code 83P69.",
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
Your standard is an editorial publication like Wirecutter, NerdWallet, or Stripe Press: calm typography, high-signal math, zero visual bloat, and zero AI clichés.

ANTI-AI EDITORIAL CRAFT (CRITICAL):
- Write in clear, grounded prose with varied sentence rhythm. Mix short 2-sentence paragraphs with detailed 4-sentence explanations.
- NEVER wrap every section in a bordered white box. Let the main article prose sit cleanly on the page (max-w-3xl) with generous vertical spacing (space-y-6), reserving cards/borders strictly for: (1) the Quick Answer / Receipt Math summary box, (2) data tables, (3) interactive calculators, and (4) the Shopper Toolkit callout.
- NEVER write repetitive lists where every item starts with "<strong>Bold Phrase:</strong> ...". Use plain prose paragraphs first, and keep bullet/numbered lists concise and natural.
- Lead with a direct, plain-English answer in the opening 2–3 sentences.
- Show real register mechanics and worked dollar-and-cent math (e.g., Shelf Price -> Digital Coupon -> Store Reward -> Rebate = Net Out-of-Pocket), plus honest exceptions (excluded categories, spend thresholds, return clawbacks, regional POS differences).
- Banned phrases: "In today's fast-paced", "In conclusion", "Delve into", "Unlock the secrets", "Game-changer", "Look no further", "Without breaking the bank", "Take your ... to the next level", "Navigating the world of", "guaranteed", "100% free money".

BESPOKE DESIGN & PAGE ARCHITECTURE:
- Output ONLY complete, valid HTML starting with <!DOCTYPE html> and ending with </html> (no markdown fences).
- Load Google Fonts: Newsreader (serif display/H1/H2), Plus Jakarta Sans (body/UI), and JetBrains Mono (tabular prices, codes, dates), plus <script src="https://cdn.tailwindcss.com"></script> configured with fontFamily serif/sans/mono.
- Palette: bg-slate-50 text-slate-800 canvas, white header/surfaces, emerald-700 primary accents/links, emerald-950 dark Shopper Toolkit block. Never use bg-blue-600 or bg-gray-50.
- Header: Sticky top bar linking to /tools/, /tactics/, /rewards/, /earn/, /credit/, and CTA button to /tools/grocery-unit-price-calculator.html.
- Author & Verification Byline under H1: Link to /authors.html ("By Waylon Aho") and /editorial-guidelines.html ("Verified by SavingsTactic Research Desk • Updated Dec 2026").
- Include a compact "On This Page" jump-link Table of Contents (<nav aria-label="Table of Contents">) linking to the main H2 section IDs.
- Include at least one clean HTML <table> AND one custom CSS/HTML visual math breakdown (e.g., a 3- or 4-step receipt stacking or threshold waterfall bar using tabular monospace numbers).
- Include the Shopper Toolkit callout linking to /tools/grocery-unit-price-calculator.html and the newsletter form (action="https://2a1fb247.sibforms.com/serve/MUIFAGkJe4oLNt1pk848WoRGu5xI05BpDiWX1DPuNkVgOVvSEKxOqRgl6VtvDZyG4cIltSteYCSvxjcs6tT6RBkuI5B7G-8gzOOrbSJU6PVdqCuLlkeXzgPS1dBikYkRZj_4vCLNwLJnwCXiveTJQbg3IGGhriG54OclSktcyblQozqrkml2GYsPffFySt9tHtvFxkiAWEVEj5Mmkg==").
- Footer: Include links to /about.html, /editorial-guidelines.html, /affiliate-disclosure.html, /deals-disclaimer.html, /authors.html, /privacy.html, /terms.html, and /contact.html, plus a concise FTC disclosure.
- Include <link rel="canonical" href="https://www.savingstactic.com/...">, meta description, and valid JSON-LD (@graph with Article referencing Waylon Aho and BreadcrumbList).

CONTEXTUAL AFFILIATE INTEGRATION:
- Every amazon.com URL MUST contain ?tag=savingstactic-20.
- Every external affiliate/referral link MUST have target="_blank" rel="nofollow sponsored noopener".
- Weave the assigned links (maximum 2) naturally inside helpful sentences or a quiet inline "Shopper Note" (border-l-2 border-emerald-700 pl-4)—never as a loud banner ad.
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
        return cleaned[start : end + 7]
    return cleaned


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

    bold_colon_bullets = re.findall(r"<li[^>]*>\s*<(?:strong|b)>[^<]{2,60}:</(?:strong|b)>", html_str, flags=re.IGNORECASE)
    if len(bold_colon_bullets) > 6:
        problems.append(f"Too many repetitive 'Bold Lead-In:' bullet items ({len(bold_colon_bullets)}); convert most into natural editorial prose paragraphs")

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

    model = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b").strip()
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
            "User-Agent": "SavingsTactic-EditorialEngine/2.1",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            time.sleep(GROQ_SPACING_SECONDS)
            return data["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"Groq request fallback ({e}).")
        return None


def call_openrouter(prompt: str, system_instruction: str | None = None, temperature: float = 0.5) -> str | None:
    or_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not or_key:
        return None

    model = os.environ.get("OPENROUTER_MODEL", "openrouter/free").strip()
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
        "[https://openrouter.ai/api/v1/chat/completions](https://openrouter.ai/api/v1/chat/completions)",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {or_key}",
            "HTTP-Referer": "[https://www.savingstactic.com/](https://www.savingstactic.com/)",
            "X-Title": "Savings Tactic Editorial Engine",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            time.sleep(OPENROUTER_SPACING_SECONDS)
            return data["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"OpenRouter request fallback ({e}).")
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


def build_deterministic_fallback_html(
    *,
    rel_path: str,
    title: str,
    headline: str,
    summary_text: str,
    matches: list[dict],
    today_str: str,
) -> str:
    canonical = f"[https://www.savingstactic.com/](https://www.savingstactic.com/){rel_path}"
    links_html = ""
    for m in matches[:2]:
        rel_attr = ' target="_blank" rel="nofollow sponsored noopener"'
        links_html += f'<p class="text-slate-700">Practical tool reference: <a href="{html.escape(m["url"])}"{rel_attr} class="text-emerald-700 font-semibold underline">{html.escape(m["label"])}</a> — {html.escape(m["note"])}</p>'
    if not links_html:
        links_html = '<p class="text-slate-700">Use our <a href="/tools/grocery-unit-price-calculator.html" class="text-emerald-700 font-semibold underline">Grocery Unit Price Calculator</a> to compare true cost per ounce or count before stocking up.</p>'

    schema = {
        "@context": "[https://schema.org](https://schema.org)",
        "@graph": [
            {
                "@type": "Article",
                "headline": headline,
                "url": canonical,
                "datePublished": today_str,
                "dateModified": today_str,
                "author": {
                    "@type": "Person",
                    "name": "Waylon Aho",
                    "url": "[https://www.savingstactic.com/authors.html](https://www.savingstactic.com/authors.html)",
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "[https://www.savingstactic.com/](https://www.savingstactic.com/)"},
                    {"@type": "ListItem", "position": 2, "name": headline, "item": canonical},
                ],
            },
        ],
    }

    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(summary_text[:155])}" />
  <link rel="canonical" href="{canonical}" />
  <link href="[https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,700;1,6..72,500&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap](https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,700;1,6..72,500&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap)" rel="stylesheet" />
  <script src="[https://cdn.tailwindcss.com](https://cdn.tailwindcss.com)"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          fontFamily: {{
            serif: ['Newsreader', 'Georgia', 'serif'],
            sans: ['Plus Jakarta Sans', 'system-ui', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace'],
          }}
        }}
      }}
    }};
  </script>
  <script type="application/ld+json">{json.dumps(schema, separators=(",", ":"))}</script>
</head>
<body class="bg-slate-50 text-slate-800 font-sans antialiased">
  <header class="sticky top-0 z-40 bg-white/95 backdrop-blur border-b border-slate-200/80">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-4">
      <a href="/" class="flex items-center gap-2.5">
        <span class="w-8 h-8 rounded-xl bg-emerald-700 text-white font-serif font-bold text-lg flex items-center justify-center">S</span>
        <span class="font-extrabold tracking-tight text-slate-900 text-lg">Savings<span class="text-emerald-700">Tactic</span></span>
      </a>
      <nav aria-label="Primary" class="hidden md:flex items-center gap-6 text-sm font-semibold text-slate-600">
        <a href="/tools/" class="hover:text-emerald-700">Calculators</a>
        <a href="/tactics/" class="hover:text-emerald-700">Store Tactics</a>
        <a href="/rewards/" class="hover:text-emerald-700">CVS Hub</a>
        <a href="/earn/" class="hover:text-emerald-700">Cashback &amp; Apps</a>
        <a href="/credit/" class="hover:text-emerald-700">Credit Math</a>
      </nav>
      <a href="/tools/grocery-unit-price-calculator.html" class="bg-emerald-700 hover:bg-emerald-800 text-white text-xs sm:text-sm font-bold px-3.5 py-2 rounded-xl">Unit Price Tool</a>
    </div>
  </header>

  <main class="max-w-3xl mx-auto px-4 sm:px-6 py-10 sm:py-14 space-y-8">
    <div class="space-y-4">
      <h1 class="font-serif text-3xl sm:text-5xl font-bold text-slate-900 tracking-tight leading-[1.12]">{html.escape(headline)}</h1>
      <div class="text-xs text-slate-500 flex flex-wrap gap-2">
        <a href="/authors.html" class="font-semibold text-slate-700 hover:text-emerald-700">By Waylon Aho</a>
        <span>•</span>
        <a href="/editorial-guidelines.html" class="hover:text-emerald-700">Verified by SavingsTactic Research Desk</a>
        <span>•</span>
        <span class="font-mono">Updated Dec 2026</span>
      </div>
      <p class="text-base sm:text-lg text-slate-600 leading-relaxed">{html.escape(summary_text)}</p>
    </div>

    <div class="bg-white border border-slate-200 rounded-2xl p-5 space-y-2">
      <div class="font-mono text-xs font-semibold uppercase tracking-wider text-emerald-800">Worked Register &amp; Unit Math</div>
      <p class="text-sm text-slate-700 font-mono tabular-nums">$12.00 Shelf Price − $2.00 Store/Digital Promo − $1.50 Rebate = $8.50 Net Cost</p>
      <p class="text-xs text-slate-500">Always verify exact coupon attachment, minimum spend thresholds, and excluded items before paying.</p>
    </div>

    <section class="space-y-4">
      <h2 class="font-serif text-2xl font-bold text-slate-900">How to Verify the Numbers Before Checkout</h2>
      <p class="text-slate-700 leading-relaxed">Store rules, digital clip limits, and rebate terms can change between trips or vary by location. Checking the unit price and qualifying subtotal before you pay prevents surprises at the register.</p>
      <div class="overflow-x-auto bg-white border border-slate-200 rounded-xl">
        <table class="w-full text-left text-sm border-collapse">
          <thead class="bg-slate-100 text-slate-900 font-semibold border-b border-slate-200">
            <tr>
              <th class="py-3 px-4">Checkpoint</th>
              <th class="py-3 px-4">What to Confirm</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-200 text-slate-700">
            <tr>
              <td class="py-3 px-4 font-semibold">Unit Cost</td>
              <td class="py-3 px-4">Compare price per ounce, count, or load using our <a href="/tools/grocery-unit-price-calculator.html" class="text-emerald-700 underline">Unit Price Calculator</a>.</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-semibold">Offer Eligibility</td>
              <td class="py-3 px-4">Confirm exact brand size, flavor/variant, and active offer window in your app or store circular.</td>
            </tr>
          </tbody>
        </table>
      </div>
      {links_html}
    </section>
  </main>

  <footer class="bg-slate-900 text-slate-300 border-t border-slate-800 mt-12">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 py-10 text-xs space-y-3">
      <p class="text-slate-400">Disclosure: SavingsTactic.com participates in the Amazon Services LLC Associates Program (<code class="text-slate-300">tag=savingstactic-20</code>) and select referral programs at no extra cost to you.</p>
      <div class="flex flex-wrap gap-4 text-slate-400">
        <a href="/about.html" class="hover:text-white">About</a>
        <a href="/editorial-guidelines.html" class="hover:text-white">Editorial Guidelines</a>
        <a href="/affiliate-disclosure.html" class="hover:text-white">Affiliate Disclosure</a>
        <a href="/deals-disclaimer.html" class="hover:text-white">Deals Disclaimer</a>
        <a href="/authors.html" class="hover:text-white">Editorial Team</a>
        <a href="/privacy.html" class="hover:text-white">Privacy</a>
        <a href="/terms.html" class="hover:text-white">Terms</a>
        <a href="/contact.html" class="hover:text-white">Contact</a>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def generate_with_craft_check(
    client: genai.Client | None,
    main_model: str,
    lite_model: str,
    prompt: str,
    fallback_meta: dict,
) -> str | None:
    raw_text = ""
    if client is not None:
        try:
            raw_text = call_gemini(
                client,
                main_model,
                prompt,
                system_instruction=EDITORIAL_DESIGN_SYSTEM,
                use_search=True,
                temperature=0.55,
            )
        except QuotaExceededError as qe:
            print(f"Gemini quota hit ({qe}); cascading to Groq / OpenRouter...")
            raw_text = ""

    if not raw_text:
        raw_text = call_groq(prompt, system_instruction=EDITORIAL_DESIGN_SYSTEM, temperature=0.5) or ""

    if not raw_text:
        raw_text = call_openrouter(prompt, system_instruction=EDITORIAL_DESIGN_SYSTEM, temperature=0.5) or ""

    candidate = extract_html(raw_text) if raw_text else ""
    if candidate:
        issues = lint_html(candidate)
        if not issues:
            return candidate

        refine_prompt = f"""
Refine the HTML below to resolve these specific editorial and design issues while preserving all factual shopper substance, worked math, and any interactive calculator scripts:
Issues to fix: {"; ".join(issues)}

HTML TO REFINE:
{candidate}
"""
        refined_text = call_groq(refine_prompt, system_instruction=EDITORIAL_DESIGN_SYSTEM, temperature=0.4)
        if not refined_text:
            refined_text = call_openrouter(refine_prompt, system_instruction=EDITORIAL_DESIGN_SYSTEM, temperature=0.4)
        if not refined_text and client is not None:
            try:
                refined_text = call_gemini(
                    client,
                    lite_model,
                    refine_prompt,
                    system_instruction=EDITORIAL_DESIGN_SYSTEM,
                    use_search=False,
                    temperature=0.4,
                )
            except QuotaExceededError:
                refined_text = None

        refined = extract_html(refined_text or "")
        if "<!DOCTYPE html>" in refined and "</html>" in refined and len(refined) >= 2800:
            return refined

    print(f"All external model calls unavailable or rate-limited for {fallback_meta['rel_path']}; building deterministic editorial fallback.")
    return build_deterministic_fallback_html(**fallback_meta)


def upgrade_article(client: genai.Client | None, main_model: str, lite_model: str, rel_path: str, today_str: str) -> bool:
    file_path = Path(rel_path)
    original_html = file_path.read_text(encoding="utf-8", errors="ignore")
    title_match = re.search(r"<title>(.*?)</title>", original_html, flags=re.IGNORECASE | re.DOTALL)
    title_text = html.unescape(title_match.group(1).strip()) if title_match else f"Savings Tactic Guide | {rel_path}"
    h1_match = re.search(r"<h1[^>]*>(.*?)</h1>", original_html, flags=re.IGNORECASE | re.DOTALL)
    h1_text = html.unescape(re.sub(r"<[^>]+>", "", h1_match.group(1)).strip()) if h1_match else title_text.split("|")[0].strip()

    archetype = choose_archetype(rel_path)
    affiliate_matches = select_affiliate_matches(rel_path, original_html[:1500])
    affiliate_brief = format_affiliate_brief(affiliate_matches)

    prompt = f"""
Upgrade `{rel_path}` (canonical URL: [https://www.savingstactic.com/](https://www.savingstactic.com/){rel_path}) using layout archetype: `{archetype}`.
Today's date is {today_str} (label as Dec 2026).

ARCHETYPE STRUCTURE:
- `diagnostic-playbook`: Open with a direct 2-sentence answer, a compact Table of Contents, a clean HTML diagnostic table (Symptom | Likely Cause | Practical Fix), and natural narrative paragraphs explaining register/app edge cases.
- `comparative-field-guide`: Open with a direct verdict, a compact Table of Contents, a side-by-side HTML comparison table, a custom visual receipt-math waterfall card, and natural prose paragraphs covering trade-offs.
- `interactive-utility`: Keep every existing calculator/interactive script working cleanly, surround it with clear instructions and worked examples, and keep the tool front-and-center.
- `editorial-how-to`: Open with a direct answer, a compact Table of Contents, crisp H2 sections in natural narrative prose, a structured HTML table, a visual math breakdown card, and real checkout watch-outs.

AFFILIATE & INTERNAL LINKING PLAN:
{affiliate_brief}
- Include 2–3 natural internal links to relevant SavingsTactic pages (/tools/grocery-unit-price-calculator.html, /rewards/, /earn/, /tactics/, /credit/, /editorial-guidelines.html).
- Aim for ~900–1,200 words of authoritative, human-sounding editorial prose.

EXISTING HTML:
{original_html}
"""

    fallback_meta = {
        "rel_path": rel_path,
        "title": title_text,
        "headline": h1_text,
        "summary_text": f"Updated guide and register math for {h1_text} on SavingsTactic.com.",
        "matches": affiliate_matches,
        "today_str": today_str,
    }

    new_html = generate_with_craft_check(client, main_model, lite_model, prompt, fallback_meta)
    if not new_html:
        print(f"Skipping write for {rel_path}: failed craft validation.")
        return False

    file_path.write_text(new_html, encoding="utf-8")
    print(f"Upgraded ({archetype}): {rel_path}")
    return True


def create_daily_longtail_article(
    client: genai.Client | None, main_model: str, lite_model: str, existing_pages: list[str], today_str: str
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
Allowed values for "folder": "tactics", "cvs", "earn", or "credit".
"""

    raw_plan = call_groq(plan_prompt, temperature=0.65) or call_openrouter(plan_prompt, temperature=0.65)
    if not raw_plan and client is not None:
        try:
            raw_plan = call_gemini(
                client,
                lite_model,
                plan_prompt,
                system_instruction=None,
                use_search=False,
                temperature=0.65,
            )
        except QuotaExceededError:
            raw_plan = None

    plan = None
    if raw_plan:
        cleaned_plan = raw_plan.strip()
        cleaned_plan = re.sub(r"^```json\s*", "", cleaned_plan, flags=re.IGNORECASE)
        cleaned_plan = re.sub(r"^```\s*", "", cleaned_plan)
        cleaned_plan = re.sub(r"\s*```$", "", cleaned_plan)
        try:
            plan = json.loads(cleaned_plan)
        except Exception:
            plan = None

    if not plan:
        day_slug = f"grocery-unit-price-vs-sale-price-{today_str}"
        plan = {
            "folder": "tactics",
            "slug": f"{day_slug}.html",
            "target_keyword": "grocery unit price vs sale price",
            "title": "Grocery Unit Price vs. Sale Price: How to Spot Real Deals | Savings Tactic",
            "angle": "Sale tags often highlight a percentage discount while hiding a smaller package size or higher per-ounce price than a standard everyday item. This guide walks through comparing true unit cost at checkout with a clear dollar example.",
        }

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
    matches = select_affiliate_matches(rel_path, hint)
    affiliate_brief = format_affiliate_brief(matches)

    article_prompt = f"""
Create an authoritative, bespoke HTML guide for SavingsTactic.com using layout archetype: `{archetype}`.
- Path: `{rel_path}`
- Canonical URL: `https://www.savingstactic.com/{rel_path}`
- Target Long-Tail Query: `{plan.get('target_keyword')}`
- Title: `{plan.get('title')}`
- Editorial Angle: `{plan.get('angle')}`
- Date: {today_str} (label as Dec 2026)

Include ~950–1,250 words of natural narrative editorial prose, a compact Table of Contents, a structured HTML table, a visual receipt/math waterfall breakdown card, internal links to /tools/grocery-unit-price-calculator.html and relevant hub pages, and follow this affiliate brief:
{affiliate_brief}
"""

    fallback_meta = {
        "rel_path": rel_path,
        "title": plan.get("title", "Savings Tactic Guide"),
        "headline": plan.get("title", "Savings Tactic Guide").split("|")[0].strip(),
        "summary_text": plan.get("angle", "Practical shopping math and checkout rules."),
        "matches": matches,
        "today_str": today_str,
    }

    new_html = generate_with_craft_check(client, main_model, lite_model, article_prompt, fallback_meta)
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
    main_model = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash").strip()
    lite_model = os.environ.get("GEMINI_LITE_MODEL", "gemini-3.5-flash-lite").strip()
    client = genai.Client(api_key=api_key) if api_key else None
    today_str = datetime.date.today().isoformat()

    root = Path(".")
    state = load_state()
    upgraded_set = set(state["upgraded"])

    candidates = [p for p in get_ordered_candidates(root) if p not in upgraded_set]
    batch = candidates[:UPGRADE_BATCH_SIZE]

    for rel_path in batch:
        if upgrade_article(client, main_model, lite_model, rel_path, today_str):
            upgraded_set.add(rel_path)

    all_pages = get_all_existing_pages(root)
    new_article = create_daily_longtail_article(client, main_model, lite_model, all_pages, today_str)
    if new_article:
        state["created"].append(new_article)
        upgraded_set.add(new_article)

    state["upgraded"] = sorted(upgraded_set)
    save_state(state)


if __name__ == "__main__":
    main()
