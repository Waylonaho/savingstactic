cat << 'EOF' > scripts/sync_rewards_hub.py
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent

# 1. Update sitemap.xml: replace /cvs/ with /rewards/ and add /rewards/*.html pages
sitemap_path = ROOT / "sitemap.xml"
if sitemap_path.exists():
    ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
    tree = ET.parse(sitemap_path)
    root_el = tree.getroot()
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}

    existing_locs = set()
    for url_el in list(root_el.findall("sm:url", ns)):
        loc_el = url_el.find("sm:loc", ns)
        if loc_el is not None and loc_el.text:
            updated_loc = loc_el.text.replace("/cvs/", "/rewards/")
            loc_el.text = updated_loc
            existing_locs.add(updated_loc)
        lastmod_el = url_el.find("sm:lastmod", ns)
        if lastmod_el is not None:
            lastmod_el.text = "2026-12-12"

    rewards_dir = ROOT / "rewards"
    if rewards_dir.exists():
        for html_file in sorted(rewards_dir.glob("*.html")):
            if html_file.name == "index.html":
                continue
            target_url = f"https://www.savingstactic.com/rewards/{html_file.name}"
            if target_url not in existing_locs:
                url_el = ET.SubElement(root_el, "{http://www.sitemaps.org/schemas/sitemap/0.9}url")
                ET.SubElement(url_el, "{http://www.sitemaps.org/schemas/sitemap/0.9}loc").text = target_url
                ET.SubElement(url_el, "{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod").text = "2026-12-12"
                ET.SubElement(url_el, "{http://www.sitemaps.org/schemas/sitemap/0.9}changefreq").text = "monthly"
                ET.SubElement(url_el, "{http://www.sitemaps.org/schemas/sitemap/0.9}priority").text = "0.80"

    tree.write(sitemap_path, encoding="utf-8", xml_declaration=True)
    print("Updated sitemap.xml")

# 2. Update root index.html labels from "CVS Hub" to "Store Rewards"
root_index = ROOT / "index.html"
if root_index.exists():
    raw = root_index.read_text(encoding="utf-8")
    updated = raw.replace('href="/rewards/" class="hover:text-emerald-700 transition">CVS Hub</a>',
                          'href="/rewards/" class="hover:text-emerald-700 transition">Store Rewards</a>')
    updated = updated.replace('href="/rewards/" class="block py-1.5 hover:text-emerald-700">CVS Hub</a>',
                          'href="/rewards/" class="block py-1.5 hover:text-emerald-700">Store Rewards</a>')
    updated = updated.replace('href="/rewards/" class="hover:text-emerald-700 flex justify-between py-0.5"><span>CVS ExtraBucks &amp; 98% Rule Guide Hub</span>',
                          'href="/rewards/" class="hover:text-emerald-700 flex justify-between py-0.5"><span>Store Rewards &amp; CVS ExtraBucks Hub</span>')
    updated = updated.replace('href="/rewards/" class="hover:text-emerald-700">CVS Hub</a>',
                          'href="/rewards/" class="hover:text-emerald-700">Store Rewards</a>')
    if updated != raw:
        root_index.write_text(updated, encoding="utf-8")
        print("Updated root index.html")

# 3. Broaden rewards/index.html badge/lead to cover store rewards generally
rewards_index = ROOT / "rewards" / "index.html"
if rewards_index.exists():
    r_raw = rewards_index.read_text(encoding="utf-8")
    r_updated = r_raw.replace("<span>CVS ExtraCare Hub</span>", "<span>Store Rewards Hub</span>")
    r_updated = r_updated.replace(
        "CVS spend deals, store coupons, and ExtraBucks rewards trip people up",
        "Store rewards, CVS spend deals, ExtraBucks thresholds, and cashback rules trip people up"
    )
    if r_updated != r_raw:
        rewards_index.write_text(r_updated, encoding="utf-8")
        print("Updated rewards/index.html")
EOF
python3 scripts/sync_rewards_hub.py
