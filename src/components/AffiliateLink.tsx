import type { ReactNode } from 'react';
import { affiliates, type AffiliateId } from '@/data/affiliates';

type Props = {
  id: AffiliateId;
  children?: ReactNode;
  label?: string;
};

export function AffiliateLink({ id, children, label }: Props) {
  const partner = affiliates[id];
  const text = children ?? label ?? partner.label;

  if (!partner.url || partner.status !== 'approved') {
    return (
      <span className="font-semibold text-ink">
        {text}{' '}
        <span className="text-xs font-normal text-amber">
          (link pending verification)
        </span>
      </span>
    );
  }

  return (
    <a
      href={partner.url}
      rel="nofollow sponsored noopener"
      target="_blank"
      className="font-semibold text-navy underline decoration-navy/40 underline-offset-4 transition-colors hover:decoration-navy"
      title={`Partner link (${partner.program}) — we may earn a commission at no extra cost to you.`}
    >
      {text}
    </a>
  );
}
