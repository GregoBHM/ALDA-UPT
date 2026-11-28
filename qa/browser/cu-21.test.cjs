const assert = require('node:assert/strict');
const { test } = require('node:test');
const { dashboard, userFor } = require('./soporte.cjs');

test('CP-102 CP-107 actualiza el rol y el estado desde Gestión de Usuarios', async (t) => {
  const student = userFor('student');
  const page = await dashboard(t, 'admin', (path, request) => {
    if (path === '/api/admin/users') return [student];
    if (path === `/api/admin/users/${student.id}/role`) {
      assert.equal(request.method(), 'PUT');
      student.role = request.postDataJSON().role;
      return student;
    }
    if (path === `/api/admin/users/${student.id}/status`) {
      assert.equal(request.method(), 'PUT');
      student.is_active = request.postDataJSON().is_active;
      return student;
    }
  });
  await page.getByRole('button', { name: 'Gestión de Usuarios', exact: true }).click();
  const row = page.getByRole('row').filter({ hasText: student.email });
  const changeRole = page.waitForRequest((request) => request.url().endsWith('/role'));
  await row.getByRole('combobox').selectOption('teacher');
  assert.deepEqual((await changeRole).postDataJSON(), { role: 'teacher' });
  await page.getByText('Rol actualizado', { exact: true }).waitFor();
  await row.getByRole('button', { name: 'Activo', exact: true }).click();
  await row.getByRole('button', { name: 'Suspendido' }).waitFor();
  await row.getByRole('button', { name: 'Suspendido' }).click();
  await row.getByRole('button', { name: 'Activo', exact: true }).waitFor();
});
