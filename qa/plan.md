# Plan de pruebas de ALDA-UPT

| Etapa | Entrega | Comprobación |
| --- | --- | --- |
| 1. Separar el código por CU y CP | Archivos `backend/tests/cu_XX/test_cpNN.py` y `qa/browser/cu-XX-cp-NN.test.cjs`. Las parametrizaciones de permisos con varios CP usan módulos comunes. | El reporte conserva los IDs de las variantes y los enlaces abren los nuevos archivos. |
| 2. Presentar cada CU en el commit | El workflow general ejecuta pytest y Chromium una vez. Los 24 checks CU leen sus resultados JUnit y muestran su evidencia en **Details**. | Un check reproduce los resultados del CU, falla ante una verificación inesperadamente fallida y muestra los casos manuales, pendientes o con fallo esperado. |
| 3. Mantener ejecución individual | Los 24 workflows de Actions permiten seleccionar un CP o ejecutar el CU completo. | Los logs muestran Unitarias, Funcionales, Aceptación, Integración y No funcionales. |
| 4. Completar las pruebas pendientes | Incorporar primero pruebas sobre funciones existentes, después las que requieren servicios reales y las que dependen de ajustar el código o el catálogo. | Cada caso requiere resultados reales que correspondan a su objetivo y al entorno documentado. |

## Alcance de los resultados

- **PASSED.** La verificación ejecutada cumplió sus aserciones. Un CP puede tener cobertura parcial.
- **FAILED.** Al menos una verificación falló de forma inesperada.
- **XFAIL.** Se observó un fallo que la prueba declara como esperado.
- **SKIPPED.** La verificación fue omitida.
- **Manual / Pendiente.** La ejecución no contiene evidencia automática para el caso.

Los checks de CU validan el resultado de la suite para cada CU. Un check verde indica que el job pudo leer la evidencia y no encontró fallos inesperados en ese CU. El detalle informa los casos manuales, pendientes y con fallo esperado. Los jobs de suite y publicación del visor también pueden aparecer en el menú del commit.

## Trabajo pendiente por dependencia

| Grupo | Casos | Evidencia necesaria |
| --- | --- | --- |
| Funciones existentes | CP-10, CP-15, CP-20, CP-24, CP-25, CP-45, CP-50, CP-55, CP-60, CP-75, CP-95 y CP-100 | Datos de prueba representativos y, cuando corresponda, medición del flujo completo en navegador o Docker. |
| Servicios reales de QA | CP-05, CP-35, CP-84, CP-85, CP-89 y CP-90 | Entorno de prueba con Google OAuth, proveedor de IA o ChromaDB, según el caso. |
| Diferencias entre código y catálogo | CP-16, CP-39, CP-41, CP-44, CP-96 y CP-99 | Alinear qué comportamiento se exige y comprobarlo con una prueba reproducible. |

[Catálogo de los 120 casos por CU](organizacion.md).
