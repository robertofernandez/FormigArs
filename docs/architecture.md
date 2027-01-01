# Arquitectura técnica

Estado: stack principal acordado; diseño e implementación sujetos a validación mediante PoC.

## Stack

| Aspecto | Selección / estrategia |
|---|---|
| Lenguaje | Python 3.12 para E00 |
| Entorno | uv, pyproject.toml, uv.lock y setuptools |
| GUI | PySide6-Essentials / Qt 6; PoC con Qt Widgets y QGraphicsView/QGraphicsScene |
| Renderizado | QPainter, QPainterPath, QImage; backend reemplazable |
| Matemática | NumPy, SciPy |
| Geometría avanzada | Shapely/GEOS como candidato, no dependencia obligatoria inicial |
| XML | ElementTree o lxml, validación XSD posterior |
| Video | FFmpeg externo, con configuración/licencias revisadas |
| Experimentos | JupyterLab, Matplotlib |
| Tests | pytest y pytest-qt; Ruff y mypy |
| Packaging | evaluar pyside6-deploy/Nuitka y PyInstaller |
| Regresión | Ejecución local antes del commit con pytest/pytest-qt y smoke test del lienzo. Ver [ADR-009](adr/0009-regresion-local.md) |
| Optimización futura | profiling primero; vectorización, cachés, workers y, si se justifica, C++ con pybind11 |

## Límites de módulos y estructura objetivo

    src/formigars/
      domain/           # Documento, topología, estilos, capas
      curves/           # Modelos, ajustes, restricciones, métricas
      geometry/         # Selección espacial, ciclos, operaciones geométricas
      application/      # Casos de uso, herramientas, comandos e historial
      desktop/          # UI PySide6, input, shortcuts
      rendering/        # Adaptador Qt, cachés y render offscreen
      persistence/      # Formato XML, contenedor, validación y migraciones
      timeline/         # Grabación y reconstrucción temporal
      export/           # PNG, SVG, MP4
    tests/
      unit/
      integration/
      gui/
      performance/
    experiments/curve_fitting/
    samples/
    tools/
    docs/

No se requiere crear directorios vacíos anticipadamente. El dominio, motor matemático y casos de uso deben poder probarse sin GUI. Los adaptadores conocen modelos del núcleo, no al revés. Evitar dependencias circulares y abstraer únicamente puntos de sustitución reales.

## Topología y dibujo

En E01-S01, el lienzo inicial mide 800 × 600 unidades de documento y tiene origen arriba a la izquierda, con X creciente hacia la derecha e Y hacia abajo. QGraphicsScene usa esas mismas coordenadas. El viewport aplica el desplazamiento y el zoom, y las posiciones del puntero se convierten mediante la transformación inversa antes de capturar un punto. La conversión conserva las fracciones de unidad.

El lienzo visible funciona como referencia de los límites del documento. El zoom va de 12,5 % a 800 % y se centra en la posición del puntero dentro del margen de navegación y de la resolución de las barras de desplazamiento de Qt. El tamaño inicial es un valor del editor. Las reglas de recorte y exportación se definirán en sus historias correspondientes.

Usar un grafo geométrico por documento o capa (alcance exacto pendiente). Cada borde conecta vértices; cada región referencia aristas orientadas. Si dos regiones comparten un borde, se modifica una sola definición geométrica. Las capas se componen desde abajo hacia arriba; primero contenido/rellenos y después outline de la misma capa. Un límite de relleno no genera línea visible; evaluar costuras por antialiasing entre regiones contiguas.

Las curvas se almacenan matemáticamente y generan primitivas gráficas o aproximaciones a demanda. La discretización es una representación derivada con tolerancia explícita y caché invalidable por versión de geometría y resolución. Evitar un objeto Qt por muestra; agrupar geometrías cuando reduzca overhead.

## Responsividad y concurrencia

- Hilo principal: captura, modificación del documento, dibujo del trazo provisional, interacción y presentación de resultados.
- Workers (QThreadPool/QRunnable como propuesta): cálculo de candidatos sobre snapshots inmutables. Señales al hilo principal; resultados etiquetados con generación y versión para descartar solicitudes obsoletas.
- Si una operación Python mantiene el GIL y afecta la UI, evaluar un proceso persistente o implementación nativa, justificando el cambio.
- Evitar recalcular todas las curvas y redibujar todas las capas en cada evento.
- Debounce para ajustes de controles, caché por geometría y región, y cancelación cooperativa o descarte de resultados.
- Previsualizar resultados rápidos primero, reservar optimizaciones costosas para segundo plano.

## Comandos e historial

Las operaciones confirmadas son comandos con identidad; se aplican atómicamente y se validan precondiciones. Undo/redo restaura topología, estilos y relaciones. Diseñar eventos persistibles con parámetros definitivos, no instrucciones que dependan de recalcular un ajuste o de tiempos de CPU. El historial de edición y el timeline no son necesariamente la misma estructura.

La caja de herramientas, los menús y la consola integrada invocan un mismo caso de uso con argumentos tipados. Cada adaptador recoge la entrada de su interfaz. La consola convierte el texto a argumentos y puede pedir una selección en el lienzo. La capa de aplicación resuelve las referencias contra el documento activo, valida precondiciones y aplica la edición de forma atómica. Una futura CLI local podrá invocar los casos de uso aptos para ejecución sin interfaz y requerirá argumentos explícitos. Véase la [especificación de herramientas y comandos](specifications/commands.md).

## Grabación

Registrar estado inicial, eventos ordenados, marcas de tiempo relativas monotónicas y muestras de gesto si se necesita reproducción progresiva. Al reproducir, reconstruir un estado separado del documento editable y excluir referencias. Definir qué hace undo durante grabación y cómo afectan los cambios posteriores. Renderizar frames offscreen, alimentar FFmpeg y verificar resultado. No capturar pantalla ni depender de la velocidad de reproducción en vivo. Sin audio obligatorio.

## Exportación

PNG mediante QImage/render offscreen. SVG con exportador propio: usar primitivas exactas cuando sea posible (recta, Bézier, arco; spline cúbica polinómica por tramos), aproximación adaptativa para otras familias. Verificar error geométrico máximo estimado o garantizado según método; informar límites de aproximación. Video MP4 con FFmpeg en ejecución externa; validar resolución, fps, codec y cancelación.

## Objetivos iniciales de rendimiento (hipótesis)

| Prueba | Objetivo propuesto |
|---|---|
| Captura y presentación durante dibujo/zoom/pan | 60 FPS; presupuesto de 16,67 ms/frame |
| Latencia interna input → actualización de preview | p95 ≤ 16 ms, medir separadamente de latencia de pantalla |
| Documento de estrés | 10.000 segmentos, 20 capas, referencia 4096×4096 |
| Ajuste sencillo | p95 < 50 ms sobre fixture definido |
| Varios candidatos sencillos | p95 < 200 ms; sin bloquear GUI |
| Ajuste complejo | Asíncrono; cancelación o descarte obsoleto |
| Grabación activa | Sin degradación apreciable; cuantificar con y sin grabación |
| Exportación inicial | PNG 4096×4096; video a fps/resolución configurables |

Los valores no son benchmarks ni garantías. E00/E01 fijarán hardware, sistema, escala de zoom, tipos de curvas, puntos por gesto, número de repeticiones y metodología; registrar p50/p95/p99, frames lentos y memoria. Probar en build real, no solo modo headless. Distinguir procesamiento interno, presentación y latencia total. Antes de migrar a C++ medir dónde ocurre el cuello de botella.

En E01-S01 se ejecutó `python tools/benchmark_canvas.py` con Qt nativo de Windows sobre el [equipo de E00](roadmap/e00-evidence.md#benchmark-de-lienzo-s04). Se mantuvo la escena de 20 capas, 10 000 segmentos y una referencia de 4096 × 4096 con viewport de 941 × 621 y escala de dispositivo 1. El desplazamiento alternó 20 píxeles y el zoom alternó 1× y 1,2× bajo un puntero fijo.

| Evento hasta fin de pintura síncrona | p50 (ms) | p95 (ms) | p99 (ms) | Muestras sobre 16,67 ms |
|---|---:|---:|---:|---:|
| Dibujo | 1,769 | 2,938 | 3,687 | 0 / 1990 |
| Desplazamiento | 2,264 | 3,565 | 3,848 | 0 / 100 |
| Zoom | 11,868 | 20,940 | 22,398 | 50 / 100 |

El zoom de la escena de estrés excedió el presupuesto propuesto en la mitad de las muestras. Este control cubre procesamiento y pintura interna en la máquina de referencia. La cadencia y la latencia de presentación quedan pendientes. El smoke test nativo pasó y verificó la pintura del lienzo y el espacio exterior. También pasaron 12 pruebas automatizadas, cinco de ellas de GUI.

## Seguridad y mantenimiento

No ejecutar código embebido en documentos. Limitar entradas, expansión ZIP y tamaños de exportación; validar relaciones. No almacenar rutas privadas absolutas innecesariamente ni cargar archivos remotos. Prevenir pérdidas con escritura atómica y pruebas de round-trip. Mantener librerías y licencias inventariadas, separar componentes de distribución, documentar cambios incompatibles mediante ADR.
