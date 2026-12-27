/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  poweredByHeader: false,
  trailingSlash: false,
  images: { unoptimized: true },
  async redirects() {
    return [
      { source: '/index.html', destination: '/', permanent: true },
      { source: '/:section/index.html', destination: '/:section', permanent: true },
      { source: '/tactics/walgreens-cash-spend-deals-rules.html', destination: '/tactics/how-to-use-walgreens-cash-on-spend-deals.html', permanent: true },
      { source: '/earn/walmart-cash-vs-ibotta-stacking-rules.html', destination: '/earn/walmart-cash-and-ibotta-together.html', permanent: true }
    ];
  }
};

export default nextConfig;
