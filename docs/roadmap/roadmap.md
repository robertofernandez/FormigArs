# Roadmap de FormigArs

Documento vivo · actualizado el 31/12/2026

El usuario confirmó la validación de E00 y autorizó iniciar E01. La evidencia de E00 conserva el alcance de las verificaciones registradas.

| Épica | Objetivo | Dependencias | Estado |
|---|---|---|---|
| E00 | Fundación y validación técnica | — | Validada para iniciar E01 |
| E01 | Espacio de dibujo | E00 | En curso |
| E02 | Motor de curvas | E00, E01 | Pendiente |
| E03 | Edición geométrica | E02 | Pendiente |
| E04 | Regiones y capas | E03 | Pendiente |
| E05 | Persistencia nativa | E04 | Pendiente |
| E06 | Exportación de imágenes | E04, E05 | Pendiente |
| E07 | Grabación y video | E03, E05, E06 | Pendiente |
| E08 | Release libre | E00–E07 | Pendiente |

## E00 — Fundación y validación técnica
- E00-S01 · En validación. Entorno local reproducible con Python 3.12, uv.lock, estructura src, pytest, Ruff, mypy y build de Python verificados en Windows. Según ADR-009, la regresión se ejecuta localmente antes de cada commit con tools/test-regression.cmd en Windows. La validación de otras plataformas queda pendiente.
- E00-S02 · Completada. Laboratorio ejecutado con recta, Bézier cúbica y spline, muestras sintéticas deterministas y registro de error y tiempo. Depende del entorno de S01.
- E00-S03 · Completada para la PoC en Windows. Dibujo, zoom, desplazamiento, ajuste asíncrono y descarte de resultados obsoletos verificados. Usa el motor puro de S02 y conserva las muestras capturadas.
- E00-S04 · En validación. Benchmark reproducible sobre escena de estrés, con medidas internas de captura, pintura y ajuste. Depende de S03. Mantener Qt Widgets/QGraphicsView en la siguiente iteración experimental según la evidencia registrada en docs/roadmap/e00-evidence.md.
- E00-S05 · En validación. Empaquetado experimental en Windows con PyInstaller y revisión inicial de componentes y licencias. Depende de S03 y de la evaluación técnica de S04. Queda por probar en una máquina limpia.
- Salida: entorno reproducible, prueba de concepto ejecutable con evidencias y ADR refinados; no un editor completo.

## E01 — Espacio de dibujo
- E01-S01 · Completada en Windows. Lienzo de documento con origen estable, captura de coordenadas fraccionarias, zoom bajo el puntero y desplazamiento con botón medio. Las pruebas verifican que la navegación conserva las muestras y la geometría de los trazos. Smoke test y benchmark nativos registrados en docs/architecture.md. El zoom de la escena de estrés supera el presupuesto de rendimiento propuesto.
- E01-S02: importar referencia, posición/escala, opacidad, bloqueo y ocultación.
- E01-S03: captura de gesto y previsualización fluida; puntos y tiempos originales.
- E01-S04: arquitectura básica de herramientas y comandos, invocación compartida desde caja de herramientas, menús y consola, identidad y pruebas GUI. FR-17.
- Salida: trazar sobre referencias sin bloquear el hilo de interfaz.

## E02 — Motor de curvas
- E02-S01: contratos e implementación de rectas, Bézier cuadrática y cúbica con extremos fijados.
- E02-S02: ajustes de splines, polinomios paramétricos y evaluación de arcos.
- E02-S03: regularización, restricciones, métricas comparables, manejo de degeneración.
- E02-S04: candidatos asíncronos, explorador de parámetros, aceptar/cancelar y descarte obsoleto.
- Salida: el usuario elige y modifica una curva válida sin perder el trazo original.

## E03 — Edición geométrica
- E03-S01: vértices y bordes reutilizables, snapping, selección directa de extremos para continuar una curva y selección de curvas por ID en la consola.
- E03-S02: selección intermedia, división de bordes y restricciones de unión.
- E03-S03: edición de parámetros y geometría, detección de conflictos y undo/redo.
- E03-S04: shortcuts configurables y flujos de selección accesibles.
- Salida: contorno compuesto con topología consistente, vértices compartidos y acciones reversibles.

## E04 — Regiones y capas
- E04-S01: límites sin trazo, ciclos cerrados y validación de regiones.
- E04-S02: estilos de relleno, outline y orden interno por capa.
- E04-S03: crear, duplicar, eliminar, reordenar, renombrar, bloquear y ocultar capas.
- E04-S04: demo de asset de videojuego con regiones, referencias y composición.
- Salida: ilustración completa, sin bordes invisibles renderizados indebidamente ni relaciones rotas.

## E05 — Persistencia nativa
- E05-S01: aprobar formato XML, contenedor, versión y esquema.
- E05-S02: guardar/abrir documento, curvas, muestras, estilos y referencias.
- E05-S03: round-trip, validación semántica, archivos malformados y recuperación ante fallo.
- Salida: reconstrucción fiel de documentos editables, sin pérdida silenciosa.

## E06 — Exportación de imágenes
- E06-S01: render offscreen y exportación PNG, transparencia y resolución.
- E06-S02: SVG exacto cuando corresponda y aproximación adaptativa con tolerancia.
- E06-S03: QA de rellenos, outline, capas, selección de contenido y resolución.
- Salida: assets utilizables en producción 2D sin referencias por defecto.

## E07 — Grabación y video
- E07-S01: estado inicial, grabar/detener y registro versionado de operaciones.
- E07-S02: timeline, reproducción sin referencia y control temporal.
- E07-S03: exportación MP4 mediante frames offscreen y FFmpeg.
- E07-S04: guardar/reabrir grabación; QA de undo, cancelación y secuencia reproducible.
- Salida: video exportable que muestra la confección del dibujo, sin depender de grabar la pantalla.

## E08 — Primera distribución libre
- E08-S01: manual, ejemplos autorizados, identidad visual, accesibilidad y onboarding.
- E08-S02: empaquetado multiplataforma según soporte real; smoke tests, licencias y manifiestos.
- E08-S03: beta pública, correcciones, release gratuita con fuente correspondiente.
- Salida: release V1 reproducible, instalable, documentada y gratuita. Publicar Linux/macOS cuando hayan pasado QA; no anunciar soporte sin prueba.

## Decisiones abiertas
- Backend gráfico definitivo, formatos de empaquetado y alcance de plataformas para la primera publicación.
- Familias exactas, parametrización, scoring, restricciones y continuidad.
- Selección de sectores, intersecciones, huecos, propiedad de vértices y reglas al moverlos.
- Formato ZIP, extensión, XSD y versión de archivos.
- Semántica de grabación, modos de reproducción, codecs y opciones de video.
- Logo de hormiga, paleta e identidad final. Confirmar GPL-3.0-only frente a GPL-3.0-or-later.

## Evolución posterior
Simetría, herramientas geométricas, detección de bordes, degradados/texturas, reutilización de símbolos, spritesheets y animación. Evaluar una CLI local sobre los casos de uso de edición y persistencia para automatización por lotes, scripts y agentes. Evaluar distribución paga únicamente si la adopción lo justifica.
