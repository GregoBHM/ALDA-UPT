const { test } = require('node:test');
const { dashboard, checkDuration } = require('./soporte.cjs');

test('CP-55 carga las métricas docentes con 30 estudiantes y 50 retos', async (t) => {
  const start = performance.now();
  const page = await dashboard(t, 'teacher');
  await page.getByRole('heading', { name: 'Panel Docente' }).waitFor();
  await page.getByText('30', { exact: true }).waitFor();
  await page.getByText('50', { exact: true }).waitFor();
  await checkDuration(t, 'Panel docente con 30 estudiantes y 50 retos', start, 4);
});
