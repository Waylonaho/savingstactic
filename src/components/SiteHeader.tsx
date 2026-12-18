import Link from 'next/link';

const nav = [
  ['Tactics', '/tactics/'],
  ['Rewards', '/rewards/'],
  ['Earn', '/earn/'],
  ['Credit', '/credit/'],
  ['Tools', '/tools/']
] as const;

export function SiteHeader() {
  return (
    <header className="site-header sticky top-0 z-40 border-b border-rule bg-white">
      <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3 sm:px-6">
        <Link href="/" className="brand inline-flex shrink-0 items-center gap-2 text-ink" aria-label="SavingsTactic home">
          <svg width="30" height="30" viewBox="0 0 32 32" fill="none" aria-hidden="true">
            <rect x="2.5" y="3.5" width="27" height="25" rx="2" fill="#0F3D68" />
            <path d="M8 10.5h14M8 15.5h10M14.5 22l3-3 3 3 4-5" stroke="white" strokeWidth="1.8" strokeLinecap="square" strokeLinejoin="miter" />
            <circle cx="23.5" cy="10.5" r="1.7" fill="#B45309" />
          </svg>
          <span className="font-heading text-lg font-bold tracking-editorial sm:text-xl">SavingsTactic</span>
        </Link>
        <nav aria-label="Primary" className="hidden items-center gap-4 text-sm font-medium text-ink/80 md:flex">
          {nav.map(([label, href]) => <Link className="nav-link" href={href} key={label}>{label}</Link>)}
        </nav>
        <Link href="/tools/grocery-unit-price-calculator.html" className="button-primary shrink-0 px-3 py-2 text-[10px] font-bold uppercase tracking-[0.08em] sm:text-xs">
          Deal Math Tool
        </Link>
      </div>
      <nav aria-label="Section navigation" className="mobile-nav border-t border-rule/70 px-4 py-2 md:hidden">
        <div className="mx-auto flex max-w-6xl items-center justify-between gap-3 whitespace-nowrap text-[10px] font-medium uppercase tracking-[0.06em] text-ink/75">
          {nav.map(([label, href]) => <Link className="nav-link" href={href} key={label}>{label}</Link>)}
        </div>
      </nav>
    </header>
  );
}
