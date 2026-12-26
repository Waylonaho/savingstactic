import { MDXRemote } from 'next-mdx-remote/rsc';
import type { ArticleDocument } from '@/lib/content';
import { mdxComponents } from '@/components/MDXComponents';
import { ToolEmbed } from '@/components/tools/ToolEmbed';

const baseUrl = 'https://www.savingstactic.com';
const validDate = (value: string) =>
  /^\d{4}-\d{2}-\d{2}$/.test(value) && !Number.isNaN(Date.parse(value));
const listed = (value: string) =>
  Boolean(value) &&
  value !== 'Not listed in source' &&
  value !== 'Not specified in source';

export function ArticleView({ doc }: { doc: ArticleDocument }) {
  const sectionLabel =
    doc.section.charAt(0).toUpperCase() + doc.section.slice(1);

  const breadcrumbs = [
    { '@type': 'ListItem', position: 1, name: 'Home', item: `${baseUrl}/` },
    ...(doc.section === 'legal'
      ? []
      : [
          {
            '@type': 'ListItem',
            position: 2,
            name: sectionLabel,
            item: `${baseUrl}/${doc.section}`
          }
        ]),
    {
      '@type': 'ListItem',
      position: doc.section === 'legal' ? 2 : 3,
      name: doc.title,
      item: doc.canonicalUrl
    }
  ];

  const articleJsonLd = {
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'Article',
        headline: doc.title,
        description: doc.description,
        ...(validDate(doc.datePublished)
          ? { datePublished: doc.datePublished }
          : {}),
        ...(validDate(doc.dateModified)
          ? { dateModified: doc.dateModified }
          : {}),
        ...(listed(doc.author)
          ? {
              author: {
                '@type': 'Organization',
                name: doc.author,
                url: `${baseUrl}/authors.html`
              }
            }
          : {}),
        publisher: { '@id': `${baseUrl}/#organization` },
        mainEntityOfPage: { '@type': 'WebPage', '@id': doc.canonicalUrl },
        ...(listed(doc.verifiedBy)
          ? { reviewedBy: { '@type': 'Organization', name: doc.verifiedBy } }
          : {})
      },
      { '@type': 'BreadcrumbList', itemListElement: breadcrumbs }
    ]
  };

  const toolSlug =
    doc.section === 'tools' || doc.slug === 'cvs-98-percent-rule-calculator.html'
      ? doc.slug
      : '';

  const mdxOptions = { blockJS: false, blockDangerousJS: true } as const;

  return (
    <div className="mx-auto max-w-6xl px-4 py-7 sm:px-6 sm:py-10">
      <article className="mx-auto max-w-reading">
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(articleJsonLd) }}
        />
        <div className="border-b border-ink/20 pb-5">
          <p className="kicker">
            {doc.section === 'legal'
              ? 'SAVINGSTACTIC / TRUST'
              : `${doc.section.toUpperCase()} / FIELD GUIDE`}
          </p>
          <h1 className="mt-2 font-heading text-3xl font-bold leading-tight tracking-editorial sm:text-4xl">
            {doc.title}
          </h1>
          <p className="mt-3 max-w-3xl text-sm leading-relaxed text-ink/75">
            {doc.description}
          </p>
          <div className="mt-4 flex flex-wrap gap-x-4 gap-y-1 font-mono text-[10px] uppercase tracking-wide text-ink/60">
            {listed(doc.author) && <span>By {doc.author}</span>}
            {listed(doc.verifiedBy) && <span>Verified by {doc.verifiedBy}</span>}
            {validDate(doc.dateModified) && <span>Updated {doc.dateModified}</span>}
            <span>{doc.readTime} min read</span>
          </div>
        </div>
        {toolSlug && <ToolEmbed slug={toolSlug} />}
        <div className="article-copy prose prose-sm max-w-none prose-headings:font-heading prose-headings:tracking-editorial prose-a:text-navy prose-strong:text-ink">
          <MDXRemote
            source={doc.content}
            components={mdxComponents}
            options={mdxOptions}
          />
        </div>
        <nav
          aria-label="Breadcrumb"
          className="mt-10 border-t border-rule pt-4 font-mono text-[10px] text-ink/60"
        >
          <a className="underline underline-offset-2" href="/">
            Home
          </a>
          {doc.section !== 'legal' && (
            <>
              {' '}
              /{' '}
              <a className="underline underline-offset-2" href={`/${doc.section}`}>
                {sectionLabel}
              </a>
            </>
          )}{' '}
          / <span>{doc.title}</span>
        </nav>
      </article>
    </div>
  );
}
