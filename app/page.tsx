import Link from 'next/link';
import { ReceiptCard } from '@/components/ReceiptCard';
import { SectionGrid } from '@/components/SectionGrid';
import { SectionSearch } from '@/components/SectionSearch';
import { getAllDocuments, getDocRoute } from '@/lib/content';

export default function HomePage() {
  const docs = getAllDocuments().filter((doc) => doc.section !== 'legal');
  const items = docs.map((doc) => ({
    title: doc.title,
    description: doc.description,
    href: getDocRoute(doc),
    category: doc.section
  }));

  return (
    <div className="mx-auto max-w-6xl px-4 pb-8 pt-6 sm:px-6 sm:pt-9">
      <div className="grid items-start gap-6 border-b border-ink pb-7 md:grid-cols-[minmax(0,1fr)_340px] md:gap-10">
        <section>
          <p className="kicker">Consumer math · Store rules</p>
          <h1 className="mt-2 max-w-3xl font-heading text-[2rem] font-bold leading-[1.03] tracking-editorial sm:text-4xl">
            The shelf tag says sale. The unit math tells the truth.
          </h1>
          <p className="mt-4 max-w-3xl text-sm leading-relaxed">
            A 24 oz jar on sale for $3.60 costs $0.15 an ounce, while a 32 oz jar at $4.16 costs $0.13 an ounce.
            Factoring in package size, store coupons, and app rebates tells you which is actually cheaper.
          </p>
          <SectionSearch items={items} />
        </section>
        <ReceiptCard />
      </div>

      <SectionGrid />

      <section className="mt-10 border-t border-ink pt-5" aria-labelledby="tools-start-title">
        <div className="flex flex-wrap items-end justify-between gap-2">
          <div>
            <p className="kicker">START WITH A TOOL</p>
            <h2 id="tools-start-title" className="mt-1 font-heading text-xl font-bold tracking-editorial">
              Do the math before you buy.
            </h2>
          </div>
          <Link className="text-xs font-bold text-navy underline underline-offset-4" href="/tools/">
            All tools →
          </Link>
        </div>
        <div className="mt-4 grid gap-0 border-y border-rule sm:grid-cols-3">
          <ToolLink
            href="/tools/grocery-unit-price-calculator.html"
            kicker="DEAL MATH"
            title="Grocery Unit Price Calculator"
            text="Compare package sizes after instant coupons and possible rebates."
          />
          <ToolLink
            href="/tools/grocery-rebate-and-savings-ledger.html"
            kicker="REBATE LOG"
            title="Out-of-Pocket & Rebate Ledger"
            text="Keep register cash separate from pending and confirmed rewards."
          />
          <ToolLink
            href="/tools/free-grocery-price-book-template.html"
            kicker="PRICE BOOK"
            title="Free Grocery Price Book"
            text="Track household benchmarks and export your own worksheet."
          />
        </div>
      </section>

      <section className="mt-8 border-t border-rule pt-5" aria-labelledby="popular-guides-title">
        <p className="kicker">MOST-USED PLAYBOOKS</p>
        <h2 id="popular-guides-title" className="mt-1 font-heading text-lg font-bold tracking-editorial">
          Start with the guides that save the most immediately.
        </h2>
        <div className="mt-3 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <GuideLink
            href="/credit/how-to-build-credit-for-free-without-security-deposit.html"
            label="Credit · 2-Date Rule"
            title="Build Credit With No Security Deposit"
          />
          <GuideLink
            href="/rewards/cvs-extrabucks-hacks.html"
            label="CVS · Rolling"
            title="CVS ExtraBucks Rolling & Stacking Hacks"
          />
          <GuideLink
            href="/tactics/how-do-kroger-fuel-points-work.html"
            label="Kroger · 2026"
            title="Kroger Points: 10¢/gal Fuel vs. $1 Groceries"
          />
          <GuideLink
            href="/tactics/stretch-grocery-budget-gift-cards.html"
            label="Gift Cards · Math"
            title="Triple-Stack Discounted Grocery Gift Cards"
          />
        </div>
      </section>
    </div>
  );
}

function ToolLink({
  href,
  kicker,
  title,
  text
}: {
  href: string;
  kicker: string;
  title: string;
  text: string;
}) {
  return (
    <Link
      className="border-b border-rule px-0 py-4 no-underline hover:bg-ledger sm:border-b-0 sm:px-3 sm:first:pl-0 sm:not(:last-child):border-r"
      href={href}
    >
      <span className="kicker">{kicker}</span>
      <strong className="mt-1 block text-sm">{title}</strong>
      <span className="mt-1 block text-xs leading-relaxed text-ink/70">{text}</span>
    </Link>
  );
}

function GuideLink({ href, label, title }: { href: string; label: string; title: string }) {
  return (
    <Link
      className="block border border-rule bg-paper p-3 no-underline hover:bg-ledger"
      href={href}
    >
      <span className="kicker">{label}</span>
      <strong className="mt-1 block text-sm leading-snug text-ink">{title}</strong>
    </Link>
  );
}
