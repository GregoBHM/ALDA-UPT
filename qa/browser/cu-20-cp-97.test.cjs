const { test } = require('node:test');
const { dashboard } = require('./soporte.cjs');

test('CP-97 muestra el estado y actualiza el conteo desde el panel', async (t) => {
  let assistantOnline = false;
  const page = await dashboard(t, 'admin', (path) => {
    if (path === '/docs') return {};
    if (path === '/api/admin/users') return [];
    if (path === '/api/student/assistant') return assistantOnline ? {} : new Error('Servicio sin conexión');
  });
  await page.getByRole('button', { name: 'Estado del Sistema', exact: true }).click();
  await page.getByRole('heading', { name: 'Estado del Sistema' }).waitFor();
  await page.getByText('2 / 3', { exact: true }).waitFor();
  await page.getByText('Offline', { exact: true }).waitFor();
  assistantOnline = true;
  await page.getByRole('button', { name: 'Verificar', exact: true }).click();
  await page.getByText('3 / 3', { exact: true }).waitFor();
  await page.getByText('Offline', { exact: true }).waitFor({ state: 'hidden' });
});
