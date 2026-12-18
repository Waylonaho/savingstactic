import { LegalRoute, legalMetadata } from '@/components/LegalRoute';
const slug = 'deals-disclaimer.html';
export async function generateMetadata() { return legalMetadata(slug); }
export default function Page() { return <LegalRoute slug={slug} />; }
