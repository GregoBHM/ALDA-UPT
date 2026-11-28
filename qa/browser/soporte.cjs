const { mkdir, readFile, appendFile } = require('node:fs/promises');
const assert = require('node:assert/strict');
const { join } = require('node:path');
const { before, after } = require('node:test');
const { chromium } = require('playwright');

const baseUrl = process.env.ALDA_BROWSER_URL || 'http://127.0.0.1:4173';
const userFor = (role) => ({
  id: `qa-${role}`, email: `${role}@example.test`, name: `Cuenta QA ${role}`, role, is_active: true,
});
const traceDir = process.env.ALDA_TRACE_DIR;
let browser;
let traceNumber = 0;

before(async () => {
  browser = await chromium.launch({ executablePath: process.env.ALDA_CHROMIUM_PATH });
});
after(async () => browser?.close());

async function dashboard(t, role, handleApi, initialTab) {
  const context = await browser.newContext({ baseURL: baseUrl });
  let traceStarted = false;
  t.after(async () => {
    try {
      if (traceStarted) {
        const safeTitle = t.name.normalize('NFD').replace(/[^a-zA-Z0-9 -]/g, '').replace(/ +/g, '-');
        await context.tracing.stop({ path: join(traceDir, safeTitle + '-' + ++traceNumber + '.zip') });
      }
    } finally {
      await context.close();
    }
  });
  if (traceDir && handleApi) {
    await mkdir(traceDir, { recursive: true });
    await context.tracing.start({ screenshots: true, snapshots: true });
    traceStarted = true;
  }
  let user = userFor(role);
  if (!handleApi) {
    const accounts = JSON.parse(await readFile(process.env.ALDA_BROWSER_ACCOUNTS, 'utf8'));
    const { cookie, ...profile } = accounts[role];
    user = profile;
    await context.addCookies([{ ...cookie, url: baseUrl, httpOnly: true }]);
  }
  await context.addInitScript(({ account, tab }) => {
    sessionStorage.setItem('user', JSON.stringify(account));
    if (tab) sessionStorage.setItem('alda_active_tab', tab);
  }, { account: user, tab: initialTab });
  await context.route('**/*', async (route) => {
    const request = route.request();
    const url = new URL(request.url());
    if (url.origin !== new URL(baseUrl).origin) return route.abort();
    if (!handleApi) return route.continue();
    if (!url.pathname.startsWith('/api/') && url.pathname !== '/docs') return route.continue();
    if (url.pathname === '/api/auth/me') return route.fulfill({ json: user });
    const result = await handleApi(url.pathname, request);
    if (result instanceof Error) return route.abort();
    if (result !== undefined) return route.fulfill({ json: result });
    if (url.pathname === '/api/student/announcements') return route.fulfill({ json: [] });
    return route.fulfill({ status: 404, json: { detail: 'Ruta ausente de los datos de prueba' } });
  });
  const page = await context.newPage();
  page.setDefaultTimeout(7000);
  await page.goto('/dashboard');
  return page;
}

async function recordMeasurement(t, measurement) {
  console.log(measurement);
  const dir = process.env.ALDA_MEASUREMENT_DIR;
  if (dir) {
    await mkdir(dir, { recursive: true });
    const id = t.name.split(' ', 1)[0];
    await appendFile(join(dir, id + '.txt'), measurement + '\n');
  }
}

async function checkDuration(t, name, start, limit) {
  const seconds = (performance.now() - start) / 1000;
  await recordMeasurement(t, `${name}: ${seconds.toFixed(3)} s (límite ${limit} s)`);
  assert.ok(seconds < limit, `${seconds.toFixed(3)} s supera el límite de ${limit} s`);
}

module.exports = { dashboard, userFor, checkDuration, recordMeasurement };
