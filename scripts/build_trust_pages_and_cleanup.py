import datetime
import html
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

TODAY = "2026-12-11"
SITEMAP_FILE = Path("sitemap.xml")

ONE_TIME_FILES_TO_REMOVE = [
    "audit_amazon_links.py",
    "amazon_link_audit.md",
    "audit_content_priority.py",
    "content_priority_audit.md",
]


def remove_obsolete_root_files() -> list[str]:
    removed = []
    for rel in ONE_TIME_FILES_TO_REMOVE:
        p = Path(rel)
        if p.exists():
            res = subprocess.run(["git", "rm", "-f", rel], capture_output=True, text=True)
            if res.returncode != 0 and p.exists():
                p.unlink()
            removed.append(rel)
    return removed


def render_shell(
    *,
    slug: str,
    title: str,
    meta_desc: str,
    eyebrow: str,
    headline: str,
    deck: str,
    schema_type: str,
    body_html: str,
) -> str:
    canonical = f"https://www.savingstactic.com/{slug}"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": schema_type,
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": title,
                "description": meta_desc,
                "datePublished": TODAY,
                "dateModified": TODAY,
                "inLanguage": "en-US",
                "isPartOf": {
                    "@type": "WebSite",
                    "name": "Savings Tactic",
                    "url": "https://www.savingstactic.com/",
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Home",
                        "item": "https://www.savingstactic.com/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": headline,
                        "item": canonical,
                    },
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
  <meta name="description" content="{html.escape(meta_desc)}" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(meta_desc)}" />
  <meta property="og:url" content="{canonical}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,700;1,6..72,500&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com"></script>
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
<body class="bg-slate-50 text-slate-800 font-sans antialiased selection:bg-emerald-100 selection:text-emerald-900">
  <header class="sticky top-0 z-40 bg-white/95 backdrop-blur border-b border-slate-200/80">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-4">
      <a href="/" class="flex items-center gap-2.5 group">
        <span class="w-8 h-8 rounded-xl bg-emerald-700 text-white font-serif font-bold text-lg flex items-center justify-center shadow-sm group-hover:bg-emerald-800 transition">S</span>
        <span class="font-extrabold tracking-tight text-slate-900 text-base sm:text-lg">Savings<span class="text-emerald-700">Tactic</span></span>
      </a>
      <nav aria-label="Primary" class="hidden md:flex items-center gap-6 text-sm font-semibold text-slate-600">
        <a href="/tools/" class="hover:text-emerald-700 transition">Calculators</a>
        <a href="/tactics/" class="hover:text-emerald-700 transition">Store Tactics</a>
        <a href="/rewards/" class="hover:text-emerald-700 transition">Store Rewards</a>
        <a href="/earn/" class="hover:text-emerald-700 transition">Cashback &amp; Apps</a>
        <a href="/credit/" class="hover:text-emerald-700 transition">Credit Math</a>
      </nav>
      <a href="/tools/grocery-unit-price-calculator.html" class="bg-emerald-700 hover:bg-emerald-800 text-white text-xs sm:text-sm font-bold px-3.5 py-2 rounded-xl transition shadow-sm">Unit Price Tool</a>
    </div>
  </header>

  <main>
    <section class="bg-white border-b border-slate-200/80">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 py-12 sm:py-16">
        <nav aria-label="Breadcrumb" class="flex items-center gap-2 text-xs font-medium text-slate-500 mb-5">
          <a href="/" class="hover:text-emerald-700 transition">Home</a>
          <span>/</span>
          <span class="text-slate-700">{html.escape(headline)}</span>
        </nav>
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 border border-emerald-200/80 text-emerald-800 font-mono text-xs font-semibold mb-4">
          <span>{html.escape(eyebrow)}</span>
          <span class="text-emerald-400">•</span>
          <span>Updated Dec 2026</span>
        </div>
        <h1 class="font-serif text-3xl sm:text-5xl font-bold text-slate-900 tracking-tight leading-[1.12] mb-5">{html.escape(headline)}</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed max-w-3xl">{html.escape(deck)}</p>
      </div>
    </section>

    <div class="max-w-4xl mx-auto px-4 sm:px-6 py-10 sm:py-14 space-y-10">
      {body_html}

      <section aria-label="Governance & Trust Pages" class="bg-white border border-slate-200 rounded-2xl p-6 sm:p-8 shadow-sm">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 pb-4 mb-5 border-b border-slate-100">
          <h2 class="font-serif text-xl font-bold text-slate-900">Publication Standards &amp; Policies</h2>
          <span class="font-mono text-xs text-slate-500">SavingsTactic.com Documentation</span>
        </div>
        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-3 text-sm">
          <a href="/editorial-guidelines.html" class="p-3.5 rounded-xl border border-slate-200 hover:border-emerald-300 hover:bg-emerald-50/40 transition">
            <div class="font-bold text-slate-900">Editorial Guidelines</div>
            <div class="text-xs text-slate-500 mt-1">How we verify math &amp; rules</div>
          </a>
          <a href="/affiliate-disclosure.html" class="p-3.5 rounded-xl border border-slate-200 hover:border-emerald-300 hover:bg-emerald-50/40 transition">
            <div class="font-bold text-slate-900">Affiliate Disclosure</div>
            <div class="text-xs text-slate-500 mt-1">How links &amp; referrals work</div>
          </a>
          <a href="/deals-disclaimer.html" class="p-3.5 rounded-xl border border-slate-200 hover:border-emerald-300 hover:bg-emerald-50/40 transition">
            <div class="font-bold text-slate-900">Deals &amp; Policy Disclaimer</div>
            <div class="text-xs text-slate-500 mt-1">POS variations &amp; expirations</div>
          </a>
          <a href="/authors.html" class="p-3.5 rounded-xl border border-slate-200 hover:border-emerald-300 hover:bg-emerald-50/40 transition">
            <div class="font-bold text-slate-900">Editorial Team</div>
            <div class="text-xs text-slate-500 mt-1">Contributors &amp; review process</div>
          </a>
        </div>
      </section>
    </div>
  </main>

  <footer class="bg-slate-900 text-slate-300 border-t border-slate-800 mt-12">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 py-12 grid md:grid-cols-4 gap-8 text-sm">
      <div class="md:col-span-2 space-y-3">
        <div class="font-extrabold text-white text-lg">Savings<span class="text-emerald-400">Tactic</span></div>
        <p class="text-slate-400 text-xs leading-relaxed max-w-md">
          Practical grocery unit-price math, retail reward mechanics, receipt stacking workflows, and no-deposit credit tools built for everyday household budgets.
        </p>
        <p class="text-slate-500 text-xs leading-relaxed max-w-md">
          <strong>Disclosure:</strong> SavingsTactic.com participates in the Amazon Services LLC Associates Program (<code class="text-slate-400">tag=savingstactic-20</code>) and select consumer referral programs. Qualifying purchases or sign-ups may earn a commission or bonus at no extra cost to you.
        </p>
      </div>
      <div class="space-y-2">
        <div class="text-xs font-mono uppercase tracking-wider text-slate-400">Guides &amp; Tools</div>
        <ul class="space-y-1.5 text-xs">
          <li><a href="/tools/" class="hover:text-white transition">Interactive Calculators</a></li>
          <li><a href="/tactics/" class="hover:text-white transition">Store &amp; Coupon Tactics</a></li>
          <li><a href="/rewards/" class="hover:text-white transition">Store Rewards Hub</a></li>
          <li><a href="/earn/" class="hover:text-white transition">Cashback &amp; Receipt Apps</a></li>
          <li><a href="/credit/" class="hover:text-white transition">Credit &amp; Utilization Math</a></li>
        </ul>
      </div>
      <div class="space-y-2">
        <div class="text-xs font-mono uppercase tracking-wider text-slate-400">Trust &amp; Legal</div>
        <ul class="space-y-1.5 text-xs">
          <li><a href="/about.html" class="hover:text-white transition">About Us</a></li>
          <li><a href="/editorial-guidelines.html" class="hover:text-white transition">Editorial Guidelines</a></li>
          <li><a href="/affiliate-disclosure.html" class="hover:text-white transition">Affiliate Disclosure</a></li>
          <li><a href="/deals-disclaimer.html" class="hover:text-white transition">Deals Disclaimer</a></li>
          <li><a href="/authors.html" class="hover:text-white transition">Editorial Team</a></li>
          <li><a href="/privacy.html" class="hover:text-white transition">Privacy Policy</a></li>
          <li><a href="/terms.html" class="hover:text-white transition">Terms of Use</a></li>
          <li><a href="/contact.html" class="hover:text-white transition">Contact</a></li>
        </ul>
      </div>
    </div>
  </footer>
</body>
</html>
"""


PAGES = [
    {
        "slug": "editorial-guidelines.html",
        "title": "Editorial Guidelines & Fact-Checking Process | Savings Tactic",
        "meta_desc": "How SavingsTactic.com researches, verifies, and updates store coupon policies, unit-price calculators, receipt stacking rules, and credit guides.",
        "eyebrow": "EDITORIAL GOVERNANCE",
        "headline": "Editorial Guidelines & Verification Standards",
        "deck": "Every calculator, store policy guide, and rebate walkthrough on SavingsTactic.com follows a documented verification workflow designed to prioritize real register math over marketing hype.",
        "schema_type": "WebPage",
        "body_html": """
      <article class="bg-white border border-slate-200 rounded-2xl p-6 sm:p-10 shadow-sm space-y-8 leading-relaxed">
        <div class="p-4 sm:p-5 rounded-xl bg-emerald-50/70 border-l-4 border-emerald-700 text-sm text-slate-800">
          <strong>Core Standard:</strong> We test the math before publishing. If a coupon stack, spend threshold, or cashback offer only works under specific item limits or excluded categories, we state those conditions upfront rather than burying them.
        </div>

        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">1. Four-Step Verification Workflow</h2>
          <p class="text-slate-700">Retail loyalty terms, digital coupon attachment rules, and rebate app windows change frequently. Before a guide or interactive calculator is published or refreshed, it passes through four checks:</p>
          <div class="overflow-x-auto border border-slate-200 rounded-xl">
            <table class="w-full text-left text-sm border-collapse">
              <thead class="bg-slate-100 text-slate-900 font-semibold border-b border-slate-200">
                <tr>
                  <th class="py-3 px-4">Stage</th>
                  <th class="py-3 px-4">What We Check</th>
                  <th class="py-3 px-4">Acceptance Standard</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-200 text-slate-700">
                <tr>
                  <td class="py-3 px-4 font-mono text-xs font-semibold text-emerald-800">01. Primary Terms</td>
                  <td class="py-3 px-4">Official retailer coupon policies, app FAQs, and loyalty program fine print.</td>
                  <td class="py-3 px-4">Rules reflect published terms rather than rumor or expired loopholes.</td>
                </tr>
                <tr>
                  <td class="py-3 px-4 font-mono text-xs font-semibold text-emerald-800">02. Net-Cost Math</td>
                  <td class="py-3 px-4">Threshold calculations, percentage-off order of operations, and per-ounce/per-count unit cost.</td>
                  <td class="py-3 px-4">Worked dollar examples reconcile cleanly with our <a href="/tools/grocery-unit-price-calculator.html" class="text-emerald-700 font-semibold underline">Unit Price Calculator</a>.</td>
                </tr>
                <tr>
                  <td class="py-3 px-4 font-mono text-xs font-semibold text-emerald-800">03. Friction &amp; Edge Cases</td>
                  <td class="py-3 px-4">Excluded items (gift cards, dairy, prescriptions, tax), return clawbacks, and pickup vs. in-store differences.</td>
                  <td class="py-3 px-4">Every guide includes realistic checkout watch-outs.</td>
                </tr>
                <tr>
                  <td class="py-3 px-4 font-mono text-xs font-semibold text-emerald-800">04. Editorial Separation</td>
                  <td class="py-3 px-4">Affiliate and referral links reviewed for relevance and disclosure compliance.</td>
                  <td class="py-3 px-4">Partner compensation never alters our math or verdict.</td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">2. How We Use Automation &amp; Human Review</h2>
          <p class="text-slate-700">We use structured software workflows and AI research tools to audit outdated HTML, check public policy updates, and draft initial topic outlines. Every published template, calculator formula, disclosure, and editorial standard is governed by human-defined rules and reviewed for clarity, accuracy, and usefulness.</p>
        </section>

        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">3. Corrections &amp; Policy Updates</h2>
          <p class="text-slate-700">Store point-of-sale behavior can vary by region, franchise, or recent app release. If you spot a rule change, broken calculator edge case, or outdated threshold, send the page URL and details through our <a href="/contact.html" class="text-emerald-700 font-semibold underline">Contact page</a> so our team can verify and update it.</p>
        </section>
      </article>
""",
    },
    {
        "slug": "affiliate-disclosure.html",
        "title": "Affiliate & Referral Disclosure | Savings Tactic",
        "meta_desc": "Full transparency on how SavingsTactic.com funds its free calculators and shopping guides through Amazon Associates and consumer referral programs.",
        "eyebrow": "MONETIZATION TRANSPARENCY",
        "headline": "Affiliate & Referral Disclosure",
        "deck": "SavingsTactic.com keeps all calculators, checklists, and guides free to use without paywalls. Here is exactly how affiliate links and referral codes support our work.",
        "schema_type": "WebPage",
        "body_html": """
      <article class="bg-white border border-slate-200 rounded-2xl p-6 sm:p-10 shadow-sm space-y-8 leading-relaxed">
        <div class="p-4 sm:p-5 rounded-xl bg-slate-900 text-slate-100 text-sm space-y-1.5">
          <div class="font-mono text-xs uppercase tracking-wider text-emerald-400">FTC Compliance Notice</div>
          <p>Some outbound links on SavingsTactic.com are affiliate links or personal referral links. If you click one and make an eligible purchase or sign up for a qualifying account, we may receive a commission or referral reward at <strong>zero additional cost to you</strong>.</p>
        </div>

        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">1. Amazon Associates Disclosure</h2>
          <p class="text-slate-700">SavingsTactic.com is a participant in the <strong>Amazon Services LLC Associates Program</strong>, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com. Our Amazon Associates tracking identifier is <code class="px-1.5 py-0.5 rounded bg-slate-100 font-mono text-xs text-slate-900">savingstactic-20</code>.</p>
          <p class="text-slate-700">When we link to household organization tools, kitchen scales, coupon wallets, or emergency prep gear on Amazon, prices remain identical to visiting Amazon directly.</p>
        </section>

        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">2. Cashback, Receipt &amp; Reward App Referrals</h2>
          <p class="text-slate-700">In guides comparing receipt-scanning apps, fuel cash-back programs, or online shopping portals, we may share referral links or invite codes—such as Ibotta, Fetch, Rakuten, Upside, or PrizeRebel—when they match the workflow explained in the article. In many cases, referral codes provide a welcome bonus to new users who meet the app's qualifying receipt or purchase requirement, while also crediting our account.</p>
        </section>

        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">3. How We Protect Editorial Independence</h2>
          <ul class="list-disc pl-5 space-y-2 text-slate-700">
            <li><strong>No paid rankings:</strong> Brands cannot pay to alter the output of our calculators or suppress drawbacks in a comparison table.</li>
            <li><strong>Rel attributes:</strong> Sponsored, affiliate, and referral links are marked with <code class="px-1.5 py-0.5 rounded bg-slate-100 font-mono text-xs">rel="nofollow sponsored noopener"</code> in accordance with search engine guidelines.</li>
            <li><strong>Practical fit first:</strong> If an article covers a pure policy question or credit-utilization rule where a product link adds no value, we omit affiliate links altogether.</li>
          </ul>
        </section>
      </article>
""",
    },
    {
        "slug": "deals-disclaimer.html",
        "title": "Store Policies, Coupons & Offers Disclaimer | Savings Tactic",
        "meta_desc": "Important consumer notice regarding retail coupon policies, dynamic pricing, cashback offer expirations, and educational credit tools on SavingsTactic.com.",
        "eyebrow": "CONSUMER NOTICE",
        "headline": "Store Policies, Deals & Educational Disclaimer",
        "deck": "Retail pricing, digital coupon terms, and reward programs move fast. Please review these practical limitations before relying on any deal breakdown or calculator estimate.",
        "schema_type": "WebPage",
        "body_html": """
      <article class="bg-white border border-slate-200 rounded-2xl p-6 sm:p-10 shadow-sm space-y-8 leading-relaxed">
        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">1. Store POS &amp; Regional Policy Variations</h2>
          <p class="text-slate-700">National chains—including CVS, Walgreens, Kroger, Publix, Target, Walmart, Aldi, and Dollar General—frequently update digital coupon terms, minimum spend thresholds, and clearance markdown schedules. Point-of-sale (POS) behavior can also differ across states, franchise operators, and in-store versus curbside pickup orders. Always confirm the final register or cart total before completing payment.</p>
        </section>

        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">2. Rebate App &amp; Gift Card Offer Availability</h2>
          <p class="text-slate-700">Cashback offers on platforms like Ibotta, Fetch, Rakuten, and Upside are personalized, capacity-limited, and subject to expiration without notice. An offer active when an article was updated may reach its redemption cap or carry brand/size exclusions on your account. Check the live offer details inside your app prior to purchasing.</p>
        </section>

        <section class="space-y-3">
          <h2 class="font-serif text-2xl font-bold text-slate-900">3. Not Financial, Legal, or Tax Advice</h2>
          <p class="text-slate-700">Articles and calculators in our <a href="/credit/" class="text-emerald-700 font-semibold underline">Credit Math</a> and <a href="/tools/" class="text-emerald-700 font-semibold underline">Calculators</a> sections are provided strictly for general educational and budgeting purposes. They do not constitute personalized financial, legal, or credit-repair advice. Consult a qualified professional regarding your individual credit profile or financial decisions.</p>
        </section>
      </article>
""",
    },
    {
        "slug": "authors.html",
        "title": "Editorial Team & Contributors | Savings Tactic",
        "meta_desc": "Meet the editorial desk behind SavingsTactic.com's grocery unit-price calculators, store reward breakdowns, and consumer budgeting guides.",
        "eyebrow": "EDITORIAL DESK",
        "headline": "Editorial Team & Review Standards",
        "deck": "SavingsTactic.com is built by practical budgeters, spreadsheet builders, and retail policy researchers focused on stripping the guesswork out of everyday household spending.",
        "schema_type": "AboutPage",
        "body_html": """
      <article class="bg-white border border-slate-200 rounded-2xl p-6 sm:p-10 shadow-sm space-y-8 leading-relaxed">
        <div class="grid md:grid-cols-2 gap-6">
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="inline-flex items-center px-2.5 py-0.5 rounded-full bg-emerald-100 text-emerald-800 font-mono text-xs font-semibold">Managing Editor &amp; Tool Architect</div>
            <h2 class="font-serif text-2xl font-bold text-slate-900">Waylon Aho</h2>
            <p class="text-sm text-slate-700 leading-relaxed">
              Founder of SavingsTactic.com. Focused on unit-price comparison math, shrinkflation tracking, store reward mechanics, and building fast, zero-bloat browser calculators that help households stretch every grocery and utility dollar.
            </p>
          </div>

          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="inline-flex items-center px-2.5 py-0.5 rounded-full bg-slate-200 text-slate-800 font-mono text-xs font-semibold">Research &amp; Verification</div>
            <h2 class="font-serif text-2xl font-bold text-slate-900">SavingsTactic Research Desk</h2>
            <p class="text-sm text-slate-700 leading-relaxed">
              Monitors retail coupon policy updates, digital clip troubleshooting, receipt-app stacking rules, and credit-utilization timelines across major U.S. grocery, pharmacy, and warehouse retailers.
            </p>
          </div>
        </div>

        <section class="space-y-3 pt-2">
          <h2 class="font-serif text-2xl font-bold text-slate-900">What We Cover</h2>
          <div class="grid sm:grid-cols-3 gap-4 text-sm">
            <div class="p-4 rounded-xl border border-slate-200">
              <div class="font-bold text-slate-900 mb-1">Unit-Price &amp; Pantry Math</div>
              <p class="text-xs text-slate-600">Comparing bulk vs. standard package sizes, spotting shrinkflation, and building household price books.</p>
            </div>
            <div class="p-4 rounded-xl border border-slate-200">
              <div class="font-bold text-slate-900 mb-1">Store Rewards &amp; Stacking</div>
              <p class="text-xs text-slate-600">Breaking down CVS ExtraBucks, Walgreens Cash, Target Circle, Kroger Fuel Points, and Publix BOGO rules.</p>
            </div>
            <div class="p-4 rounded-xl border border-slate-200">
              <div class="font-bold text-slate-900 mb-1">Receipt Apps &amp; Credit Basics</div>
              <p class="text-xs text-slate-600">Evaluating Ibotta, Fetch, Upside, and statement-date credit utilization without gimmicks.</p>
            </div>
          </div>
        </section>

        <div class="pt-2 text-sm text-slate-600">
          Have a question about a guide or want to suggest a calculator? Reach out anytime via our <a href="/contact.html" class="text-emerald-700 font-semibold underline">Contact page</a> or review our <a href="/editorial-guidelines.html" class="text-emerald-700 font-semibold underline">Editorial Guidelines</a>.
        </div>
      </article>
""",
    },
]


def update_sitemap(new_slugs: list[str]) -> list[str]:
    if not SITEMAP_FILE.exists():
        return []
    raw_xml = SITEMAP_FILE.read_text(encoding="utf-8")
    ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
    tree = ET.parse(SITEMAP_FILE)
    root = tree.getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

    added = []
    for slug in new_slugs:
        url = f"https://www.savingstactic.com/{slug}"
        if url in raw_xml:
            continue
        url_el = ET.SubElement(root, f"{ns}url")
        loc_el = ET.SubElement(url_el, f"{ns}loc")
        loc_el.text = url
        mod_el = ET.SubElement(url_el, f"{ns}lastmod")
        mod_el.text = TODAY
        freq_el = ET.SubElement(url_el, f"{ns}changefreq")
        freq_el.text = "monthly"
        prio_el = ET.SubElement(url_el, f"{ns}priority")
        prio_el.text = "0.65"
        added.append(url)

    if added:
        ET.indent(tree, space="  ")
        tree.write(SITEMAP_FILE, encoding="utf-8", xml_declaration=True)
    return added


def main() -> None:
    removed = remove_obsolete_root_files()
    print(f"Removed obsolete root files: {removed}")

    created_slugs = []
    for page in PAGES:
        out = Path(page["slug"])
        html_doc = render_shell(
            slug=page["slug"],
            title=page["title"],
            meta_desc=page["meta_desc"],
            eyebrow=page["eyebrow"],
            headline=page["headline"],
            deck=page["deck"],
            schema_type=page["schema_type"],
            body_html=page["body_html"],
        )
        out.write_text(html_doc, encoding="utf-8")
        created_slugs.append(page["slug"])
        print(f"Generated trust page: {page['slug']}")

    added_urls = update_sitemap(created_slugs)
    print(f"Added to sitemap.xml: {added_urls}")


if __name__ == "__main__":
    main()
