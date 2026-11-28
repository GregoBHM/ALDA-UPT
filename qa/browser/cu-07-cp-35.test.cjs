const assert = require('node:assert/strict');
const { test } = require('node:test');
const { dashboard, recordMeasurement } = require('./soporte.cjs');

const normalizeWords = (text) => (text.match(/[\p{L}\p{N}]+/gu) || []).join(' ');

const prompts = [
  '¿Cómo puedo identificar un error de sintaxis en un programa de suma?',
  '¿Qué diferencia hay entre una variable y su valor?',
  '¿Cómo pruebo mi programa de suma con números negativos?',
  '¿Cómo puedo detectar un nombre de variable mal escrito?',
  '¿Qué debo revisar si tengo un error al leer la entrada?',
  '¿Cómo puedo saber si olvidé convertir un dato a entero?',
  '¿Qué caso de prueba usarías para una suma que incluye cero?',
  '¿Qué significa un error de sangría en Python?',
  '¿Cómo distingo un error de sintaxis de un error lógico?',
  '¿Cómo compruebo que mi resultado coincide con la salida esperada?',
];

test('CP-35 muestra diez respuestas completas del tutor Gemini', {
  skip: !process.env.ALDA_QA_GEMINI_API_KEY && 'Se requiere ALDA_QA_GEMINI_API_KEY para medir Gemini real',
  timeout: 220_000,
}, async (t) => {
  const page = await dashboard(t, 'student', undefined, 'practice');
  await page.getByRole('button', { name: 'Lab Libre', exact: true }).click();
  await page.getByRole('button', { name: /Reto de rendimiento 01/ }).click();
  await page.getByRole('button', { name: 'Asistente', exact: true }).click();
  const input = page.getByPlaceholder('Escribe tu pregunta...');
  const readings = [];

  for (const [offset, prompt] of prompts.entries()) {
    const index = offset + 1;
    await input.fill(prompt);
    const start = performance.now();
    const response = page.waitForResponse((res) =>
      res.request().method() === 'POST' && res.url().endsWith('/api/student/assistant/stream'),
    { timeout: 18_000 });
    await input.press('Enter');
    await (await response).finished();
    // React confirma el fin del streaming al guardar el turno y habilitar el campo.
    const handle = await page.waitForFunction(({ question }) => {
      const user = JSON.parse(sessionStorage.getItem('user'));
      const messages = JSON.parse(localStorage.getItem('alda_chat_' + user.id) || '[]');
      const questionField = document.querySelector('textarea[placeholder="Escribe tu pregunta..."]');
      const [previous, latest] = messages.slice(-2);
      if (previous?.text === question && latest?.sender === 'ai' && questionField && !questionField.disabled) {
        const panel = questionField.closest('form').parentElement.parentElement;
        const visibleText = panel.innerText.replace(/\s+/g, ' ');
        return { reply: latest.text, visibleText };
      }
      return null;
    }, { question: prompt }, { timeout: 18_000 });
    const elapsed = (performance.now() - start) / 1000;
    const { reply, visibleText } = await handle.jsonValue();
    assert.ok(reply && !/\[Error:|En este momento no puedo responder/i.test(reply),
      `Gemini no entregó una respuesta válida en la consulta ${index}`);
    const words = normalizeWords(reply).split(' ').slice(0, 4).join(' ');
    assert.ok(words && normalizeWords(visibleText).includes(words),
      `La respuesta ${index} no aparece en el tutor`);
    const sample = reply.replaceAll(process.env.ALDA_QA_GEMINI_API_KEY, '[redactado]').replace(/\s+/g, ' ').slice(0, 180);
    await recordMeasurement(t, `Gemini · respuesta visible ${index}: ${elapsed.toFixed(3)} s (límite 15 s)\nRespuesta ${index}: ${sample}`);
    readings.push(elapsed);
  }

  const longest = Math.max(...readings);
  assert.ok(longest < 15, `La respuesta más lenta demoró ${longest.toFixed(3)} s`);
});
