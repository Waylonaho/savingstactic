import Link from 'next/link';

const links = [
  ['About', '/about.html'],
  ['Editorial Guidelines', '/editorial-guidelines.html'],
  ['Affiliate Disclosure', '/affiliate-disclosure.html'],
  ['Deals Disclaimer', '/deals-disclaimer.html'],
  ['Authors', '/authors.html'],
  ['Privacy', '/privacy.html'],
  ['Terms', '/terms.html'],
  ['Contact', '/contact.html']
] as const;

export function SiteFooter() {
  return (
    <footer className="mt-16 border-t border-ink bg-paper">
      <div className="mx-auto max-w-6xl px-4 py-10 sm:px-6">
        <div className="border-l-2 border-forest bg-ledger px-4 py-3 text-xs leading-relaxed text-ink/85">
          <strong className="font-bold text-ink">Affiliate disclosure:</strong>{' '}
          SavingsTactic may earn a commission from approved partner links. As an
          Amazon Associate, SavingsTactic earns from qualifying purchases. Partner
          links never affect our math, rankings, or recommendations.
        </div>

        <nav
          aria-label="Footer"
          className="mt-6 flex flex-wrap gap-x-6 gap-y-2.5 text-xs font-medium"
        >
          {links.map(([label, href]) => (
            <Link
              className="text-muted underline decoration-ink/20 underline-offset-4 transition-colors hover:text-forest hover:decoration-forest"
              href={href}
              key={href}
            >
              {label}
            </Link>
          ))}
        </nav>

        <div className="mt-6 flex flex-col gap-1 border-t border-rule pt-4 font-mono text-[11px] text-muted sm:flex-row sm:justify-between">
          <span>© {new Date().getFullYear()} SavingsTactic</span>
          <span>Plain-English money math · No pop-ups · No hype</span>
        </div>
      </div>
    </footer>
  );
}
