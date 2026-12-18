import type { Metadata } from 'next';
import './globals.css';
import { SiteHeader } from '@/components/SiteHeader';
import { SiteFooter } from '@/components/SiteFooter';

const baseUrl = 'https://www.savingstactic.com';

export const metadata: Metadata = {
  metadataBase: new URL(baseUrl),
  title: { default: 'SavingsTactic | Real Unit Math, Store Rewards & Grocery Deals', template: '%s | SavingsTactic' },
  description: 'Compare real unit prices, understand store coupon rules, and separate register cash from later rebates with practical consumer math.',
  alternates: { canonical: '/' },
  openGraph: { type: 'website', siteName: 'SavingsTactic', title: 'SavingsTactic | Real Unit Math, Store Rewards & Grocery Deals', description: 'Independent consumer math, store rules, and practical shopping tools.', url: baseUrl, images: ['/opengraph-image'] },
  twitter: { card: 'summary_large_image', title: 'SavingsTactic', images: ['/opengraph-image'] },
  robots: { index: true, follow: true }
};

const organization = {
  '@context': 'https://schema.org',
  '@type': 'Organization',
  '@id': `${baseUrl}/#organization`,
  name: 'SavingsTactic',
  url: baseUrl,
  description: 'Independent consumer-math and store-rules publication.'
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body className="flex min-h-screen flex-col bg-paper text-ink antialiased">
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(organization) }} />
        <SiteHeader />
        <main className="w-full flex-1">{children}</main>
        <SiteFooter />
      </body>
    </html>
  );
}
