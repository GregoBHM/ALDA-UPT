const assert = require('node:assert/strict');
const { test } = require('node:test');
const { dashboard } = require('./soporte.cjs');

test('CP-47 CP-72 publica un aviso y lo muestra al estudiante', async (t) => {
  const announcements = [];
  const page = await dashboard(t, 'teacher', (path, request) => {
    if (path !== '/api/teacher/announcements') return;
    if (request.method() === 'GET') return announcements;
    assert.equal(request.method(), 'POST');
    const created = { id: 'qa-ann-1', ...request.postDataJSON() };
    announcements.push(created);
    return created;
  });
  await page.getByRole('navigation').getByRole('button', { name: 'Notificaciones' }).click();
  await page.getByPlaceholder('Título de la notificación').fill('Aviso de laboratorio');
  await page.getByPlaceholder('Escribe el mensaje para los estudiantes...').fill('Traer ejercicios de práctica.');
  const sent = page.waitForRequest((request) =>
    request.method() === 'POST' && request.url().endsWith('/api/teacher/announcements'));
  await page.getByRole('button', { name: 'Publicar' }).click();
  assert.deepEqual((await sent).postDataJSON(), {
    title: 'Aviso de laboratorio', content: 'Traer ejercicios de práctica.',
  });
  await page.getByText('Aviso de laboratorio', { exact: true }).waitFor();

  const student = await dashboard(t, 'student', (path) => {
    if (path === '/api/student/announcements') return announcements;
  });
  await student.getByTitle('Notificaciones').click();
  await student.getByText('Aviso de laboratorio', { exact: true }).waitFor();
  await student.getByText('Traer ejercicios de práctica.', { exact: true }).waitFor();
});
