# FormigArs

**Ilustración asistida. Creatividad humana, precisión matemática.**

FormigArs es un proyecto de software libre para la creación de ilustraciones y recursos gráficos. Busca facilitar que cualquier persona pueda materializar sus ideas visuales sin depender exclusivamente de su pulso o de su destreza manual.

Su identidad visual estará representada por una hormiga, símbolo de la construcción paciente, metódica y creativa. El nombre combina raíces relacionadas con la forma, el arte y la hormiga.

> Estado: lienzo de E01 en desarrollo.

## Qué propone

- Calcar imágenes de referencia sobre un lienzo multicapa.
- Transformar trazos a mano alzada en curvas matemáticas editables.
- Elegir alternativas de ajuste, equilibrando fidelidad, suavidad y complejidad.
- Conectar vértices existentes y definir vértices intermedios obligatorios.
- Crear regiones cerradas con contornos visibles y límites sin trazo.
- Organizar capas, contornos y rellenos.
- Grabar y reproducir la construcción de una obra sin mostrar las referencias.
- Exportar PNG con transparencia, SVG y videos MP4.
- Guardar documentos en un formato nativo basado en XML.

FormigArs no busca reemplazar al artista ni automatizar todas sus decisiones. El usuario elige, edita y confirma el resultado de cada ajuste.

## Tecnología prevista

Python, PySide6 (Qt 6), NumPy, SciPy y uv. El motor matemático será independiente de la interfaz, con un laboratorio de experimentación en Jupyter. Se validará la fluidez antes de consolidar el diseño del lienzo.

El objetivo es una aplicación local y multiplataforma. Windows será la primera plataforma de validación propuesta; Linux y macOS forman parte del objetivo. No será necesario instalar Python para usar las futuras distribuciones empaquetadas.

## Documentación

- [Visión del producto](docs/vision.md)
- [Requisitos funcionales](docs/specifications/functional.md)
- [Motor matemático](docs/specifications/curve-engine.md)
- [Formato nativo](docs/specifications/native-format.md)
- [Arquitectura técnica](docs/architecture.md)
- [Guía HTML del código](docs/code-guide.html)
- [Herramientas, consola y propuesta de CLI](docs/specifications/commands.md)
- [Configuración del entorno](docs/setup.html)
- [Roadmap (HTML)](docs/roadmap/index.html) · [fuente Markdown](docs/roadmap/roadmap.md)
- [Decisiones arquitectónicas](docs/adr/index.md)
- [Licencias y distribución](docs/distribution.md)
- [Contribuir](CONTRIBUTING.md)

## Licencia

FormigArs se distribuye bajo la **GNU General Public License, versión 3** (SPDX: GPL-3.0-only). Véase [LICENSE](LICENSE) para el texto íntegro de la licencia.

La distribución oficial será inicialmente gratuita. Una eventual versión paga en Steam u otros canales se evaluará si el proyecto alcanza una adopción que lo justifique.

La licencia del programa no impone automáticamente su licencia a las obras producidas con él. Los usuarios podrán usar sus propias creaciones incluso comercialmente, respetando los derechos sobre los materiales de terceros utilizados.

## Desarrollo

Desde la raíz del repositorio, con uv instalado, sincronizá el entorno y abrí la PoC del lienzo.

```sh
uv sync --locked
uv run --locked python -m formigars
```

Antes de cada commit, ejecutá las pruebas de regresión y el smoke test del lienzo. En Windows, desde la raíz del repositorio:

```powershell
.\tools\test-regression.cmd
```

La [guía del entorno](docs/setup.html#checks) incluye los comandos individuales.
