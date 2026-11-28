# Catálogo y workflows por caso de uso

Los estados de referencia provienen de la [ejecución de main](https://github.com/GregoBHM/ALDA-UPT/actions/runs/46170637776). Cada nuevo resultado se consulta en Actions o en el [visor general](https://gregobhm.github.io/ALDA-UPT/).

Los casos previstos sin ejecución indican si falta implementar una prueba en CI, disponer de servicios reales en QA o resolver una diferencia con el código o el catálogo. Las verificaciones compartidas se asocian por sus CP y pueden aparecer en más de un workflow.

| CU | Workflow | CP incluidos en el catálogo |
| --- | --- | --- |
| [CU-01](#cu-01) | [Iniciar sesión con cuenta Google](../.github/workflows/cu-01.yml) | CP-01, CP-02, CP-03, CP-04, CP-05 |
| [CU-02](#cu-02) | [Validar acceso por dominio institucional](../.github/workflows/cu-02.yml) | CP-06, CP-07, CP-08, CP-09, CP-10 |
| [CU-03](#cu-03) | [Consultar panel de progreso personal](../.github/workflows/cu-03.yml) | CP-11, CP-12, CP-13, CP-14, CP-15 |
| [CU-04](#cu-04) | [Explorar catálogo de retos disponibles](../.github/workflows/cu-04.yml) | CP-16, CP-17, CP-18, CP-19, CP-20 |
| [CU-05](#cu-05) | [Escribir y ejecutar código en el editor](../.github/workflows/cu-05.yml) | CP-21, CP-22, CP-23, CP-24, CP-25 |
| [CU-06](#cu-06) | [Evaluar código con casos de prueba](../.github/workflows/cu-06.yml) | CP-26, CP-27, CP-28, CP-29, CP-30 |
| [CU-07](#cu-07) | [Solicitar guía al tutor inteligente](../.github/workflows/cu-07.yml) | CP-31, CP-32, CP-33, CP-34, CP-35 |
| [CU-08](#cu-08) | [Calificar respuesta del tutor de IA](../.github/workflows/cu-08.yml) | CP-36, CP-37, CP-38, CP-39, CP-40 |
| [CU-09](#cu-09) | [Consultar historial de intentos](../.github/workflows/cu-09.yml) | CP-41, CP-42, CP-43, CP-44, CP-45 |
| [CU-10](#cu-10) | [Visualizar anuncios del docente](../.github/workflows/cu-10.yml) | CP-46, CP-47, CP-48, CP-49, CP-50 |
| [CU-11](#cu-11) | [Consultar panel de estadísticas de clase](../.github/workflows/cu-11.yml) | CP-51, CP-52, CP-53, CP-54, CP-55 |
| [CU-12](#cu-12) | [Revisar análisis de errores frecuentes](../.github/workflows/cu-12.yml) | CP-56, CP-57, CP-58, CP-59, CP-60 |
| [CU-13](#cu-13) | [Crear laboratorio con casos de prueba](../.github/workflows/cu-13.yml) | CP-61, CP-62, CP-63, CP-64, CP-65 |
| [CU-14](#cu-14) | [Eliminar laboratorio propio](../.github/workflows/cu-14.yml) | CP-66, CP-67, CP-68, CP-69, CP-70 |
| [CU-15](#cu-15) | [Publicar anuncio académico](../.github/workflows/cu-15.yml) | CP-71, CP-72, CP-73, CP-74, CP-75 |
| [CU-16](#cu-16) | [Eliminar anuncio propio](../.github/workflows/cu-16.yml) | CP-76, CP-77, CP-78, CP-79, CP-80 |
| [CU-17](#cu-17) | [Cargar material pedagógico para la IA](../.github/workflows/cu-17.yml) | CP-81, CP-82, CP-83, CP-84, CP-85 |
| [CU-18](#cu-18) | [Eliminar material de la base de conocimiento](../.github/workflows/cu-18.yml) | CP-86, CP-87, CP-88, CP-89, CP-90 |
| [CU-19](#cu-19) | [Generar reporte de calificaciones (PDF y Excel)](../.github/workflows/cu-19.yml) | CP-91, CP-92, CP-93, CP-94, CP-95 |
| [CU-20](#cu-20) | [Consultar estado general de la plataforma](../.github/workflows/cu-20.yml) | CP-96, CP-97, CP-98, CP-99, CP-100 |
| [CU-21](#cu-21) | [Cambiar rol de un usuario](../.github/workflows/cu-21.yml) | CP-101, CP-102, CP-103, CP-104, CP-105 |
| [CU-22](#cu-22) | [Suspender o reactivar acceso de un usuario](../.github/workflows/cu-22.yml) | CP-106, CP-107, CP-108, CP-109, CP-110 |
| [CU-23](#cu-23) | [Gestionar lista de correos autorizados](../.github/workflows/cu-23.yml) | CP-111, CP-112, CP-113, CP-114, CP-115 |
| [CU-24](#cu-24) | [Configurar modelo de IA y claves del sistema](../.github/workflows/cu-24.yml) | CP-116, CP-117, CP-118, CP-119, CP-120 |

## CU-01

**Iniciar sesión con cuenta Google** · Autenticación

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-01 | Validación de Dominio | Automatizada | PASSED | Verificar que la función `validate_email_eligibility` del AuthService en el Backend acepte correos `@virtual.upt.pe` y rechace dominios externos lanzando una excepción HTTP 403. |
| CP-02 | Flujo Completo Estudiante | Manual | Manual, sin automatización registrada | Simular un flujo completo haciendo clic en "Iniciar sesión con Google" en el Frontend con una cuenta `@virtual.upt.pe`, y verificar que el usuario sea redirigido correctamente al dashboard principal. |
| CP-03 | Bloqueo Dominio Externo | Manual | Manual, sin automatización registrada | Intentar iniciar sesión con una cuenta ajena a `@virtual.upt.pe` (ej. gmail.com) que no esté en la lista blanca. El sistema debe bloquear el acceso y mostrar un mensaje de error claro en pantalla. |
| CP-04 | Envío de Token Frontend-Backend | Automatizada | PASSED | Verificar que el Frontend (React) envíe correctamente el token recibido de Google al Backend (FastAPI), y que este lo valide exitosamente devolviendo los datos de la sesión. |
| CP-05 | Tiempo de Respuesta Login | Automatizada | Pendiente de servicios QA | Evaluar el tiempo de respuesta del proceso completo de autenticación (desde el clic en "Iniciar sesión" hasta la carga del dashboard). El tiempo total no debe exceder los 5 segundos según el RNF de rendimiento. |

## CU-02

**Validar acceso por dominio institucional** · Autenticación

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-06 | Validar Lógica de Dominio Institucional | Automatizada | PASSED | Verificar mediante prueba unitaria que la función de validación de dominio en el backend acepte únicamente correos con sufijo `@virtual.upt.pe` y rechace cualquier otro dominio con un error controlado. |
| CP-07 | Acceso Exitoso Dominio Institucional | Manual | Manual, sin automatización registrada | Verificar que un usuario con correo `@virtual.upt.pe` pueda completar el proceso de autenticación OAuth y acceder al sistema sin restricciones. |
| CP-08 | Rechazo Cuenta No Institucional | Manual | Manual, sin automatización registrada | Confirmar que un usuario con dominio no institucional que no esté en lista blanca sea rechazado al momento del login, visualizando un mensaje de error apropiado. |
| CP-09 | Integración Validación OAuth y Dominio | Automatizada | PASSED | Verificar que el flujo integrado de OAuth2 y la validación de dominio trabajen en conjunto: el token de Google debe ser procesado y el dominio validado antes de crear la sesión. |
| CP-10 | Tiempo de Respuesta Validación Dominio | Automatizada | Pendiente de implementar en CI | Medir el tiempo de procesamiento de la validación de dominio institucional en el Backend bajo carga simultánea de 50 solicitudes. El tiempo máximo aceptable por solicitud es 200ms. |

## CU-03

**Consultar panel de progreso personal** · Estudiante

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-11 | Cálculo de Métricas de Progreso | Automatizada | PASSED | Verificar que la función del backend que calcula el progreso del estudiante (intentos totales, laboratorios completados, tasa de éxito) retorne valores correctos dados datos de entrada conocidos. |
| CP-12 | Visualización Panel de Progreso | Manual | PASSED | Verificar que el dashboard del estudiante muestre correctamente su progreso personal: gráficas de avance, número de retos completados e intentos realizados. |
| CP-13 | Progreso Personal Aislado | Manual | PASSED | Verificar que el estudiante autenticado solo pueda visualizar su propio panel de progreso y no el de otros compañeros, garantizando el aislamiento de datos personales. |
| CP-14 | Integración Progreso con Base de Datos | Automatizada | PASSED | Verificar que los datos de progreso mostrados en el Frontend sean consistentes con los registros almacenados en PostgreSQL, sin desfases ni datos desactualizados. |
| CP-15 | Carga de Panel de Progreso | Automatizada | Pendiente de implementar en CI | Evaluar que el panel de progreso cargue completamente en menos de 3 segundos con una base de datos que contenga al menos 200 registros de intentos del estudiante. |

## CU-04

**Explorar catálogo de retos disponibles** · Estudiante

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-16 | Filtrado de Retos por Dificultad | Automatizada | Pendiente de alinear código y catálogo | Verificar que la función del backend que filtra el catálogo de retos por nivel de dificultad (fácil, medio, difícil) retorne únicamente los retos correspondientes al filtro aplicado. |
| CP-17 | Visualización Catálogo de Retos | Manual | PASSED | Verificar que el estudiante autenticado pueda ver el listado completo de retos disponibles, con su título, nivel de dificultad y estado (completado/pendiente). |
| CP-18 | Catálogo Solo Muestra Retos Activos | Manual | Manual, sin automatización registrada | Confirmar que el catálogo visible para el estudiante solo incluya retos activos y publicados, ocultando los retos en estado borrador o archivados por el docente. |
| CP-19 | Integración Catálogo con Progreso | Automatizada | PASSED | Verificar que el catálogo de retos muestre correctamente el estado de cada reto (completado/pendiente) integrando los datos de progreso personal del estudiante con los datos del catálogo. |
| CP-20 | Tiempo de Carga del Catálogo | Automatizada | Pendiente de implementar en CI | Evaluar que el catálogo de retos se cargue completamente en menos de 2 segundos cuando contenga al menos 50 retos publicados. |

## CU-05

**Escribir y ejecutar código en el editor** · Estudiante

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-21 | Validación Sintáctica del Código | Automatizada | PASSED | Verificar que el servicio de ejecución del backend detecte y reporte correctamente errores de sintaxis en el código enviado por el estudiante antes de intentar ejecutarlo. |
| CP-22 | Ejecución de Código en Editor | Manual | Manual, sin automatización registrada | Verificar que el estudiante pueda escribir código Python en el editor web, ejecutarlo y recibir la salida (stdout/stderr) correctamente en la interfaz. |
| CP-23 | Aislamiento de Ejecución de Código | Manual | Manual, sin automatización registrada | Confirmar que el entorno de ejecución de código esté aislado (sandbox), impidiendo que el código del estudiante acceda al sistema de archivos del servidor o ejecute comandos peligrosos. |
| CP-24 | Integración Editor con Evaluador | Automatizada | Pendiente de implementar en CI | Verificar que el código escrito y ejecutado en el editor se transfiera correctamente al módulo de evaluación de casos de prueba al hacer clic en "Evaluar". |
| CP-25 | Tiempo de Ejecución de Código | Automatizada | Pendiente de implementar en CI | Evaluar que el tiempo de ejecución de un programa Python simple (cálculo de serie de Fibonacci de 30 términos) en el sandbox no exceda los 5 segundos de tiempo de espera para el estudiante. |

## CU-06

**Evaluar código con casos de prueba** · Estudiante

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-26 | Evaluación Correcta de Casos de Prueba | Automatizada | PASSED | Verificar mediante prueba unitaria que la función de evaluación del backend compare correctamente la salida del código del estudiante con el resultado esperado de cada caso de prueba, distinguiendo entre aprobado y fallido. |
| CP-27 | Visualización Resultados de Evaluación | Manual | Manual, sin automatización registrada | Verificar que el estudiante pueda ver de forma clara cuántos casos de prueba pasó, cuántos falló y la retroalimentación detallada para cada caso fallido. |
| CP-28 | Casos de Prueba Ocultos | Manual | PASSED | Confirmar que los casos de prueba marcados como "ocultos" por el docente no sean visibles para el estudiante, aunque el resultado (aprobado/fallido) sí se muestre. |
| CP-29 | Integración Evaluación con Historial | Automatizada | PASSED | Verificar que cada evaluación realizada quede correctamente registrada en el historial de intentos del estudiante en PostgreSQL, con el código enviado y el resultado obtenido. |
| CP-30 | Tiempo de Evaluación con Casos de Prueba | Automatizada | PASSED | Medir que el tiempo total de evaluación de un código contra 10 casos de prueba (5 visibles y 5 ocultos) no exceda los 15 segundos. |

## CU-07

**Solicitar guía al tutor inteligente** · Estudiante

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-31 | Generación de Respuesta del Tutor IA | Automatizada | PASSED | Verificar que el servicio del tutor inteligente genere una respuesta coherente y pedagógica al recibir el código del estudiante, el error obtenido y la intención declarada, sin revelar la solución directamente. |
| CP-32 | Solicitud de Guía en Interfaz | Manual | Manual, sin automatización registrada | Verificar que el estudiante pueda declarar su intención, hacer clic en "Pedir ayuda" y recibir una guía contextual del tutor IA directamente en la interfaz del editor. |
| CP-33 | Guía sin Revelar Solución | Manual | Manual, sin automatización registrada | Verificar que las respuestas del tutor IA no contengan la solución directa al problema, sino preguntas o pistas que guíen al estudiante a descubrirla por sí mismo. |
| CP-34 | Integración Tutor con Contexto del Reto | Automatizada | PASSED | Verificar que el tutor IA reciba correctamente el enunciado del reto, el código del estudiante y el resultado de la ejecución desde el Backend, generando una guía contextualizada y no genérica. |
| CP-35 | Tiempo de Respuesta del Tutor IA | Automatizada | Pendiente de servicios QA | Evaluar que el tutor IA genere y muestre su respuesta en menos de 15 segundos desde que el estudiante hace clic en "Pedir ayuda". |

## CU-08

**Calificar respuesta del tutor de IA** · Estudiante

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-36 | Almacenamiento de Calificación | Automatizada | PASSED | Verificar que la función del backend que procesa y almacena la calificación dada por el estudiante a la respuesta del tutor guarde correctamente el valor numérico (1-5) y el comentario asociado en la base de datos. |
| CP-37 | Calificación de Respuesta del Tutor | Manual | Manual, sin automatización registrada | Verificar que el estudiante pueda calificar la respuesta del tutor seleccionando una puntuación del 1 al 5 y que esta quede registrada correctamente en el sistema. |
| CP-38 | Una Sola Calificación por Intento | Manual | Manual, sin automatización registrada | Confirmar que el sistema no permita que un estudiante califique dos veces la misma respuesta del tutor, y que la interfaz deshabilite el control de calificación una vez emitida. |
| CP-39 | Integración Calificación con Estadísticas | Automatizada | Pendiente de alinear código y catálogo | Verificar que las calificaciones almacenadas en la tabla `attempts` sean correctamente consumidas por el panel de estadísticas del docente para calcular el promedio de satisfacción del tutor IA. |
| CP-40 | Accesibilidad del Sistema de Calificación | Manual | Manual, sin automatización registrada | Verificar que el control de calificación del tutor IA sea usable con teclado y sea compatible con lectores de pantalla, cumpliendo criterios básicos de accesibilidad WCAG 2.1. |

## CU-09

**Consultar historial de intentos** · Estudiante

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-41 | Consulta de Intentos por Reto | Automatizada | Pendiente de alinear código y catálogo | Verificar que la función del backend que consulta el historial de intentos de un estudiante para un reto específico devuelva los registros ordenados cronológicamente con todos sus campos. |
| CP-42 | Visualización Historial de Intentos | Manual | PASSED | Verificar que el estudiante pueda acceder al historial de intentos de un reto específico y visualizar el código enviado, el resultado y el feedback del tutor de cada intento anterior. |
| CP-43 | Aislamiento de Historial por Estudiante | Manual | Manual, sin automatización registrada | Confirmar que un estudiante solo pueda ver su propio historial de intentos y no el de otros compañeros, incluso si manipula los parámetros de la URL. |
| CP-44 | Integración Historial con Editor | Automatizada | Pendiente de alinear código y catálogo | Verificar que al hacer clic en un intento del historial, el estudiante pueda cargar ese código en el editor para continuar trabajando sobre él, integrando el historial con el módulo de edición. |
| CP-45 | Carga del Historial Extenso | Automatizada | Pendiente de implementar en CI | Evaluar que la carga del historial de intentos funcione correctamente cuando un estudiante tiene más de 50 intentos registrados para un mismo reto, con un tiempo de carga menor a 3 segundos. |

## CU-10

**Visualizar anuncios del docente** · Estudiante

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-46 | Validación de Estructura del Anuncio | Automatizada | XFAIL | Verificar que la función del backend que crea un anuncio valide correctamente que el campo título no esté vacío y que el contenido tenga al menos 10 caracteres antes de persistir. |
| CP-47 | Visualización de Anuncios del Docente | Manual | PASSED | Verificar que el estudiante autenticado pueda ver en su dashboard la lista de anuncios publicados por el docente, ordenados del más reciente al más antiguo. |
| CP-48 | Solo Docentes Publican Anuncios | Manual | PASSED | Confirmar que un usuario con rol "Estudiante" no pueda crear, editar ni eliminar anuncios, y que el Backend rechace cualquier intento con error 403. |
| CP-49 | Integración Anuncios con Dashboard | Automatizada | PASSED | Verificar que los anuncios creados por el docente desde el panel de administración aparezcan en el dashboard del estudiante al recargar, sin requerir acciones adicionales por parte del estudiante. |
| CP-50 | Carga de Anuncios en el Dashboard | Automatizada | Pendiente de implementar en CI | Evaluar que la sección de anuncios en el dashboard del estudiante cargue correctamente en menos de 2 segundos cuando existen al menos 20 anuncios publicados. |

## CU-11

**Consultar panel de estadísticas de clase** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-51 | Cálculo de Estadísticas de Clase | Automatizada | PASSED | Verificar que la función del backend que agrega estadísticas de clase (promedio de intentos, tasa de aprobación, retos más difíciles) calcule correctamente los valores dados un conjunto de datos conocidos. |
| CP-52 | Visualización Panel Estadísticas de Clase | Manual | Manual, sin automatización registrada | Verificar que el docente autenticado pueda ver en su panel las métricas agregadas de la clase: promedios, tasas de éxito y distribución de dificultades. |
| CP-53 | Solo Docentes Acceden a Estadísticas | Manual | PASSED | Confirmar que un usuario con rol "Estudiante" no pueda acceder al panel de estadísticas de clase, y que el sistema devuelva error 403 ante cualquier intento de acceso. |
| CP-54 | Integración Estadísticas con Datos Reales | Automatizada | PASSED | Verificar que las estadísticas mostradas en el panel del docente reflejen en tiempo real los intentos y evaluaciones realizadas por los estudiantes, integrando correctamente múltiples tablas de la BD. |
| CP-55 | Tiempo de Carga del Panel de Estadísticas | Automatizada | Pendiente de implementar en CI | Evaluar que el panel de estadísticas de clase cargue completamente en menos de 4 segundos cuando la base de datos contenga datos de al menos 30 estudiantes y 10 retos. |

## CU-12

**Revisar análisis de errores frecuentes** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-56 | Identificación de Errores Frecuentes | Automatizada | PASSED | Verificar que la función del backend que analiza los intentos fallidos identifique y agrupe correctamente los tipos de error más frecuentes (por tipo de excepción o patrón de fallo) en la clase. |
| CP-57 | Visualización Análisis de Errores | Manual | Manual, sin automatización registrada | Verificar que el docente pueda ver un reporte con los tipos de error más frecuentes de la clase, mostrando el tipo de error, la frecuencia y los retos donde ocurre con mayor frecuencia. |
| CP-58 | Solo Docentes Acceden al Análisis | Manual | PASSED | Confirmar que los estudiantes no puedan acceder al análisis de errores frecuentes de la clase, garantizando la confidencialidad de las métricas colectivas. |
| CP-59 | Integración Análisis con Historial | Automatizada | PASSED | Verificar que el análisis de errores frecuentes se genere correctamente integrando los datos de la tabla `attempts` con la tabla `laboratories` para contextualizar los errores por reto. |
| CP-60 | Tiempo de Generación del Análisis | Automatizada | Pendiente de implementar en CI | Evaluar que el análisis de errores frecuentes se genere y muestre en menos de 5 segundos cuando la base de datos contiene al menos 500 intentos fallidos registrados. |

## CU-13

**Crear laboratorio con casos de prueba** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-61 | Validación de Campos del Laboratorio | Automatizada | PASSED | Verificar que la función del backend que crea un laboratorio valide correctamente que el título no esté vacío y que exista al menos un caso de prueba asociado. |
| CP-62 | Creación de Laboratorio desde el Panel Docente | Manual | Manual, sin automatización registrada | Verificar que el docente pueda crear un laboratorio completo desde el panel y que quede disponible para los estudiantes en el catálogo. |
| CP-63 | Laboratorio con Casos de Prueba Obligatorios | Manual | XFAIL | Confirmar que el sistema no permita al docente guardar un laboratorio sin al menos un caso de prueba asociado, mostrando un mensaje de error claro en la interfaz. |
| CP-64 | Integración Laboratorio con Catálogo | Automatizada | PASSED | Verificar que un laboratorio creado por el docente aparezca correctamente en el catálogo de retos del estudiante. |
| CP-65 | Tiempo de Creación de Laboratorio | Automatizada | PASSED | Evaluar que el proceso de creación de un laboratorio con 10 casos de prueba se complete en menos de 3 segundos. |

## CU-14

**Eliminar laboratorio propio** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-66 | Verificación de Autoría del Laboratorio | Automatizada | PASSED | Verificar que la función del backend que elimina un laboratorio compruebe que el docente solicitante es el mismo que lo creó (teacher_id). |
| CP-67 | Eliminación de Laboratorio Propio | Manual | Manual, sin automatización registrada | Verificar que el docente pueda eliminar un laboratorio de su autoría y que este desaparezca del catálogo de estudiantes. |
| CP-68 | Impedimento de Eliminar Laboratorio Ajeno | Manual | PASSED | Confirmar que un docente no pueda eliminar laboratorios creados por otro docente. |
| CP-69 | Integración Eliminación con Intentos | Automatizada | PASSED | Verificar el comportamiento del sistema al eliminar un laboratorio que ya tiene intentos registrados de estudiantes (CASCADE). |
| CP-70 | Tiempo de Eliminación con Cascada | Automatizada | PASSED | Evaluar que la eliminación de un laboratorio con 50 intentos asociados se complete en menos de 2 segundos. |

## CU-15

**Publicar anuncio académico** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-71 | Validación de Campos del Anuncio | Automatizada | XFAIL | Verificar que la función del backend que crea un anuncio valide que el título tenga entre 5 y 255 caracteres y que el contenido no esté vacío. |
| CP-72 | Publicación de Anuncio Académico | Manual | PASSED | Verificar que el docente pueda redactar y publicar un anuncio académico y que este aparezca en el dashboard de todos los estudiantes. |
| CP-73 | Solo Docentes Pueden Publicar Anuncios | Manual | PASSED | Confirmar que los usuarios con rol Estudiante no puedan publicar anuncios ni mediante la interfaz ni mediante solicitudes HTTP directas. |
| CP-74 | Integración Anuncio con Dashboard Estudiantil | Automatizada | PASSED | Verificar que al publicar un anuncio, el sistema lo registre y lo sirva a través del endpoint consumido por el dashboard del estudiante. |
| CP-75 | Tiempo de Publicación del Anuncio | Automatizada | Pendiente de implementar en CI | Evaluar que el proceso de publicación de un anuncio se complete en menos de 2 segundos desde la confirmación del docente. |

## CU-16

**Eliminar anuncio propio** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-76 | Verificación de Autoría del Anuncio | Automatizada | PASSED | Verificar que la función del backend que elimina un anuncio compruebe que el docente solicitante es el creador del anuncio. |
| CP-77 | Eliminación de Anuncio Propio | Manual | Manual, sin automatización registrada | Verificar que el docente pueda eliminar un anuncio de su autoría y que este desaparezca del dashboard de los estudiantes. |
| CP-78 | Impedimento de Eliminar Anuncio Ajeno | Manual | PASSED | Confirmar que un docente no pueda eliminar anuncios creados por otro docente. |
| CP-79 | Integración Eliminación de Anuncio con Dashboard | Automatizada | PASSED | Verificar que al eliminar un anuncio desde el panel del docente, este deje de aparecer en el dashboard del estudiante. |
| CP-80 | Tiempo de Eliminación del Anuncio | Automatizada | PASSED | Evaluar que la eliminación de un anuncio se complete en menos de 1 segundo. |

## CU-17

**Cargar material pedagógico para la IA** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-81 | Validación de Formato del Material | Automatizada | PASSED | Verificar que la función del backend que procesa la carga de material acepte únicamente PDF o TXT y rechace otros formatos. |
| CP-82 | Carga de Material Pedagógico | Manual | Manual, sin automatización registrada | Verificar que el docente pueda cargar un archivo PDF con material pedagógico y que este quede disponible como contexto para el tutor IA. |
| CP-83 | Acceso Restringido a Carga de Material | Manual | PASSED | Confirmar que los estudiantes no puedan cargar material pedagógico y que el Backend rechace el intento con error 403. |
| CP-84 | Integración Material con Tutor IA | Automatizada | Pendiente de servicios QA | Verificar que el material pedagógico cargado sea efectivamente utilizado por el tutor IA para enriquecer sus respuestas (RAG). |
| CP-85 | Tiempo de Procesamiento del Material | Automatizada | Pendiente de servicios QA | Evaluar que el procesamiento y vectorización de un PDF de 20 páginas se complete en menos de 30 segundos. |

## CU-18

**Eliminar material de la base de conocimiento** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-86 | Verificación de Existencia del Material | Automatizada | XFAIL | Verificar que la función del backend que elimina material de ChromaDB compruebe la existencia del documento antes de intentar eliminarlo. |
| CP-87 | Eliminación de Material Pedagógico | Manual | Manual, sin automatización registrada | Verificar que el docente pueda eliminar material pedagógico previamente cargado y que este deje de ser utilizado por el tutor IA. |
| CP-88 | Acceso Restringido a Eliminación de Material | Manual | PASSED | Confirmar que solo docentes puedan eliminar material de la base de conocimiento. |
| CP-89 | Integración Eliminación Material con Tutor IA | Automatizada | Pendiente de servicios QA | Verificar que tras eliminar un material de ChromaDB, el tutor IA deje de utilizar ese conocimiento en sus respuestas de forma inmediata. |
| CP-90 | Tiempo de Eliminación del Material | Automatizada | Pendiente de servicios QA | Evaluar que la eliminación de un documento de ChromaDB se complete en menos de 5 segundos. |

## CU-19

**Generar reporte de calificaciones (PDF y Excel)** · Docente

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-91 | Generación de Datos para Reporte | Automatizada | PASSED | Verificar que la función del backend que agrega datos de calificaciones genere correctamente el dataset requerido para el reporte. |
| CP-92 | Generación y Descarga de Reporte | Manual | Manual, sin automatización registrada | Verificar que el docente pueda generar y descargar el reporte de calificaciones en formato PDF y Excel desde el panel de administración. |
| CP-93 | Solo Docentes Generan Reportes | Manual | PASSED | Confirmar que los estudiantes no puedan acceder ni descargar reportes de calificaciones de la clase. |
| CP-94 | Integración Reporte con Datos Reales | Automatizada | PASSED | Verificar que el reporte generado refleje con exactitud los datos actuales de la base de datos, incluyendo los intentos más recientes. |
| CP-95 | Tiempo de Generación del Reporte | Automatizada | Pendiente de implementar en CI | Evaluar que la generación y descarga del reporte en PDF y Excel se complete en menos de 10 segundos para 30 estudiantes y 10 retos. |

## CU-20

**Consultar estado general de la plataforma** · Administrador

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-96 | Consulta de Métricas Globales | Automatizada | Pendiente de alinear código y catálogo | Verificar que la función del backend que obtiene el estado general retorne correctamente el número de usuarios activos, laboratorios, intentos del día y estado de los servicios. |
| CP-97 | Visualización Panel de Estado General | Manual | PASSED | Verificar que el administrador pueda ver el panel con el estado general de la plataforma, incluyendo métricas de uso y estado de servicios. |
| CP-98 | Acceso Restringido al Panel de Estado | Manual | Manual, sin automatización registrada | Confirmar que usuarios con rol Estudiante o Docente no puedan acceder al panel de estado general. |
| CP-99 | Integración Estado con Servicios Externos | Automatizada | Pendiente de alinear código y catálogo | Verificar que el panel de estado refleje correctamente el estado real de los servicios (PostgreSQL y ChromaDB) mostrando alertas cuando alguno no está disponible. |
| CP-100 | Tiempo de Carga del Panel de Estado | Automatizada | Pendiente de implementar en CI | Evaluar que el panel de estado cargue completamente en menos de 3 segundos, incluyendo verificación de todos los servicios. |

## CU-21

**Cambiar rol de un usuario** · Administrador

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-101 | Validación de Rol en Cambio | Automatizada | PASSED | Verificar que la función del backend que cambia el rol de un usuario solo acepte los valores válidos (student, teacher, admin) y rechace cualquier otro. |
| CP-102 | Cambio de Rol de Usuario | Manual | PASSED | Verificar que el administrador pueda cambiar el rol de cualquier usuario desde el panel de gestión y que el cambio surta efecto inmediatamente. |
| CP-103 | Solo Admins Pueden Cambiar Roles | Manual | PASSED | Confirmar que Docentes o Estudiantes no puedan cambiar roles de otros usuarios. |
| CP-104 | Integración Cambio de Rol con Vistas | Automatizada | PASSED | Verificar que al cambiar el rol de un usuario, el Frontend refleje correctamente el nuevo conjunto de funcionalidades del nuevo rol. |
| CP-105 | Tiempo de Aplicación del Cambio de Rol | Automatizada | PASSED | Evaluar que el cambio de rol se aplique y persista en la base de datos en menos de 1 segundo. |

## CU-22

**Suspender o reactivar acceso de un usuario** · Administrador

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-106 | Validación de Estado de Suspensión | Automatizada | PASSED | Verificar que la función que suspende o reactiva un usuario actualice correctamente el campo is_active y que los intentos de login de suspendidos sean rechazados. |
| CP-107 | Suspensión y Reactivación de Usuario | Manual | PASSED | Verificar que el administrador pueda suspender y reactivar el acceso de un usuario y que el suspendido no pueda iniciar sesión. |
| CP-108 | Solo Admins Suspenden Usuarios | Manual | PASSED | Confirmar que docentes y estudiantes no puedan suspender ni reactivar cuentas de otros usuarios. |
| CP-109 | Integración Suspensión con Flujo de Login | Automatizada | PASSED | Verificar que el flujo de autenticación OAuth esté integrado con el estado is_active, rechazando el login de usuarios suspendidos incluso con token de Google válido. |
| CP-110 | Tiempo de Aplicación de Suspensión | Automatizada | PASSED | Evaluar que la suspensión o reactivación de un usuario se aplique en menos de 1 segundo. |

## CU-23

**Gestionar lista de correos autorizados** · Administrador

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-111 | Validación de Correo en Lista Blanca | Automatizada | XFAIL | Verificar que la función del backend que agrega un correo a la lista de autorizados valide el formato del correo y rechace entradas inválidas. |
| CP-112 | Agregar y Eliminar Correos Autorizados | Manual | Manual, sin automatización registrada | Verificar que el administrador pueda agregar nuevos correos a la lista blanca y eliminar correos existentes desde el panel de gestión. |
| CP-113 | Solo Admins Gestionan Lista Blanca | Manual | PASSED | Confirmar que docentes y estudiantes no puedan agregar ni eliminar correos de la lista de autorizados. |
| CP-114 | Integración Lista Blanca con Autenticación | Automatizada | PASSED | Verificar que un correo externo agregado a la lista blanca por el administrador pueda iniciar sesión exitosamente. |
| CP-115 | Tiempo de Actualización de Lista Blanca | Automatizada | PASSED | Evaluar que la adición o eliminación de un correo en la lista blanca se aplique en menos de 1 segundo y sea efectiva inmediatamente. |

## CU-24

**Configurar modelo de IA y claves del sistema** · Administrador

| CP | Prueba | Modalidad original | Estado de referencia | Qué verifica |
| --- | --- | --- | --- | --- |
| CP-116 | Validación de Clave de API | Automatizada | XFAIL | Verificar que la función del backend que guarda la configuración del modelo de IA valide que la API Key no esté vacía y que el modelo sea uno de los valores permitidos. |
| CP-117 | Configuración de Modelo de IA | Manual | Manual, sin automatización registrada | Verificar que el administrador pueda actualizar la API Key del modelo de IA y seleccionar el modelo activo desde el panel de configuración. |
| CP-118 | Solo Admins Configuran el Sistema | Manual | PASSED | Confirmar que docentes y estudiantes no puedan modificar la configuración del modelo de IA y las claves del sistema. |
| CP-119 | Integración Configuración con Tutor IA | Automatizada | PASSED | Verificar que al cambiar el modelo de IA activo desde el panel, el tutor IA comience a utilizarlo de forma inmediata sin reiniciar el servicio. |
| CP-120 | Tiempo de Aplicación de Configuración | Automatizada | PASSED | Evaluar que la actualización de la configuración del modelo de IA se persista en menos de 1 segundo y sea efectiva en la siguiente consulta al tutor IA. |
