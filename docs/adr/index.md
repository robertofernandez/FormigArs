# Registro de decisiones (ADR)

| ID | Decisión | Estado |
|---|---|---|
| ADR-001 | Stack Python/PySide6/NumPy/SciPy/uv | Aceptado en conversación; versiones y backend exacto pendientes |
| ADR-002 | GPL v3 y distribución inicialmente gratuita | Aceptado; matiz GPL-3.0-only adoptado provisionalmente |
| ADR-003 | Curvas paramétricas, grafo geométrico y contornos compartidos | Propuesto |
| ADR-004 | Formato nativo XML y empaquetado ZIP | XML aceptado; ZIP y extensión propuestos |
| ADR-005 | Concurrencia y benchmark de fluidez | Propuesto |
| ADR-006 | Comandos, grabación de eventos y exportaciones | Propuesto |
| ADR-007 | [Entorno y controles de E00](0007-entorno-e00.md) | Aceptado para E00. CI reemplazada por ADR-009 |
| ADR-008 | [Backend de la prueba de concepto](0008-lienzo-poc.md) | Decisión provisional |
| ADR-009 | [Regresión local antes de cada commit](0009-regresion-local.md) | Aceptado |

## ADR-001 — Stack de escritorio

Contexto: la exploración matemática es central y la fluidez debe validarse. C# y C++ fueron considerados; Python aprovecha bibliotecas nativas y permite reutilizar el trabajo experimental en el editor.

Decisión: Python, PySide6, NumPy, SciPy y uv. Qt Widgets/QGraphicsView es la propuesta inicial para PoC. Evitar reescrituras preventivas.

Consecuencias: validar GIL, renderizado, empaquetado multiplataforma y dependencias nativas. C++ solo ante cuellos de botella demostrados.

## ADR-002 — Copyleft y publicación

Contexto: producto open source y gratuito inicialmente; venta futura supeditada a adopción. Decisión: GNU GPL v3 (texto íntegro en LICENSE). Se adopta provisionalmente la variante only y debe confirmarse la preferencia sobre versiones posteriores antes de publicar.

Consecuencias: preservar licencia y auditar redistribución binaria y componentes. No diseñar funciones comerciales en V1.

## ADR-003 — Núcleo geométrico y matemático

Contexto: una región puede reutilizar bordes y se quiere explorar más que Bézier. Propuesta: curva paramétrica, muestras originales, grafo con vértices y bordes identificables, ciclos orientados y rol visual separado de topología. Validar el cierre, intersecciones y subdivisión en E03/E04.

## ADR-004 — Persistencia

Contexto: SVG no representa todas las definiciones matemáticas. XML nativo es requisito; se propone ZIP contenedor con recursos y versión explícita. Pendiente XSD, formatos de muestras y timeline, extensión final y estrategia de migración. Aprobar antes de E05.

## ADR-005 — Rendimiento

Contexto: dibujar fluido es prioridad. Propuesta: preview inmediata, cálculo asíncrono al finalizar el tramo, caché geométrica e invalidación selectiva. Medir sobre fixtures y hardware definidos. Comparar un backend alternativo o núcleo nativo solo ante evidencia.

## ADR-006 — Historial y reproducción

Contexto: el video debe reconstruir la ilustración sin la referencia. Propuesta: comandos atómicos y eventos persistibles con estado inicial, tiempos y parámetros definitivos; reproducción sobre copia independiente. Render determinista offscreen y FFmpeg externo. Definir semántica de undo y edición de timeline antes de E07.

## Procedimiento

Crear archivos ADR numerados individuales al consolidar decisiones. Registrar fecha, estado, contexto, alternativas, decisión, consecuencias y evidencia. No sobrescribir decisiones aceptadas: crear ADR sucesor si se revisan.
