import { permanentRedirect, notFound } from 'next/navigation';
import { sections } from '@/data/sections';

export function generateStaticParams() {
  return [...sections.map((section) => ({ section: section.slug })), { section: 'blog' }];
}
export const dynamicParams = false;

export default async function LegacySectionIndexPage({
  params
}: {
  params: Promise<{ section: string }>;
}) {
  const { section } = await params;
  if (!sections.some((item) => item.slug === section) && section !== 'blog') {
    notFound();
  }
  permanentRedirect(`/${section}`);
}
