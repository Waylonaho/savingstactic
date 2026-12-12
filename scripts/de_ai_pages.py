from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent

HUB_PAGES = [
    ROOT / "blog" / "index.html",
    ROOT / "tactics" / "index.html",
    ROOT / "earn" / "index.html",
    ROOT / "credit" / "index.html",
    ROOT / "tools" / "index.html",
]

FONT_TAG = '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,700;1,6..72,500&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
TAILWIND_FONT_CFG = """<script>
tailwind.config = {
  theme: {
    extend: {
      fontFamily: {
        serif: ['Newsreader', 'Georgia', 'serif'],
        sans: ['Plus Jakarta Sans', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      }
    }
  }
};
</script>"""

for p in HUB_PAGES:
    if not p.exists():
        continue
    raw = p.read_text(encoding="utf-8", errors="ignore")
    txt = re.sub(r"/cvs(?=[/'\"<\s?#])", "/rewards", raw)
    txt = txt.replace('href="/rewards/" class="hover:text-emerald-700 transition">CVS Hub</a>',
                      'href="/rewards/" class="hover:text-emerald-800 transition">Store Rewards</a>')
    txt = txt.replace(">CVS Hub<", ">Store Rewards<")
    txt = txt.replace(">CVS ExtraBucks Hub<", ">Store Rewards Hub<")
    txt = txt.replace('bg-slate-50 text-slate-800 font-sans', 'bg-[#FAF9F6] text-stone-800 font-sans')
    txt = txt.replace('bg-white/95 backdrop-blur border-b border-slate-200/90', 'bg-[#FAF9F6]/95 backdrop-blur border-b border-stone-200')
    txt = txt.replace('text-emerald-700', 'text-emerald-800')
    txt = txt.replace('bg-emerald-700', 'bg-emerald-800')
    txt = txt.replace('hover:bg-emerald-800', 'hover:bg-emerald-900')
    txt = txt.replace('rounded-full px-2.5 py-0.5', 'rounded-md px-2 py-0.5 font-mono')

    if "fonts.googleapis.com/css2?family=Newsreader" not in txt and "</head>" in txt:
        txt = txt.replace("</head>", f"{FONT_TAG}\n{TAILWIND_FONT_CFG}\n</head>", 1)

    if txt != raw:
        p.write_text(txt, encoding="utf-8")
        print(f"Updated {p.relative_to(ROOT)}")

trust_script = ROOT / "scripts" / "build_trust_pages_and_cleanup.py"
if trust_script.exists():
    t_raw = trust_script.read_text(encoding="utf-8", errors="ignore")
    t_txt = re.sub(r"/cvs(?=[/'\"<\s?#])", "/rewards", t_raw)
    t_txt = t_txt.replace(">CVS Hub<", ">Store Rewards<").replace(">CVS ExtraBucks Hub<", ">Store Rewards Hub<")
    if t_txt != t_raw:
        trust_script.write_text(t_txt, encoding="utf-8")
        print("Updated scripts/build_trust_pages_and_cleanup.py")
