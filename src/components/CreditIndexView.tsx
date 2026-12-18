import Link from 'next/link';
import { CreditUtilizationCalculator } from './tools/CreditUtilizationCalculator';

export function CreditIndexView() {
  return (
    <main className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
      <header className="max-w-reading border-b border-ink pb-5">
        <p className="kicker">CREDIT / FIELD GUIDE</p>
        <h1 className="mt-2 font-heading text-3xl font-bold leading-tight tracking-editorial sm:text-4xl">Build credit without confusing account funding with a security deposit.</h1>
        <p className="mt-3 max-w-3xl text-sm leading-relaxed text-ink/75">Compare reported balances with card limits, review practical credit-building steps, and check provider terms before choosing an account or product.</p>
      </header>
      <section className="mt-7 border-b border-rule pb-6" aria-labelledby="credit-feature-title">
        <p className="kicker">FEATURED GUIDE</p>
        <h2 id="credit-feature-title" className="mt-2 font-heading text-xl font-bold tracking-editorial">How to build credit without a security deposit</h2>
        <p className="mt-2 max-w-3xl text-sm leading-relaxed text-ink/75">Learn how statement timing and reported balances work, and what fees, funding needs, and reporting practices to verify with a provider.</p>
        <Link className="mt-3 inline-block text-xs font-bold text-navy underline underline-offset-4" href="/credit/how-to-build-credit-for-free-without-security-deposit.html">Read the guide →</Link>
      </section>
      <CreditUtilizationCalculator />
      <nav aria-label="Credit section navigation" className="mt-8 border-t border-rule pt-4 text-xs">
        <Link className="font-semibold text-navy underline underline-offset-4" href="/credit/how-to-build-credit-for-free-without-security-deposit.html">Open the full credit-building guide →</Link>
      </nav>
    </main>
  );
}
