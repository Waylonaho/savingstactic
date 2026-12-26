import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
import { z } from 'zod';

const contentRoot = path.join(process.cwd(), 'content');

export const frontmatterSchema = z.object({
  title: z.string().min(1),
  description: z.string().min(80).max(200),
  section: z.string().min(1),
  slug: z.string().min(1),
  datePublished: z.string().min(1),
  dateModified: z.string().min(1),
  readTime: z.number().int().positive(),
  author: z.string().min(1),
  verifiedBy: z.string().min(1),
  hasAffiliateLinks: z.boolean(),
  canonicalUrl: z.string().url()
});

export type ArticleFrontmatter = z.infer<typeof frontmatterSchema>;
export type ArticleDocument = ArticleFrontmatter & { content: string; filePath: string };

function walkMdx(dir: string): string[] {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    return entry.isDirectory() ? walkMdx(full) : entry.name.endsWith('.mdx') ? [full] : [];
  });
}

function parseDocument(filePath: string): ArticleDocument {
  const source = fs.readFileSync(filePath, 'utf8');
  const parsed = matter(source);
  let frontmatter: ArticleFrontmatter;
  try {
    frontmatter = frontmatterSchema.parse(parsed.data);
  } catch (err) {
    console.error(`Invalid frontmatter in: ${filePath}`);
    throw err;
  }
  return { ...frontmatter, content: parsed.content, filePath };
}

let documentCache: ArticleDocument[] | undefined;
let documentIndexCache: Map<string, ArticleDocument> | undefined;

export function getAllDocuments(): ArticleDocument[] {
  if (!documentCache) {
    documentCache = walkMdx(contentRoot).map(parseDocument).sort((a, b) => a.title.localeCompare(b.title));
  }
  return documentCache;
}

function getDocumentIndex(): Map<string, ArticleDocument> {
  if (!documentIndexCache) {
    documentIndexCache = new Map();
    for (const doc of getAllDocuments()) {
      const slug = doc.slug.replace(/\.html$/, '');
      documentIndexCache.set(`${doc.section}/${slug}`, doc);
    }
  }
  return documentIndexCache;
}

export function getDocument(section: string, slug: string): ArticleDocument | undefined {
  const normalizedSlug = slug.replace(/\.html$/, '');
  const index = getDocumentIndex();
  return index.get(`${section}/${normalizedSlug}`) ?? index.get(`legal/${normalizedSlug}`);
}

export function getDocumentByRootSlug(slug: string): ArticleDocument | undefined {
  return getDocument('legal', slug);
}

export function getSectionDocuments(section: string): ArticleDocument[] {
  return getAllDocuments().filter((doc) => doc.section === section);
}

export function getSectionNames(): string[] {
  return [...new Set(getAllDocuments().map((doc) => doc.section))];
}

export function getDocRoute(doc: ArticleFrontmatter): string {
  return doc.section === 'legal' ? `/${doc.slug}` : `/${doc.section}/${doc.slug}`;
}
