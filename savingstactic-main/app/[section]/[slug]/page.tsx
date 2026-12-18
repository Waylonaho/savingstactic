import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { ArticleView } from '@/components/ArticleView';
import { getAllDocuments, getDocument } from '@/lib/content';

export function generateStaticParams() {
  return getAllDocuments().filter((doc) => doc.section !== 'legal').map((doc) => ({ section: doc.section, slug: doc.slug }));
}
export const dynamicParams = false;

export async function generateMetadata({ params }: { params: Promise<{ section: string; slug: string }> }): Promise<Metadata> {
  const { section, slug } = await params;
  const doc = getDocument(section, slug);
  if (!doc) return {};
  return {
    title: doc.title,
    description: doc.description,
    alternates: { canonical: doc.canonicalUrl },
    openGraph: { type: 'article', title: doc.title, description: doc.description, url: doc.canonicalUrl, images: ['/opengraph-image'] },
    twitter: { card: 'summary_large_image', title: doc.title, description: doc.description, images: ['/opengraph-image'] }
  };
}

export default async function ArticlePage({ params }: { params: Promise<{ section: string; slug: string }> }) {
  const { section, slug } = await params;
  const doc = getDocument(section, slug);
  if (!doc) notFound();
  return <ArticleView doc={doc} />;
}
