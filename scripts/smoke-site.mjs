import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const port = Number(process.env.SMOKE_PORT || 3167);
const base = `http://127.0.0.1:${port}`;
const server = spawn(process.execPath, [
  path.join(root, 'node_modules', 'next', 'dist', 'bin', 'next'),
  'start', '--hostname', '127.0.0.1', '--port', String(port),
], { cwd: root, env: { ...process.env, NODE_ENV: 'production' }, stdio: ['ignore', 'pipe', 'pipe'] });

let serverOutput = '';
server.stdout.on('data', (chunk) => { serverOutput += chunk.toString(); });
server.stderr.on('data', (chunk) => { serverOutput += chunk.toString(); });

async function get(pathname, options = {}) {
  return fetch(`${base}${pathname}`, { redirect: 'manual', ...options });
}

async function waitForReady() {
  for (let attempt = 0; attempt < 60; attempt += 1) {
    if (server.exitCode !== null) throw new Error(`Production server exited early.\n${serverOutput}`);
    try {
      const response = await get('/');
      if (response.status === 200) return;
    } catch { /* server is still booting */ }
    await new Promise((resolve) => setTimeout(resolve, 500));
  }
  throw new Error(`Production server did not become ready.\n${serverOutput}`);
}

try {
  await waitForReady();

  const routes = [
    '/',
    '/tools/grocery-unit-price-calculator.html',
    '/tools/grocery-rebate-and-savings-ledger.html',
    '/tools/emergency-food-water-calculator.html',
    '/about.html',
    '/blog',
    '/credit',
  ];
  for (const pathname of routes) {
    const response = await get(pathname);
    assert.equal(response.status, 200, `${pathname} should return HTTP 200`);
  }

  // Legacy section-index URLs permanently redirect to the canonical section
  // (next.config.mjs `/:section/index.html` + app/[section]/index.html/page.tsx),
  // so they must 308 rather than serve duplicate content.
  for (const [pathname, destination] of [
    ['/blog/index.html', '/blog'],
    ['/credit/index.html', '/credit'],
  ]) {
    const response = await get(pathname);
    assert.equal(response.status, 308, `${pathname} should permanently redirect to ${destination}`);
    assert.ok((response.headers.get('location') || '').endsWith(destination), `${pathname} should redirect to ${destination}`);
  }

  const robots = await get('/robots.txt');
  assert.equal(robots.status, 200, '/robots.txt should return HTTP 200');
  assert.match(await robots.text(), /Sitemap:/i, 'robots.txt should declare the sitemap');

  const sitemap = await get('/sitemap.xml');
  assert.equal(sitemap.status, 200, '/sitemap.xml should return HTTP 200');
  assert.match(await sitemap.text(), /https:\/\/www\.savingstactic\.com/, 'sitemap should contain canonical site URLs');

  const og = await get('/opengraph-image');
  assert.equal(og.status, 200, 'Open Graph image route should return HTTP 200');
  assert.match(og.headers.get('content-type') || '', /image\//i, 'Open Graph route should return an image');

  const worker = await get('/sw.js');
  assert.equal(worker.status, 200, '/sw.js should return HTTP 200');
  assert.match(await worker.text(), /savingstactic-v6/, 'service worker should expose the current cache version');

  for (const pathname of [
    '/index.html',
    '/tactics/walgreens-cash-spend-deals-rules.html',
    '/earn/walmart-cash-vs-ibotta-stacking-rules.html',
  ]) {
    const response = await get(pathname);
    assert.equal(response.status, 308, `${pathname} should preserve its permanent legacy redirect`);
    assert.ok(response.headers.get('location'), `${pathname} should include a redirect destination`);
  }

  console.log(`check:smoke passed: ${routes.length} content routes, 2 section-index redirects, robots, sitemap, Open Graph image, service worker, and 3 legacy redirects.`);
} finally {
  server.kill('SIGTERM');
  await new Promise((resolve) => {
    if (server.exitCode !== null) return resolve();
    const timer = setTimeout(resolve, 3000);
    server.once('exit', () => { clearTimeout(timer); resolve(); });
  });
}
