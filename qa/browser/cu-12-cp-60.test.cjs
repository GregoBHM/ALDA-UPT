const { test } = require('node:test');
const { dashboard, checkDuration } = require('./soporte.cjs');

test('CP-60 muestra patrones de error con 500 intentos fallidos en la base', async (t) => {
  const page = await dashboard(t, 'teacher');
  const tab = page.getByRole('button', { name: 'Analítica de Errores', exact: true });
  await tab.waitFor();
  const start = performance.now();
  await tab.click();
  await page.getByText('Análisis de 200 intentos recientes de los estudiantes.').waitFor();
  await page.getByText(/error(es)? de sintaxis/i).first().waitFor();
  await checkDuration(t, 'Analítica con 500 intentos fallidos almacenados', start, 5);
});
