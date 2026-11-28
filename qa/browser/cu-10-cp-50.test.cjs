const { test } = require('node:test');
const { dashboard, checkDuration } = require('./soporte.cjs');

test('CP-50 carga el anuncio más reciente entre 20 anuncios publicados', async (t) => {
  const start = performance.now();
  const page = await dashboard(t, 'student');
  await page.getByTitle('Notificaciones').click();
  await page.getByText('Aviso de rendimiento 20', { exact: true }).waitFor();
  await checkDuration(t, 'Dashboard con 20 anuncios publicados', start, 2);
});
