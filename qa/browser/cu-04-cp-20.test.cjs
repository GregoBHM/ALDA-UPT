const assert = require('node:assert/strict');
const { test } = require('node:test');
const { dashboard, checkDuration } = require('./soporte.cjs');

test('CP-20 presenta 50 retos publicados en el catálogo', async (t) => {
  const page = await dashboard(t, 'student');
  const tab = page.getByRole('button', { name: 'Catálogo de Retos', exact: true });
  await tab.waitFor();
  const start = performance.now();
  await tab.click();
  await page.getByRole('heading', { name: 'Reto de rendimiento 50' }).waitFor();
  assert.equal(await page.getByRole('heading', { name: /^Reto de rendimiento / }).count(), 50);
  await checkDuration(t, 'Catálogo con 50 retos', start, 2);
});
