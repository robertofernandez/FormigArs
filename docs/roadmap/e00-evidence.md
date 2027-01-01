# Evidencia de E00 · 30/12/2026

Entorno de referencia local: Windows 10 x64, build 19045, Intel Core i7-7700 a 3,60 GHz con 8 procesadores lógicos. Se reutilizó la `.venv` con CPython 3.12.16. Versiones verificadas: uv 0.13.8, PySide6-Essentials y Shiboken6 6.12.1, NumPy 2.6.0 y SciPy 1.18.1.

## Entorno, curvas y GUI

- `uv lock --check` verificó un lockfile de 121 paquetes. La sincronización instaló los grupos de desarrollo, laboratorio y empaquetado sobre la `.venv` existente.
- `uv run --locked pytest` pasó 10 pruebas, incluidas tres de GUI con el backend Qt offscreen. La ejecución `uv run --locked pytest -p no:pytest-qt tests/unit` pasó siete pruebas sin el plugin Qt.
- `uv run --locked mypy` y los controles Ruff de [la guía del entorno](../setup.html) pasaron. `uv build` produjo la wheel y la distribución fuente.
- `uv run --locked python -m formigars --smoke` salió con código 0 con Qt offscreen y con el backend nativo de Windows.
- `uv run --locked python experiments/curve_fitting/compare.py` ejecutó siete fixtures sintéticas. En el arco, los RMS de recta, Bézier y spline fueron 28,2892, 2,4765 y 0,0843 unidades. El trazo estacionario se rechazó en las tres familias y las muestras duplicadas conservaron las métricas del arco. Las distancias se miden por correspondencia de longitud de cuerda. El laboratorio conserva los extremos del gesto y deja el ajuste con restricciones adicionales para E02.
- El notebook se ejecutó con `uv run --locked --group lab jupyter nbconvert --to notebook --execute experiments/curve_fitting/comparison.ipynb --output-dir build`. Jupyter emitió avisos de permisos en su perfil y produjo el notebook ejecutado en build.
- Al 30/12/2026 se había verificado el YAML de GitHub Actions localmente. PowerShell 7, Linux, WSL2 y macOS quedaban por verificar.

En la sesión aislada se usó `--cache-dir .venv/uv-cache` porque la caché de usuario carecía de permisos de escritura. Tras descargar las dependencias, los comandos de verificación de uv pudieron ejecutarse sin conexión.

## Regresión local (S01)

El 31/12/2026 se ejecutó `tools/test-regression.cmd` en Windows con uv 0.13.8 y Python 3.12.16. Pasaron las 12 pruebas de pytest (7 unitarias y 5 GUI) y el smoke test offscreen. Al invocar el batch desde el directorio `tools` con una opción inválida en `PYTEST_ADDOPTS`, pytest encontró la configuración en la raíz y el batch devolvió el código 4. También pasó `uv run --locked python -m formigars --smoke` con el backend nativo de Windows. Se usó `UV_CACHE_DIR` apuntando a `.venv/uv-cache` porque la sesión tenía acceso restringido a la caché de usuario.

El fallo remoto de Ubuntu y la decisión de retirar GitHub Actions se registran en [ADR-009](../adr/0009-regresion-local.md).

## Benchmark de lienzo (S04)

`uv run --locked python tools/benchmark_canvas.py`, ejecutado con Qt 6.12.1 y el plugin nativo `windows`. La escena tuvo 20 capas sintéticas de 500 segmentos y una imagen de referencia 4096 × 4096. El viewport midió 941 × 621, con escala del dispositivo 1 y zoom 1×. Se descartó una repetición de calentamiento. Los eventos de ratón se enviaron de forma síncrona al viewport, con 199 movimientos por gesto y 10 repeticiones medidas. El ajuste se midió aparte sobre 200 puntos, con 100 repeticiones.

| Tramo medido | p50 (ms) | p95 (ms) | p99 (ms) | Muestras sobre 16,67 ms |
|---|---:|---:|---:|---:|
| Despacho de evento y actualización del path | 0,079 | 0,170 | 0,216 | 0 / 1990 |
| Desde el despacho hasta el fin de `viewport.repaint()` | 1,777 | 3,097 | 3,810 | 0 / 1990 |
| Ajuste Bézier aislado | 0,094 | 0,131 | 0,210 | 0 / 100 |

En una segunda ejecución bajo las mismas condiciones se registraron 208,1 MiB de conjunto de trabajo máximo del proceso con `psutil.Process().memory_info().peak_wset` y 2,604 ms de p95 hasta el fin de la pintura. El valor de memoria incluye el proceso completo y el instrumento de medición.

La prueba cubre el coste interno de dibujo en Windows. Queda medir cadencia de frames reales, latencia hasta la presentación en pantalla y los costes de zoom y desplazamiento bajo carga. También queda separar los costes de cola y entrega asíncrona del ajuste. La decisión de backend para la próxima iteración experimental está en [ADR-008](../adr/0008-lienzo-poc.md).

## Empaquetado de Windows (S05)

Se construyó el directorio `dist/windows/FormigArs-PoC` con PyInstaller 6.22.3 en un entorno aislado que incluía el grupo `packaging`. La `.venv` de desarrollo siguió en uso para los otros controles. El directorio pesó 206 609 385 bytes. El ejecutable terminó con código 0 con `--smoke`, con CWD en el directorio del artefacto, `PATH` limitado a Windows y sin `PYTHONHOME` ni `PYTHONPATH`. Fue una prueba en la misma máquina de build. Se necesita todavía un smoke test en una instalación limpia de Windows. PyInstaller avisó de un import oculto de `scipy.special._cdflib` que no encontró. El smoke test del ajuste Bézier pasó.

El dry run de pyside6-deploy/Nuitka detectó que el entorno de desarrollo de uv no incluye pip y que `dumpbin` no estaba en el PATH activo. Se usó PyInstaller para la prueba disponible. Una comparación de builds con Nuitka requiere preparar sus herramientas en otro entorno. [pyside6-deploy](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html) · [PyInstaller](https://pyinstaller.org/en/stable/operating-mode.html).

### Inventario inicial del artefacto

Se contrastaron los DLL y los paquetes del directorio `_internal` con los metadatos y avisos de las wheels instaladas. Los textos de licencia y las obligaciones de redistribución se revisarán por compilación antes de una publicación.

| Componente | Evidencia y revisión pendiente |
|---|---|
| FormigArs | GPL-3.0-only. Adjuntar LICENSE y código fuente correspondiente con la receta de build antes de distribuir. |
| CPython 3.12.16 | El directorio incluye python312.dll, módulos de biblioteca estándar, OpenSSL, libffi y la biblioteca de Expat en el módulo pyexpat. Incorporar los avisos de la distribución de CPython y de sus componentes. |
| PySide6-Essentials, Shiboken6 y Qt | Las wheels de bindings declaran opciones LGPL-3.0-only, GPL-2.0-only y GPL-3.0-only. El artefacto contiene Qt Core, Gui, Widgets, Network, Svg y plugins de plataforma, formatos de imagen, estilo, red y TLS. Inventariar licencias y fuentes exactas de cada módulo, plugin y componente de terceros, incluido el renderer de software. |
| NumPy 2.6.0 | La wheel declara BSD-3-Clause, 0BSD, MIT y CC0-1.0. Incluye SciPy OpenBLAS de 64 bits y runtime de C++. Conservar los avisos de la wheel y de las bibliotecas incluidas. |
| SciPy 1.18.1 | La wheel identifica licencia BSD e incluye avisos en LICENSE.txt. El artefacto incluye su propio OpenBLAS. Conservar y verificar los avisos correspondientes a esa build. |
| PyInstaller 6.22.3 | Los metadatos declaran GPLv2 o posterior con excepción especial del empaquetador. Revisar el aviso del bootloader incluido y conservar su texto. |
| Runtime de Microsoft | Hay DLL VCRUNTIME140 y MSVCP140 provenientes del runtime de Python y de las wheels. Verificar los términos de redistribución de las versiones concretas que se incluyan. |

Para Linux y macOS se construirá localmente en cada sistema y arquitectura que se pretenda publicar. Los smoke tests del artefacto en instalaciones limpias, avisos y requisitos de firma o notarización forman parte de esa validación. WSL2 se considera entorno de desarrollo.
