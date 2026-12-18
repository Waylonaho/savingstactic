import { LegalRoute, legalMetadata } from '@/components/LegalRoute';
const slug = 'about.html';
export async function generateMetadata() { return legalMetadata(slug); }
export default function Page() { return <LegalRoute slug={slug} />; }
