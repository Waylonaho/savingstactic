import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { sections } from '@/data/sections';
import { SectionIndexView } from '@/components/SectionIndexView';
import { CreditIndexView } from '@/components/CreditIndexView';
import { BlogArchiveView } from '@/components/BlogArchiveView';

export function generateStaticParams() { return [...sections.map((section) => ({ section: section.slug })), { section: 'blog' }]; }
export const dynamicParams = false;

export async function generateMetadata({ params }: { params: Promise<{ section: string }> }): Promise<Metadata> {
  const { section } = await params;
  const data = sections.find((item) => item.slug === section);
  if (section === 'blog') return { title: 'All Savings Guides & Tools', description: 'Search the SavingsTactic archive of store-rule guides, calculators, grocery math, and cashback explainers.', alternates: { canonical: '/blog' } };
  if (section === 'credit') return { title: 'Credit Guides & Utilization Calculator', description: 'Compare reported balances with credit limits, estimate paydowns, and review practical credit-building steps.', alternates: { canonical: '/credit' } };
  if (!data) return {};
  return { title: data.title, description: data.description, alternates: { canonical: `/${section}` } };
}

export default async function SectionPage({ params }: { params: Promise<{ section: string }> }) {
  const { section } = await params;
  if (!sections.some((item) => item.slug === section) && section !== 'blog') notFound();
  if (section === 'credit') return <CreditIndexView />;
  if (section === 'blog') return <BlogArchiveView />;
  return <SectionIndexView slug={section} />;
}
