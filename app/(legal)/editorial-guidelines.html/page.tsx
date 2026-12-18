import { LegalRoute, legalMetadata } from '@/components/LegalRoute';
const slug = 'editorial-guidelines.html';
export async function generateMetadata() { return legalMetadata(slug); }
export default function Page() { return <LegalRoute slug={slug} />; }
