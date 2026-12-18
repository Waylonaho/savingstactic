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
    <footer className="mt-14 border-t border-rule bg-white">
      <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
        <div className="border-l-2 border-amber bg-ledger px-4 py-3 text-xs leading-relaxed text-ink/85">
          <strong className="font-semibold">Affiliate disclosure.</strong> SavingsTactic may earn a commission when you use approved partner links. As an Amazon Associate, SavingsTactic earns from qualifying purchases. Partner links do not change our calculations or editorial conclusions.
        </div>
        <nav aria-label="Footer" className="mt-6 flex flex-wrap gap-x-5 gap-y-2 text-xs font-medium">
          {links.map(([label, href]) => <Link className="text-ink/75 underline decoration-ink/25 underline-offset-4 hover:text-navy" href={href} key={href}>{label}</Link>)}
        </nav>
        <div className="mt-5 flex flex-col gap-1 border-t border-rule pt-4 font-mono text-[10px] text-ink/55 sm:flex-row sm:justify-between">
          <span>© {new Date().getFullYear()} SavingsTactic</span>
          <span>Independent consumer math · No pop-ups · No sponsored rankings</span>
        </div>
      </div>
    </footer>
  );
}
