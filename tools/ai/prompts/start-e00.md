# Prompt inicial para Codex

Trabajá en el repositorio FormigArs respetando AGENTS.md. Leé toda la documentación inicial. No avances aún más allá de E00.

1. Confirmá el estado real del repositorio y del entorno de desarrollo. No supongas que hay una aplicación compilable.
2. Revisá el roadmap, las dependencias y ADR. Presentá un plan acotado de E00 con versiones compatibles y justificadas, alternativas, tests y criterios verificables. Señalá las decisiones pendientes que requieran aprobación, en particular el alcance de plataformas, librerías, metodología de benchmark y forma exacta de licenciar.
3. Una vez aprobado el plan, configurá el proyecto Python con uv, estructura src, dependencias iniciales, tests y CI. Priorizá un laboratorio reutilizable de ajuste y una PoC mínima de dibujo con PySide6.
4. Medí responsividad real (hardware identificado, p50/p95/p99, fixtures y scripts reproducibles). No confundas optimización asíncrona con rendimiento del hilo de UI. Proponé cambio de backend o extensión C++ solo si la evidencia lo justifica.
5. Validá la posibilidad de empaquetar una aplicación autónoma en Windows. Documentá el resto de plataformas como objetivos hasta que hayan sido probadas.
6. Actualizá docs/roadmap/roadmap.md e index.html, ADR y documentación. Mantené el roadmap en español. Registrá comandos, resultados reales, limitaciones y decisiones, sin declarar completas historias no verificadas.

No implementes monetización ni integraciones Steam. La licencia de FormigArs es GPL v3 y la distribución inicial será gratuita.
