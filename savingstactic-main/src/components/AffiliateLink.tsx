import type { ReactNode } from 'react';
import { affiliates, type AffiliateId } from '@/data/affiliates';

type Props = { id: AffiliateId; children?: ReactNode; label?: string };

export function AffiliateLink({ id, children, label }: Props) {
  const partner = affiliates[id];
  const text = children ?? label ?? partner.label;
  if (!partner.url || partner.status !== 'approved') {
    return <span className="font-semibold text-ink">{text} <span className="font-normal text-amber">(partner link pending verification)</span></span>;
  }
  return (
    <span className="affiliate-wrap">
      <a href={partner.url} rel="nofollow sponsored noopener" target="_blank" className="font-semibold text-navy underline decoration-navy/30 underline-offset-4 hover:decoration-navy">{text}</a>
      <small className="affiliate-note">We may earn a commission from this partner link.</small>
    </span>
  );
}
