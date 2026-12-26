import Link from 'next/link';

const nav = [
  ['Tactics', '/tactics'],
  ['Rewards', '/rewards'],
  ['Earn', '/earn'],
  ['Credit', '/credit'],
  ['Tools', '/tools']
] as const;

export function SiteHeader() {
  return (
    <header className="site-header sticky top-0 z-40 border-b border-ink bg-paper">
      <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3 sm:px-6">
        <Link
          href="/"
          className="brand inline-flex shrink-0 items-center gap-2.5 text-ink"
          aria-label="SavingsTactic home"
        >
          <svg
            width="30"
            height="30"
            viewBox="0 0 32 32"
            fill="none"
            aria-hidden="true"
          >
            <path
              d="M3 3h19l7 7v19H3V3z"
              fill="#F7F5F0"
              stroke="#18181B"
              strokeWidth="1.6"
            />
            <path
              d="M5.5 5.5h15.2l5.8 5.8v15.2h-21V5.5z"
              stroke="#18181B"
              strokeWidth="0.6"
              strokeOpacity="0.3"
            />
            <path d="M22 3l7 7h-7V3z" fill="#166534" />
            <path
              d="M9 12.5h9.5M9 16.8h6.5M9 21.2h4M15.8 20.6l2.4 2.4 5.2-5.6"
              stroke="#18181B"
              strokeWidth="1.6"
              strokeLinecap="square"
            />
          </svg>
          <span className="font-heading text-2xl font-bold leading-none tracking-editorial text-ink">
            Savings<em className="font-normal italic text-forest">Tactic</em>
          </span>
        </Link>

        <nav
          aria-label="Primary"
          className="hidden items-center gap-6 md:flex"
        >
          {nav.map(([label, href]) => (
            <Link className="nav-link text-ink/85" href={href} key={label}>
              {label}
            </Link>
          ))}
        </nav>

        <Link
          href="/tools/grocery-unit-price-calculator.html"
          className="button-primary shrink-0 px-3.5 py-2 text-xs font-bold"
        >
          Unit-Price Tool
        </Link>
      </div>

      <nav
        aria-label="Section navigation"
        className="mobile-nav border-t border-rule px-4 py-2 md:hidden"
      >
        <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 whitespace-nowrap text-[11px] font-bold uppercase tracking-wider text-ink/75">
          {nav.map(([label, href]) => (
            <Link className="nav-link" href={href} key={label}>
              {label}
            </Link>
          ))}
        </div>
      </nav>
    </header>
  );
}
