# Plan de pruebas de ALDA-UPT

| Etapa | Entrega | Comprobación |
| --- | --- | --- |
| 1. Separar el código por CU y CP | Archivos `backend/tests/cu_XX/test_cpNN.py` y `qa/browser/cu-XX-cp-NN.test.cjs`. Las parametrizaciones de permisos con varios CP usan módulos comunes. | El reporte conserva los IDs de las variantes y los enlaces abren los nuevos archivos. |
| 2. Presentar cada CU en el commit | El workflow general ejecuta pytest y Chromium una vez. Los 24 workflows CU leen sus resultados JUnit y publican un check por tipo de prueba. | Un check reproduce los resultados del CU, falla ante una verificación inesperadamente fallida y muestra los casos manuales, pendientes o con fallo esperado. |
| 3. Mantener ejecución individual | Los 24 workflows de Actions permiten seleccionar un CP o ejecutar el CU completo. | Jobs muestra Unitarias, Funcionales, Aceptación, Integración y No funcionales. |
| 4. Completar las pruebas pendientes | Incorporar primero pruebas sobre funciones existentes, después las que requieren servicios reales y las que dependen de ajustar el código o el catálogo. | Cada caso requiere resultados reales que correspondan a su objetivo y al entorno documentado. |

## Alcance de los resultados

- **PASSED.** La verificación ejecutada cumplió sus aserciones. Un CP puede tener cobertura parcial.
- **FAILED.** Al menos una verificación falló de forma inesperada.
- **XFAIL.** Se observó un fallo que la prueba declara como esperado.
- **SKIPPED.** La verificación fue omitida.
- **Manual / Pendiente.** La ejecución no contiene evidencia automática para el caso.

Los checks de cada CU muestran la evidencia de una categoría de pruebas. Un check verde indica que el job pudo leer la evidencia y no encontró fallos inesperados en esa categoría. El detalle informa los casos manuales, pendientes y con fallo esperado. Los jobs de suite y publicación del visor también pueden aparecer en el menú del commit.

## Mediciones automatizadas incorporadas

| CP | Muestra y criterio | Entorno |
| --- | --- | --- |
| CP-10 | 50 verificaciones simultáneas con máximo inferior a 200 ms, 25 dominios válidos y 25 externos | Servicio de validación y base de datos; Google OAuth queda fuera del recorrido medido. |
| CP-25 | 30 términos de Fibonacci correctos en menos de 5 s | WebSocket y contenedor Python con imagen precargada. |
| CP-35 | 10 respuestas completas en menos de 15 s cada una | Chromium, API y Gemini con clave QA, desde el envío de la pregunta hasta el texto visible. |
| CP-15 | Panel completo y 200 intentos en menos de 3 s | Chromium y API real. |
| CP-20 | Los 50 retos en menos de 2 s | Chromium y API real. |
| CP-45 | Diez filas recientes con 200 intentos del mismo reto en menos de 3 s | Chromium y API real. |
| CP-50 | Anuncio reciente visible con 20 publicados en menos de 2 s | Chromium y API real. |
| CP-55 | Métricas correctas de 30 estudiantes y 50 retos en menos de 4 s | Chromium y API real. |
| CP-60 | Patrón de sintaxis visible en menos de 5 s con 500 fallos en la base | Chromium y API real. La aplicación analiza los 200 intentos más recientes. |
| CP-75 | Confirmación de la API y anuncio visible en menos de 2 s | Chromium y API real. |
| CP-95 | Excel descargado y PDF generado en menos de 10 s | API real y Chromium, con 30 estudiantes y 10 retos con actividad. El PDF se guarda desde la vista de impresión en Chromium. |
| CP-90 | Eliminación del documento y sus fragmentos en menos de 5 s | API y ChromaDB local con vectores sintéticos y otro documento de control. |

## Trabajo pendiente por dependencia

| Grupo | Casos | Evidencia necesaria |
| --- | --- | --- |
| Estado de servicios | CP-100 | El panel consulta una ruta GET del tutor que solo acepta POST y no consulta ChromaDB. El escenario completo requiere un chequeo real de ambos servicios. |
| Servicios reales de QA | CP-05, CP-35 (requiere clave QA para ejecutarse), CP-84, CP-85 y CP-89 | Entorno de prueba con Google OAuth, proveedor de IA o ChromaDB, según el caso. |
| Diferencias entre código y catálogo | CP-16, CP-39, CP-41, CP-44, CP-96 y CP-99 | Alinear qué comportamiento se exige y comprobarlo con una prueba reproducible. |

[Catálogo de los 120 casos por CU](organizacion.md).
