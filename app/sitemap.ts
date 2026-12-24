import type { MetadataRoute } from 'next';
import { getAllDocuments } from '@/lib/content';
import { sections } from '@/data/sections';

const base = 'https://www.savingstactic.com';

export default function sitemap(): MetadataRoute.Sitemap {
  const staticPaths = new Set([
    '/',
    ...sections.map((section) => `/${section.slug}`),
    '/blog'
  ]);

  const pages: MetadataRoute.Sitemap = Array.from(staticPaths).map((route) => ({
    url: `${base}${route}`,
    changeFrequency: route !== '/' ? 'weekly' : 'monthly',
    priority: route !== '/' ? 0.75 : 1
  }));

  const seenUrls = new Set(pages.map((p) => p.url));

  for (const doc of getAllDocuments()) {
    const url = doc.canonicalUrl;
    if (!url || seenUrls.has(url)) continue;
    seenUrls.add(url);

    pages.push({
      url,
      lastModified: /^\d{4}-\d{2}-\d{2}$/.test(doc.dateModified)
        ? new Date(doc.dateModified)
        : undefined,
      changeFrequency: 'monthly',
      priority: doc.section === 'legal' ? 0.3 : 0.65
    });
  }

  return pages;
}
