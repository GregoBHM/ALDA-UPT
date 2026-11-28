const { test } = require('node:test');
const { dashboard, checkDuration } = require('./soporte.cjs');

test('CP-15 carga Mis Avances con 200 intentos persistidos', async (t) => {
  const page = await dashboard(t, 'student');
  const tab = page.getByRole('button', { name: 'Mis Avances', exact: true });
  await tab.waitFor();
  const start = performance.now();
  await tab.click();
  await page.getByText('200', { exact: true }).first().waitFor();
  await page.getByRole('heading', { name: 'Historial de Intentos' }).waitFor();
  await checkDuration(t, 'Mis Avances con 200 intentos', start, 3);
});
