const { test } = require('node:test');
const { dashboard } = require('./soporte.cjs');

test('CP-12 CP-42 muestra métricas e historial en el panel del estudiante', async (t) => {
  const page = await dashboard(t, 'student', (path) => {
    if (path.startsWith('/api/student/progress/')) {
      return {
        total_attempts: 1, independent_attempts: 1, attempts_with_ai: 0, solved_count: 1, total_labs: 2,
        recent_activity: [
          { id: 'attempt-1', laboratory_id: 'lab-1', lab_title: 'Sumar dos números',
            attempt_number: 1, is_passed: true, date: '2026-01-01T10:00:00Z' },
        ],
      };
    }
  });
  await page.getByRole('button', { name: 'Mis Avances', exact: true }).click();
  await page.getByRole('heading', { name: 'Mis Avances' }).waitFor();
  await page.getByText('1 / 2', { exact: true }).waitFor();
  await page.getByText('Sumar dos números', { exact: true }).waitFor();
});
