import { notFound } from 'next/navigation';
import { sections } from '@/data/sections';
import { SectionIndexView } from '@/components/SectionIndexView';
import { CreditIndexView } from '@/components/CreditIndexView';
import { BlogArchiveView } from '@/components/BlogArchiveView';

export function generateStaticParams() { return [...sections.map((section) => ({ section: section.slug })), { section: 'blog' }]; }
export const dynamicParams = false;

export default async function LegacySectionIndexPage({ params }: { params: Promise<{ section: string }> }) {
  const { section } = await params;
  if (!sections.some((item) => item.slug === section) && section !== 'blog') notFound();
  if (section === 'credit') return <CreditIndexView />;
  if (section === 'blog') return <BlogArchiveView />;
  return <SectionIndexView slug={section} />;
}
