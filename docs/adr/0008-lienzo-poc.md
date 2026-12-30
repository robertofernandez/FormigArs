# ADR-008 — Backend de la prueba de concepto

- Fecha: 30/12/2026
- Estado: Decisión provisional para continuar la validación.

Qt Widgets con QGraphicsView/QGraphicsScene se mantiene como backend de la PoC. QThreadPool ejecuta el ajuste después del gesto. Cada solicitud lleva la generación del trazo, y el hilo de UI descarta resultados de generaciones anteriores. La geometría de prueba se agrupa en paths de Qt y el ajuste se mantiene independiente del adaptador.

En Windows, el p95 interno medido sobre 10 000 segmentos y 20 capas fue de 3,097 ms desde el evento sintético hasta el retorno de la pintura síncrona. No se hizo una comparación cuantitativa con otros backends. Se deja abierta la elección definitiva hasta medir el viewport durante interacción real y validar las plataformas objetivo. Los datos y límites de la medición están en la [evidencia de E00](../roadmap/e00-evidence.md).
