# Pruebas de ALDA-UPT

Los [24 workflows por caso de uso](organizacion.md) aparecen en **Actions** con los nombres CU-01 a CU-24. Cada uno ejecuta sus verificaciones de pytest y Chromium y prepara un artefacto con el visor, los resultados JUnit, el CSV individual y los logs.

## Ejecutar un caso de uso o una prueba

1. Abre **Actions** y selecciona el workflow del CU.
2. Pulsa **Run workflow**. Deja el campo vacío para ejecutar el CU completo o escribe el código de un CP de ese CU, por ejemplo `CP-101` en **CU-21**.
3. Abre la ejecución. En **Jobs** elige **Unitarias**, **Funcionales**, **Aceptación**, **Integración** o **No funcionales**. Busca el paso **Mostrar resultado de cada prueba** para leer cada CP, nombre, comprobación, estado y duración. **Summary** reúne los resultados de los cinco jobs.

Las pruebas de backend se organizan en `backend/tests/cu_XX/test_cpNN.py` y las de navegador en `qa/browser/cu-XX-cp-NN.test.cjs`. Los escenarios compartidos se ejecutan en los CU correspondientes a sus códigos CP. Los tests parametrizados de permisos se mantienen en módulos comunes con IDs de CP por variante.

## Revisar los checks de un commit

La **Suite general ALDA-UPT** ejecuta pytest y Chromium una sola vez por push a `main` o pull request. Al finalizar un push a `main`, cada workflow de CU lee el artefacto JUnit de esa ejecución y muestra sus propios resultados. Si ejecutas un CU o CP manualmente, su workflow genera su propia evidencia.

En **Code**, pulsa el estado junto al commit de `main` y elige **Details** junto a la categoría del CU que te interesa. El menú muestra un check por job y antepone el nombre del workflow. También puedes entrar en la ejecución completa desde **Actions**. Un job verde confirma que emitió el reporte sin fallos inesperados. Lee el estado de cada prueba para identificar casos omitidos, manuales o pendientes.

## Visor para la sustentación

En una ejecución de GitHub Actions, descarga el artefacto `resultados-pruebas-alda`, extrae el ZIP y abre `index.html`. Selecciona un CU y pulsa un CP de la lista para ver su estado, la duración y qué comprueba cada variante. El enlace incorpora ambos IDs para regresar a la misma selección. En las pruebas de Chromium, las trazas ZIP están en `trazas/` dentro del mismo artefacto. Puedes abrir una con `npx playwright show-trace <archivo.zip>` desde `frontend`.

El mismo workflow publica el visor cuando GitHub Pages está configurado con **Settings → Pages → Source → GitHub Actions** y se ejecuta la suite general a raíz de un push a `main`. La página muestra resultados, tiempos y enlaces. Los logs completos y las trazas quedan en el artefacto de Actions.

## Agregar una prueba

En pytest, escribe el ID en el nombre del test como `test_cp61_...`. En navegador, incluye `CP-61` en el título. Si una prueba verifica requisitos de dos casos, incluye ambos IDs. El resumen lee los resultados JUnit y asigna cada comprobación a su CU. Los archivos de pruebas pueden organizarse por módulo o CU dentro de sus suites. La ejecución se comparte en `alda-qa.yml` y el reporte por tipo en la acción `resultado-cu`.

## Entornos

- **Backend.** Pytest prueba servicios y endpoints. GitHub Actions levanta PostgreSQL y cada prueba que necesita persistencia usa un esquema temporal. Localmente se usa un archivo SQLite temporal por prueba si falta `ALDA_TEST_DATABASE_URL`. El compilador de pruebas usa `gcc:12` para C++ y `python:3.10-alpine` para CP-25. Descarga las imágenes antes de ejecutar pytest para excluir la descarga de la medición. OAuth y el proveedor del tutor se simulan en los escenarios correspondientes.
- **Navegador.** Playwright usa Chromium con el frontend compilado. Las pruebas de rendimiento consultan la API real con datos temporales. Las pruebas de interfaz previas interceptan HTTP y usan datos simulados. Cada verificación indica su alcance.
- **Fallos esperados.** CP-46, CP-63 y CP-111 reproducen validaciones ausentes. Pytest registra el fallo esperado y obliga a actualizar el test si empieza a aprobar. El resumen conserva ese estado.
- **Pendientes.** El resumen cuenta los casos previstos sin resultados de CI y enlaza al índice. Las pruebas con el proveedor real del tutor, la aceptación pedagógica y los tiempos del sistema requieren evidencia del entorno correspondiente. El [procedimiento CU-07](cu07/README.md) describe cómo medir esos escenarios.

## Ejecutar localmente

Usa Python 3.12 y Node.js 24. Desde la raíz del repositorio, ejecuta el backend en una terminal.

```bash
mkdir -p qa-resultados
cd backend
python -m pip install -r requirements.txt pytest==9.2.0 httpx==0.28.1
python -m pytest -v -ra -o junit_logging=out-err --junitxml=../qa-resultados/backend.xml
```

En otra terminal, desde la raíz, compila el frontend y déjalo en ejecución.

```bash
cd frontend
npm ci
VITE_API_URL=http://127.0.0.1:4173 npm run build
npx playwright install chromium
cd ..
export ALDA_BROWSER_ACCOUNTS="$(mktemp -d)/accounts.json"
python qa/browser/servidor.py
```

Con el servidor abierto, ejecuta desde la raíz con la misma variable `ALDA_BROWSER_ACCOUNTS` y el mismo entorno de Python que usaste para pytest.

```bash
ALDA_MEASUREMENT_DIR="$PWD/qa-resultados/mediciones" \
  NODE_PATH="$PWD/frontend/node_modules" node --test --test-concurrency=2 \
  --test-reporter=spec --test-reporter-destination=stdout \
  --test-reporter=junit --test-reporter-destination=qa-resultados/browser.xml \
  qa/browser/*.test.cjs
python qa/report.py qa-resultados/backend.xml qa-resultados/browser.xml qa-resultados
```
