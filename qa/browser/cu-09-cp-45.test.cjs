const assert = require('node:assert/strict');
const { test } = require('node:test');
const { dashboard, checkDuration } = require('./soporte.cjs');

test('CP-45 carga el historial reciente con 200 intentos en un reto', async (t) => {
  const page = await dashboard(t, 'student');
  const tab = page.getByRole('button', { name: 'Mis Avances', exact: true });
  await tab.waitFor();
  const start = performance.now();
  await tab.click();
  await page.getByText('Intento #200', { exact: true }).waitFor();
  assert.equal(await page.getByText('Reto de rendimiento 01', { exact: true }).count(), 10);
  await checkDuration(t, 'Historial reciente con 200 intentos en un reto', start, 3);
});
