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
            width="28"
            height="28"
            viewBox="0 0 28 28"
            fill="none"
            aria-hidden="true"
          >
            <rect width="28" height="28" fill="#18181B" />
            <path
              d="M7 9h14M7 14h9M7 19h5M15 19l2.5 2.5L22 16"
              stroke="#FFFFFF"
              strokeWidth="1.8"
              strokeLinecap="square"
            />
            <rect x="20" y="7" width="3" height="3" fill="#166534" />
          </svg>
          <span className="font-heading text-lg font-bold tracking-editorial sm:text-xl">
            SavingsTactic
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
        <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 whitespace-nowrap font-mono text-[11px] font-bold uppercase tracking-wider text-ink/75">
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
