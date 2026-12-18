import { notFound } from 'next/navigation';
import type { Metadata } from 'next';
import { ArticleView } from './ArticleView';
import { getDocumentByRootSlug } from '@/lib/content';

export async function legalMetadata(slug: string): Promise<Metadata> {
  const doc = getDocumentByRootSlug(slug);
  if (!doc) return {};
  return { title: doc.title, description: doc.description, alternates: { canonical: doc.canonicalUrl }, openGraph: { type: 'article', title: doc.title, description: doc.description, url: doc.canonicalUrl, images: ['/opengraph-image'] } };
}

export function LegalRoute({ slug }: { slug: string }) {
  const doc = getDocumentByRootSlug(slug);
  if (!doc) notFound();
  return <ArticleView doc={doc} />;
}
