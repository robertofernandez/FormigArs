# AGENTS.md — FormigArs

## Contexto

FormigArs es un editor de ilustración asistida por matemática, inicialmente gratuito y GPL v3. La identidad visual incluye una hormiga. Su característica central es transformar trazos humanos en curvas elegibles y editables sin reemplazar la intención artística.

Antes de trabajar, leer README.md, docs/vision.md, docs/architecture.md, docs/specifications/, docs/adr/index.md y docs/roadmap/roadmap.md. Revisar la historia concreta y su criterio de aceptación. No tratar una propuesta como una decisión aprobada.

## Reglas de trabajo

- No iniciar historias ni modificar decisiones de alcance ajenas a la solicitud. Identificar supuestos y pedir aprobación para cambios significativos.
- Python/PySide6/NumPy/SciPy/uv es el stack principal. No introducir C++ sin profiling, pruebas y ADR.
- Separar UI y núcleo; nada de importaciones Qt en modelos, algoritmo de ajuste o pruebas unitarias puras.
- Mantener muestras originales, identificadores estables, restricciones duras y definición matemática de curvas.
- No bloquear el hilo de GUI. Cálculos largos fuera del hilo principal; resultados obsoletos descartados; cambios de documento atómicos.
- Toda modificación de topología preserva validez de referencias y regiones; no ocultar errores mediante aproximación silenciosa.
- Mantener el formato nativo XML; exportación SVG no sustituye el original.
- Preferir cambios pequeños, tests deterministas y dependencias mínimas. No generar assets de terceros ni cambiar avisos GPL.
- No inventar métricas de rendimiento, resultados de pruebas ni soporte de plataformas. Registrar evidencia, comandos ejecutados y limitaciones.
- No asumir monetización, integración Steam ni servicios online; quedan fuera del alcance inicial.
- Mantener código e identificadores en inglés; roadmap y documentación de planificación en español.

## Definición de terminado

Requisitos/criterios cubiertos; unit tests e integración relevantes; smoke test GUI si aplica; comprobaciones de rendimiento para paths críticos; documentación y ADR actualizados; sin regresiones conocidas no declaradas. No marcar historia completada sin evidencia. Reportar fallos o pruebas que no pudieron ejecutarse.

## Documentación viva

Mantener docs/roadmap/roadmap.md como fuente de verdad. Regenerar docs/roadmap/index.html tras cambios de planificación, mediante el generador documentado o mecanismo equivalente. Actualizar estados, dependencias, criterios, decisiones y fechas verificables. Los ADR aceptados se modifican mediante nuevas decisiones sucesoras, preservando historial.

Ejecutar la regresión local antes de cada commit. En Windows usar `tools/test-regression.cmd`. El roadmap registra el estado de E00 y E01.
