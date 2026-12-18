import { LegalRoute, legalMetadata } from '@/components/LegalRoute';
const slug = 'contact.html';
export async function generateMetadata() { return legalMetadata(slug); }
export default function Page() { return <LegalRoute slug={slug} />; }
