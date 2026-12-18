import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';

const root = process.cwd();
const contentRoot = path.join(root, 'content');
const site = 'https://www.savingstactic.com';
const allowedSections = new Set(['tactics', 'rewards', 'earn', 'credit', 'tools', 'downloads', 'legal']);
const errors = [];

function walk(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    return entry.isDirectory() ? walk(full) : entry.name.endsWith('.mdx') ? [full] : [];
  });
}

const files = walk(contentRoot);
const routes = new Map();
const canonicals = new Map();
for (const file of files) {
  const relative = path.relative(root, file);
  const parsed = matter(fs.readFileSync(file, 'utf8'));
  const data = parsed.data;
  const section = data.section;
  const slug = data.slug;
  if (typeof section !== 'string' || !allowedSections.has(section)) {
    errors.push(`${relative}: invalid section ${JSON.stringify(section)}`);
    continue;
  }
  if (typeof slug !== 'string' || !slug.endsWith('.html')) {
    errors.push(`${relative}: slug must preserve its legacy .html suffix`);
    continue;
  }
  const route = section === 'legal' ? `/${slug}` : `/${section}/${slug}`;
  const canonical = `${site}${route}`;
  if (data.canonicalUrl !== canonical) errors.push(`${relative}: canonicalUrl must be ${canonical}`);
  if (routes.has(route)) errors.push(`${relative}: duplicate route ${route} also defined in ${routes.get(route)}`);
  else routes.set(route, relative);
  if (canonicals.has(data.canonicalUrl)) errors.push(`${relative}: duplicate canonical ${data.canonicalUrl} also defined in ${canonicals.get(data.canonicalUrl)}`);
  else canonicals.set(data.canonicalUrl, relative);

  if (typeof data.title !== 'string' || !data.title.trim()) errors.push(`${relative}: missing title`);
  if (typeof data.description !== 'string' || data.description.length < 140 || data.description.length > 160) {
    errors.push(`${relative}: meta description must be 140–160 characters (found ${typeof data.description === 'string' ? data.description.length : 'missing'})`);
  }
  for (const dateField of ['datePublished', 'dateModified']) {
    const dateValue = data[dateField];
    const sourceOmission = dateValue === 'Not specified in source' || dateValue === 'Not listed in source';
    if (!sourceOmission && (typeof dateValue !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(dateValue) || Number.isNaN(Date.parse(dateValue)))) {
      errors.push(`${relative}: ${dateField} must be a valid YYYY-MM-DD date`);
    }
  }
  if (typeof data.author !== 'string' || !data.author.trim()) errors.push(`${relative}: missing author metadata`);
  if (typeof data.verifiedBy !== 'string' || !data.verifiedBy.trim()) errors.push(`${relative}: missing reviewer metadata field`);
  const usesAffiliateComponent = /<AffiliateLink\b/.test(parsed.content);
  if (data.hasAffiliateLinks !== usesAffiliateComponent) errors.push(`${relative}: hasAffiliateLinks does not match AffiliateLink component usage`);
}

const requiredFiles = [
  'app/robots.ts',
  'app/sitemap.ts',
  'app/opengraph-image.tsx',
  'app/layout.tsx',
  'src/components/ArticleView.tsx',
  'next.config.mjs'
];
for (const file of requiredFiles) if (!fs.existsSync(path.join(root, file))) errors.push(`Missing SEO/route file: ${file}`);

const robots = fs.readFileSync(path.join(root, 'app/robots.ts'), 'utf8');
if (!robots.includes(`${site}/sitemap.xml`)) errors.push('robots.ts must advertise the canonical sitemap URL');
const sitemap = fs.readFileSync(path.join(root, 'app/sitemap.ts'), 'utf8');
if (!sitemap.includes('getAllDocuments()') || !sitemap.includes('doc.canonicalUrl')) errors.push('sitemap.ts must include canonical MDX routes');
const openGraph = fs.readFileSync(path.join(root, 'app/opengraph-image.tsx'), 'utf8');
if (!openGraph.includes('ImageResponse') || !openGraph.includes('1200')) errors.push('Open Graph image route is missing its image response or dimensions');
const layout = fs.readFileSync(path.join(root, 'app/layout.tsx'), 'utf8');
if (!layout.includes("'@id': `${baseUrl}/#organization`")) errors.push('layout.tsx must expose a stable Organization JSON-LD @id');
const article = fs.readFileSync(path.join(root, 'src/components/ArticleView.tsx'), 'utf8');
for (const marker of ["'@type': 'Article'", "'@type': 'BreadcrumbList'", 'publisher: { \'@id\': `${baseUrl}/#organization` }']) {
  if (!article.includes(marker)) errors.push(`ArticleView.tsx is missing structured-data marker ${marker}`);
}
const nextConfig = fs.readFileSync(path.join(root, 'next.config.mjs'), 'utf8');
if (!nextConfig.includes("source: '/index.html', destination: '/', permanent: true")) errors.push('next.config.mjs must preserve /index.html as a canonical redirect');
if (fs.existsSync(path.join(root, 'app/index.html/page.tsx'))) errors.push('Remove the root app/index.html route; it collides with the homepage output. Keep its redirect in next.config.mjs.');

if (errors.length) {
  console.error(`check:seo failed (${errors.length} issue${errors.length === 1 ? '' : 's'}):`);
  for (const error of errors) console.error(`- ${error}`);
  process.exitCode = 1;
} else {
  console.log(`check:seo passed: ${files.length} MDX routes, unique canonical URLs, 140–160 character descriptions, and robots/sitemap/Open Graph/JSON-LD checks.`);
}
