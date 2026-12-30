# ADR-007 — Entorno y controles de E00

- Fecha: 30/12/2026
- Estado: Aceptado para E00.

## Contexto

ADR-001 fijó el stack. Ya existían Git, uv, Python 3.12.16, la selección de rama 3.12 en `.python-version` y un entorno virtual en Windows.

## Decisión

Se usa Python 3.12 y un lockfile de uv compartido. El código instalable vive bajo `src/formigars`. Los ajustes en `curves` dependen de NumPy y SciPy. El adaptador `desktop` usa los módulos de Qt Widgets provistos por PySide6-Essentials. Se usa setuptools como backend de build. Las dependencias de verificación, laboratorio y empaquetado se declaran en grupos separados.

Ruff, mypy y pytest/pytest-qt son los controles de CI. GitHub Actions valida Windows como plataforma principal, con trabajos exploratorios en Linux y macOS.

## Alternativas y consecuencias

Una matriz de Python más amplia requiere verificar más combinaciones de bibliotecas nativas. Se eligió una sola rama de Python para la validación inicial. El metapaquete completo de PySide6 incorpora módulos adicionales que el lienzo no usa. El grupo del laboratorio se instala cuando hacen falta JupyterLab o Matplotlib.

La reproducibilidad del entorno y las verificaciones pendientes se registran en el roadmap. Una ejecución de CI y un soporte de escritorio se verifican por plataforma.
