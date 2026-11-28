const assert = require('node:assert/strict');
const { once } = require('node:events');
const { spawnSync } = require('node:child_process');
const { test } = require('node:test');
const { dashboard } = require('./soporte.cjs');

test('CP-24 conecta el código ejecutado en el editor con el evaluador real', {
  skip: spawnSync('docker', ['image', 'inspect', 'python:3.10-alpine'], { stdio: 'ignore' }).status !== 0
    && 'Requiere Docker con la imagen python:3.10-alpine.',
  timeout: 25_000,
}, async (t) => {
  const page = await dashboard(t, 'student_editor', undefined, 'practice');
  const labs = page.getByRole('button', { name: 'Lab Libre', exact: true });
  await labs.click();
  await page.getByRole('button', { name: /Reto de rendimiento 01/ }).click();
  await page.getByRole('combobox').filter({ has: page.getByRole('option', { name: 'Python' }) }).selectOption('python');

  const frames = [];
  const closed = page.waitForEvent('websocket', {
    predicate: (ws) => ws.url().endsWith('/api/student/ws/compile'),
  }).then((ws) => {
    ws.on('framesent', ({ payload }) => frames.push(JSON.parse(payload)));
    ws.on('framereceived', ({ payload }) => frames.push(JSON.parse(payload)));
    return once(ws, 'close', { signal: AbortSignal.timeout(12_000) });
  });
  await page.getByRole('button', { name: 'Ejecutar', exact: true }).click();
  await closed;
  const [submitted] = frames.filter((frame) => frame.code);
  assert.ok(submitted?.code.includes('print("Hola Mundo")'));
  assert.equal(submitted.language, 'python');
  assert.ok(frames.some((frame) => frame.type === 'stdout' && frame.text.includes('Hola Mundo')));

  const result = page.waitForResponse((response) =>
    response.request().method() === 'POST' && response.url().endsWith('/api/student/run-tests'));
  await page.getByRole('button', { name: 'Evaluar Reto' }).click();
  const evaluated = await result;
  assert.deepEqual(evaluated.request().postDataJSON(), submitted);
  assert.equal(evaluated.status(), 200);
  assert.equal((await evaluated.json()).all_passed, true);
  await page.getByText('1/1 casos · 100% de éxito').waitFor();
});
