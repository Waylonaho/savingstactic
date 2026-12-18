import type { Config } from 'tailwindcss';

const config: Config = {
  content: ['./app/**/*.{ts,tsx}', './src/**/*.{ts,tsx}', './content/**/*.mdx'],
  theme: {
    extend: {
      colors: {
        paper: '#F7F5F0',
        ledger: '#F2EFE9',
        ink: '#1C1B18',
        navy: '#0F3D68',
        amber: '#B45309',
        forest: '#143628',
        rule: 'rgba(28, 27, 24, 0.15)'
      },
      fontFamily: {
        heading: ['Helvetica Neue', 'Helvetica', 'Arial', 'sans-serif'],
        sans: ['Arial', 'Helvetica', 'sans-serif'],
        mono: ['ui-monospace', 'SFMono-Regular', 'Menlo', 'Consolas', 'monospace']
      },
      maxWidth: { reading: '48rem' },
      letterSpacing: { editorial: '-0.035em' }
    }
  },
  plugins: [require('@tailwindcss/typography')]
};

export default config;
