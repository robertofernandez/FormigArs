# Arquitectura técnica

Estado: stack principal acordado; diseño e implementación sujetos a validación mediante PoC.

## Stack

| Aspecto | Selección / estrategia |
|---|---|
| Lenguaje | Python; versión compatible con dependencias a fijar en E00 |
| Entorno | uv, pyproject.toml y uv.lock |
| GUI | PySide6 / Qt 6; comenzar con Qt Widgets y evaluar QGraphicsView/QGraphicsScene |
| Renderizado | QPainter, QPainterPath, QImage; backend reemplazable |
| Matemática | NumPy, SciPy |
| Geometría avanzada | Shapely/GEOS como candidato, no dependencia obligatoria inicial |
| XML | ElementTree o lxml, validación XSD posterior |
| Video | FFmpeg externo, con configuración/licencias revisadas |
| Experimentos | JupyterLab, Matplotlib |
| Tests | pytest y pytest-qt; Ruff y tipado estático |
| Packaging | evaluar pyside6-deploy/Nuitka y PyInstaller |
| CI | GitHub Actions; pruebas por plataforma y artefactos verificables |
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

## Seguridad y mantenimiento

No ejecutar código embebido en documentos. Limitar entradas, expansión ZIP y tamaños de exportación; validar relaciones. No almacenar rutas privadas absolutas innecesariamente ni cargar archivos remotos. Prevenir pérdidas con escritura atómica y pruebas de round-trip. Mantener librerías y licencias inventariadas, separar componentes de distribución, documentar cambios incompatibles mediante ADR.
