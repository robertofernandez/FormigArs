# ADR-009 — Regresión local antes de cada commit

- Fecha: 31/12/2026
- Estado: Aceptado. Sucede a [ADR-007](0007-entorno-e00.md) en la estrategia de verificación.

## Contexto

FormigArs se desarrolla de forma individual y se ejecuta localmente. En la ejecución de GitHub Actions informada para Ubuntu, pytest-qt intentó importar `PySide6.QtGui` durante la configuración de pytest. El cargador del sistema no encontró `libEGL.so.1`, por lo que la suite no llegó a ejecutarse. Qt requiere esa biblioteca al cargar el módulo aun con `QT_QPA_PLATFORM=offscreen`.

## Decisión

Retirar el workflow de GitHub Actions del repositorio y ejecutar la regresión local antes de cada commit. En Windows, `tools/test-regression.cmd` corre la suite completa y el smoke test del lienzo con Qt offscreen. El batch se ejecuta manualmente y devuelve el código del primer paso que falla. Los comandos individuales de pruebas, análisis estático y build están en la [guía del entorno](../setup.html#checks).

## Alternativas y consecuencias

El workflow remoto requería mantener las dependencias nativas de Qt en cada runner. Con la ejecución local, la evidencia de compatibilidad corresponde a las plataformas donde se ejecutaron las verificaciones. Las pruebas de distribución se realizan en cada plataforma que se pretenda publicar.

La [evidencia de E00](../roadmap/e00-evidence.md#regresión-local-s01) registra la validación del batch.
