import Link from 'next/link';
import type { ComponentProps, ReactNode } from 'react';
import { AffiliateLink } from './AffiliateLink';
import { DiagnosticTable } from './DiagnosticTable';
import { ShrinkflationCalculator } from './tools/ShrinkflationCalculator';
import { DownloadSignupForm } from './DownloadSignupForm';
import { NewsletterSignupForm } from './NewsletterSignupForm';

function ArticleLink({ href = '', children, ...props }: ComponentProps<'a'>) {
  const external = /^https?:\/\//i.test(href);
  if (!external) return <Link href={href || '#'} {...props}>{children}</Link>;
  return <a href={href} target="_blank" rel="noopener noreferrer" {...props}>{children}</a>;
}

function Table({ children }: { children?: ReactNode }) {
  return <div className="table-scroll" role="region" aria-label="Article table" tabIndex={0}><table className="article-table">{children}</table></div>;
}

export const mdxComponents = {
  a: ArticleLink,
  table: Table,
  AffiliateLink,
  DiagnosticTable,
  DownloadSignupForm,
  NewsletterSignupForm,
  ShrinkflationCalculator,
  h2: (props: ComponentProps<'h2'>) => <h2 className="article-h2" {...props} />,
  h3: (props: ComponentProps<'h3'>) => <h3 className="article-h3" {...props} />,
  blockquote: (props: ComponentProps<'blockquote'>) => <blockquote className="editorial-quote" {...props} />
};
