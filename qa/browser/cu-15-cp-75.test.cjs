const { test } = require('node:test');
const { dashboard, checkDuration } = require('./soporte.cjs');

test('CP-75 publica el anuncio por API y lo muestra al docente', async (t) => {
  const page = await dashboard(t, 'teacher', undefined, 'teacher/announcements');
  const title = 'Aviso nuevo CP-75';
  await page.getByPlaceholder('Título de la notificación').fill(title);
  await page.getByPlaceholder('Escribe el mensaje para los estudiantes...').fill('Confirmación con persistencia real.');
  const start = performance.now();
  const posted = page.waitForResponse((response) =>
    response.request().method() === 'POST' && response.url().endsWith('/api/teacher/announcements') && response.ok());
  await page.getByRole('button', { name: 'Publicar' }).click();
  await posted;
  await page.getByText(title, { exact: true }).waitFor();
  await checkDuration(t, 'Publicación y confirmación del anuncio', start, 2);
});
