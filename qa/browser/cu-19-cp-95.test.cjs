const assert = require('node:assert/strict');
const { open } = require('node:fs/promises');
const { test } = require('node:test');
const { dashboard, checkDuration } = require('./soporte.cjs');

test('CP-95 exporta Excel y genera el PDF con 30 estudiantes y 10 retos', async (t) => {
  const page = await dashboard(t, 'teacher', undefined, 'teacher/reports');
  const excelButton = page.getByRole('button', { name: /Descargar Excel/ });
  await excelButton.waitFor();
  const start = performance.now();

  const excel = page.waitForEvent('download');
  await excelButton.click();
  const download = await excel;
  assert.match(download.suggestedFilename(), /^ALDA_Reporte_.*\.xlsx$/);
  const handle = await open(await download.path());
  try {
    const signature = Buffer.alloc(4);
    await handle.read(signature, 0, signature.length, 0);
    assert.deepEqual(signature, Buffer.from([0x50, 0x4b, 0x03, 0x04]));
  } finally {
    await handle.close();
  }

  const popup = page.waitForEvent('popup');
  await page.getByRole('button', { name: /Descargar PDF/ }).click();
  const printView = await popup;
  await printView.getByRole('heading', { name: /Reporte Académico ALDA/ }).waitFor();
  assert.equal(await printView.locator('tbody tr').count(), 10);
  const pdf = await printView.pdf({ printBackground: true });
  assert.equal(pdf.subarray(0, 5).toString(), '%PDF-');

  await checkDuration(t, 'Descarga de Excel y generación de PDF', start, 10);
});
