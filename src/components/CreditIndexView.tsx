import Link from 'next/link';
import { CreditUtilizationCalculator } from './tools/CreditUtilizationCalculator';

export function CreditIndexView() {
  return (
    <main className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
      <header className="max-w-reading border-b border-ink pb-5">
        <p className="kicker">CREDIT / FIELD GUIDE</p>
        <h1 className="mt-2 font-heading text-3xl font-bold leading-tight tracking-editorial sm:text-4xl">
          Build credit without confusing account funding with a security deposit.
        </h1>
        <p className="mt-3 max-w-3xl text-sm leading-relaxed text-ink/75">
          Compare reported balances with card limits, review practical credit-building steps, and check provider terms before choosing an account or product.
        </p>
      </header>

      <section className="mt-7 grid gap-6 border-b border-rule pb-7 md:grid-cols-2" aria-labelledby="credit-feature-title">
        <div>
          <p className="kicker">FEATURED GUIDE</p>
          <h2 id="credit-feature-title" className="mt-2 font-heading text-xl font-bold tracking-editorial">
            How to build credit without a security deposit
          </h2>
          <p className="mt-2 text-sm leading-relaxed text-ink/75">
            Learn the two-date snapshot rule that controls reported utilization, plus what fees, funding needs, and reporting practices to verify with a provider.
          </p>
          <Link
            className="mt-3 inline-block text-xs font-bold text-navy underline underline-offset-4"
            href="/credit/how-to-build-credit-for-free-without-security-deposit.html"
          >
            Read the full guide →
          </Link>
          <p className="mt-2 text-sm leading-relaxed text-ink/75">
            Compare cred.ai, Kikoff, Grow Credit, and Self on deposits, monthly cost, credit checks, and bureau reporting.
          </p>
          <Link
            className="mt-2 inline-block text-xs font-bold text-navy underline underline-offset-4"
            href="/credit/no-deposit-credit-builders-compared.html"
          >
            Compare no-deposit credit builders →
          </Link>
        </div>

        <aside className="border border-rule bg-ledger p-4 sm:p-5" aria-label="No-deposit credit builder option">
          <p className="kicker">NO-DEPOSIT OPTION</p>
          <h3 className="mt-1 font-heading text-base font-bold text-ink">cred.ai</h3>
          <p className="mt-1.5 text-xs leading-relaxed text-ink/75">
            Debit-linked credit building with no cash security deposit and no interest. Sign up at{' '}
            <a
              href="https://www.cred.ai"
              target="_blank"
              rel="noopener noreferrer"
              className="font-semibold text-navy underline underline-offset-2"
            >
              cred.ai
            </a>{' '}
            and enter <strong className="font-mono text-ink">RZLGDB</strong> in the &ldquo;Special Code&rdquo; field right after your email address.
          </p>
        </aside>
      </section>

      <CreditUtilizationCalculator />
    </main>
  );
}
