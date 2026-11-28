const { test } = require('node:test');
const { dashboard } = require('./soporte.cjs');

test('CP-17 CP-19 muestra el catálogo, progreso y filtro por dificultad', async (t) => {
  const labs = [
    { id: 'lab-1', title: 'Sumar dos números', difficulty: 'easy', description: 'Reto QA', test_cases: [] },
    { id: 'lab-2', title: 'Ordenar números', difficulty: 'hard', description: 'Reto QA', test_cases: [] },
  ];
  const page = await dashboard(t, 'student', (path) => {
    if (path === '/api/student/labs') return labs;
    if (path.startsWith('/api/student/progress/')) {
      return { recent_activity: [{ laboratory_id: 'lab-1', is_passed: true }] };
    }
  });
  await page.getByRole('button', { name: 'Catálogo de Retos' }).click();
  const easy = page.getByRole('heading', { name: labs[0].title });
  const hard = page.getByRole('heading', { name: labs[1].title });
  await easy.waitFor();
  await hard.waitFor();
  await page.getByText(/Completado$/).waitFor();
  await page.getByRole('combobox').selectOption('hard');
  await easy.waitFor({ state: 'hidden' });
  await hard.waitFor();
});
