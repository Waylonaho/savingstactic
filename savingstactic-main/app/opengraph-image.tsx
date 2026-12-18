import { ImageResponse } from 'next/og';
export const runtime = 'nodejs';
export const alt = 'SavingsTactic — the unit math behind a better buy';
export const size = { width: 1200, height: 630 };
export const contentType = 'image/png';

export default function OpenGraphImage() {
  return new ImageResponse(
    <div style={{ width: '100%', height: '100%', display: 'flex', flexDirection: 'column', justifyContent: 'space-between', background: '#F7F5F0', color: '#1C1B18', padding: '64px', fontFamily: 'Arial, Helvetica, sans-serif' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 16, color: '#0F3D68', fontSize: 24, fontWeight: 700 }}><div style={{ width: 36, height: 36, background: '#0F3D68', border: '2px solid #0F3D68' }} /><span>SavingsTactic</span><span style={{ color: '#B45309', fontFamily: 'monospace', fontSize: 15, letterSpacing: 2 }}>CONSUMER MATH · STORE RULES</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 18, maxWidth: 900 }}><div style={{ display: 'flex', flexDirection: 'column', fontSize: 54, lineHeight: 1.04, fontWeight: 700, letterSpacing: -2 }}><span>The shelf tag says sale.</span><span>The unit math tells the truth.</span></div><div style={{ fontFamily: 'monospace', fontSize: 22, color: '#143628' }}>REGISTER CASH ≠ PENDING REBATE</div></div>
      <div style={{ display: 'flex', justifyContent: 'space-between', borderTop: '1px solid rgba(28,27,24,.25)', paddingTop: 18, fontFamily: 'monospace', fontSize: 16 }}><span>savingstactic.com</span><span>INDEPENDENT CONSUMER-MATH FIELD GUIDE</span></div>
    </div>, size
  );
}
