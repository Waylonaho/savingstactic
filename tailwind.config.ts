import type { Config } from 'tailwindcss';

const config: Config = {
  content: ['./app/**/*.{ts,tsx}', './src/**/*.{ts,tsx}', './content/**/*.mdx'],
  theme: {
    extend: {
      colors: {
        paper: '#F7F5F0',
        ledger: '#EFECE6',
        ink: '#18181B',
        muted: '#52525B',
        forest: '#166534',
        amber: '#B45309',
        rule: 'rgba(24, 24, 27, 0.14)'
      },
      fontFamily: {
        heading: ['var(--font-newsreader)', 'Georgia', 'Times New Roman', 'serif'],
        sans: ['Arial', 'Helvetica', 'sans-serif'],
        mono: ['ui-monospace', 'SFMono-Regular', 'Menlo', 'Consolas', 'monospace']
      },
      maxWidth: {
        reading: '46rem'
      },
      letterSpacing: {
        editorial: '-0.02em'
      }
    }
  },
  plugins: [require('@tailwindcss/typography')]
};

export default config;
