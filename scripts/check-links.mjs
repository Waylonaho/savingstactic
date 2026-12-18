import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';

const root = process.cwd();
const contentRoot = path.join(root, 'content');
const errors = [];
const sections = new Set(['tactics', 'rewards', 'earn', 'credit', 'tools', 'downloads']);
const routeSet = new Set(['/', '/blog', '/index.html', '/robots.txt', '/sitemap.xml', '/manifest.webmanifest', '/opengraph-image']);
const redirectMap = new Map([
  ['/tactics/walgreens-cash-spend-deals-rules.html', '/tactics/how-to-use-walgreens-cash-on-spend-deals.html'],
  ['/earn/walmart-cash-vs-ibotta-stacking-rules.html', '/earn/walmart-cash-and-ibotta-together.html']
]);
function walk(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const file = path.join(dir, entry.name);
    return entry.isDirectory() ? walk(file) : entry.name.endsWith('.mdx') ? [file] : [];
  });
}
function normalize(raw) {
  try { return decodeURIComponent(raw).replace(/\/{2,}/g, '/').replace(/\/$/, '') || '/'; }
  catch { return raw; }
}
const files = walk(contentRoot);
for (const file of files) {
  const parsed = matter(fs.readFileSync(file, 'utf8'));
  const { section, slug, canonicalUrl, hasAffiliateLinks } = parsed.data;
  if (section === 'legal') routeSet.add(`/${slug}`);
  else routeSet.add(`/${section}/${slug}`);
  if (typeof canonicalUrl === 'string') {
    try {
      const canonicalPath = normalize(new URL(canonicalUrl).pathname);
      const expected = normalize(section === 'legal' ? `/${slug}` : `/${section}/${slug}`);
      if (canonicalPath !== expected) errors.push(`${path.relative(root, file)} canonical ${canonicalPath} does not match route ${expected}`);
    } catch { errors.push(`${path.relative(root, file)} has an invalid canonical URL`); }
  }
  if (typeof hasAffiliateLinks !== 'boolean') errors.push(`${path.relative(root, file)} has non-boolean hasAffiliateLinks frontmatter`);
}
for (const section of sections) {
  routeSet.add(`/${section}`);
  routeSet.add(`/${section}/index.html`);
}
routeSet.add('/blog/index.html');
function addPublicAssets(dir, prefix = '') {
  if (!fs.existsSync(dir)) return;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const relative = path.posix.join(prefix, entry.name);
    if (entry.isDirectory()) addPublicAssets(path.join(dir, entry.name), relative);
    else routeSet.add(`/${relative}`);
  }
}
addPublicAssets(path.join(root, 'public'));

const registry = fs.readFileSync(path.join(root, 'src/data/affiliates.ts'), 'utf8');
const registryIds = new Set([...registry.matchAll(/^\s*(?:'([^']+)'|([a-z][\w-]*)):\s*\{/gm)].map((m) => m[1] ?? m[2]));
const affiliateComponent = fs.readFileSync(path.join(root, 'src/components/AffiliateLink.tsx'), 'utf8');
if (!affiliateComponent.includes('rel="nofollow sponsored noopener"') || !affiliateComponent.includes('target="_blank"')) {
  errors.push('AffiliateLink component must set rel="nofollow sponsored noopener" and target="_blank"');
}
const knownAffiliateHosts = /https?:\/\/(?:www\.)?(?:amazon\.com|fetch\.com|referral\.fetch\.com|ibotta\.com|ibotta\.onelink\.me|fetchrewards\.com|rakuten\.com|prizerebel\.com|upside\.com|gumroad\.com)/i;
const forbiddenPatterns = [
  /https?:\/\/referral\.fetch\.com\/vvv3\/referralemail/i,
  /https?:\/\/www\.ibotta\.com\/referral\//i,
  /https?:\/\/www\.fetchrewards\.com\/referral\//i,
  /https?:\/\/(?:www\.)?amazon\.com\/s\?k=/i,
  /RZLGDB|\$25 referral bonus/i
];
let internalReferences = 0;
for (const file of files) {
  const text = fs.readFileSync(file, 'utf8');
  const rel = path.relative(root, file);
  const ids = [...text.matchAll(/<AffiliateLink\s+id=["']([^"']+)["']/g)].map((m) => m[1]);
  for (const id of ids) if (!registryIds.has(id)) errors.push(`${rel} uses unregistered affiliate id “${id}”`);
  for (const pattern of forbiddenPatterns) if (pattern.test(text)) errors.push(`${rel} contains forbidden affiliate or referral pattern ${pattern}`);
  for (const match of text.matchAll(/\[[^\]]*\]\(([^)]+)\)/g)) {
    const href = match[1].trim();
    if (href.startsWith('/')) {
      internalReferences += 1;
      const pathname = normalize(href.split(/[?#]/, 1)[0]);
      if (redirectMap.has(pathname)) continue;
      if (!routeSet.has(pathname)) errors.push(`${rel} links to missing internal route ${href}`);
    }
  }
  for (const match of text.matchAll(/(?:href|src)=["']([^"']+)["']/g)) {
    const href = match[1].trim();
    if (href.startsWith('/')) {
      internalReferences += 1;
      const pathname = normalize(href.split(/[?#]/, 1)[0]);
      if (redirectMap.has(pathname)) continue;
      if (!routeSet.has(pathname)) errors.push(`${rel} references missing internal route ${href}`);
    }
  }
  for (const match of text.matchAll(/https?:\/\/[^\s"')>]+/g)) {
    const url = match[0].replace(/[.,;]+$/, '');
    if (knownAffiliateHosts.test(url) && !registry.includes(url)) errors.push(`${rel} contains an affiliate-host URL outside src/data/affiliates.ts: ${url}`);
  }
}

for (const [source, destination] of redirectMap) {
  if (!routeSet.has(destination)) errors.push(`redirect destination does not exist: ${source} → ${destination}`);
}
const nextConfig = fs.readFileSync(path.join(root, 'next.config.mjs'), 'utf8');
for (const [source, destination] of redirectMap) {
  if (!nextConfig.includes(source) || !nextConfig.includes(destination)) errors.push(`missing Next.js redirect configuration for ${source} → ${destination}`);
}

if (errors.length) {
  console.error(`check:links failed (${errors.length} issue${errors.length === 1 ? '' : 's'}):`);
  for (const error of errors) console.error(`- ${error}`);
  process.exitCode = 1;
} else {
  console.log(`check:links passed: ${files.length} MDX routes, ${internalReferences} internal references, approved affiliate IDs and attributes verified.`);
}
