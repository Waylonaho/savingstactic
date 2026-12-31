import type { Metadata } from 'next';
import { Newsreader } from 'next/font/google';
import './globals.css';
import { SiteHeader } from '@/components/SiteHeader';
import { SiteFooter } from '@/components/SiteFooter';
import { Analytics } from '@vercel/analytics/next';
import { SpeedInsights } from '@vercel/speed-insights/next';

const newsreader = Newsreader({
  subsets: ['latin'],
  style: ['normal', 'italic'],
  weight: ['400', '500', '600', '700'],
  variable: '--font-newsreader',
  display: 'swap'
});

const baseUrl = 'https://www.savingstactic.com';

export const metadata: Metadata = {
  metadataBase: new URL(baseUrl),
  title: {
    default: 'SavingsTactic | Plain-English Money Math & Online Income',
    template: '%s | SavingsTactic'
  },
  description:
    'Learn how store coupon stacking, cashback apps, loyalty rewards, and realistic online income work—broken down into simple math anyone can use.',
  alternates: { canonical: '/' },
  icons: {
    icon: [{ url: '/favicon.svg', type: 'image/svg+xml' }],
    shortcut: '/favicon.svg'
  },
  openGraph: {
    type: 'website',
    siteName: 'SavingsTactic',
    title: 'SavingsTactic | Plain-English Money Math & Online Income',
    description:
      'Simple explanations of store rules, cashback math, and real ways to earn or save money online.',
    url: baseUrl,
    images: ['/opengraph-image']
  },
  twitter: {
    card: 'summary_large_image',
    title: 'SavingsTactic',
    images: ['/opengraph-image']
  },
  robots: { index: true, follow: true }
};

const organization = {
  '@context': 'https://schema.org',
  '@type': 'Organization',
  '@id': `${baseUrl}/#organization`,
  name: 'SavingsTactic',
  url: baseUrl,
  description:
    'Plain-English consumer math, store rules, and realistic online income guides.'
};

export default function RootLayout({
  children
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" className={newsreader.variable}>
      <body className="flex min-h-screen flex-col bg-paper text-ink antialiased">
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(organization) }}
        />
        <SiteHeader />
        <main className="w-full flex-1">{children}</main>
        <SiteFooter />
        <Analytics />
        <SpeedInsights />
      </body>
    </html>
  );
}
