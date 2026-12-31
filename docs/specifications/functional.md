# Requisitos funcionales — primera versión

Estado: requisitos de alcance establecidos, detalles de interacción propuestos. Identificadores estables para trazabilidad.

| ID | Requisito | Criterio de aceptación |
|---|---|---|
| FR-01 | Lienzo y referencias | Importar una imagen rasterizada como capa de referencia; ajustar opacidad, visibilidad, posición y escala. Zoom y pan no modifican las coordenadas del documento. |
| FR-02 | Captura de trazos | Capturar puntos ordenados de un gesto y previsualizarlo durante el dibujo. Preservar el original al aceptar una curva. |
| FR-03 | Vértices | Crear y seleccionar vértices reutilizables; elegir extremos e intermedios antes o durante el flujo de trazado. Los extremos seleccionados se respetan exactamente. |
| FR-04 | Selección por teclado | Acceder a selección de extremo inicial, final e intermedios por shortcuts; permitir cancelar, confirmar y navegar candidatos. |
| FR-05 | Ajuste asistido | Generar alternativas de rectas, Bézier, polinomios paramétricos y splines con error y restricciones comparables; no bloquear la interacción durante el ajuste. |
| FR-06 | Edición matemática | Elegir familia, cambiar parámetros y límites de complejidad, modificar controles y volver a ajustar a partir de las muestras. El usuario confirma el resultado. |
| FR-07 | Regiones | Construir un contorno cerrado a partir de sectores de bordes; agregar límites internos sin trazo visible. Un contorno abierto se detecta y no se rellena silenciosamente. |
| FR-08 | Capas | Crear, renombrar, duplicar, reordenar, ocultar, bloquear y eliminar capas; conservar referencias internas válidas al duplicar. |
| FR-09 | Outline por capa | Dibujar el contenido de una capa primero y su outline después, respetando el orden entre capas. Los límites sin trazo solo delimitan regiones. |
| FR-10 | Historial | Deshacer y rehacer operaciones confirmadas, incluidas las que afectan bordes o regiones dependientes, sin estados topológicos parciales. |
| FR-11 | Documento | Crear, abrir, guardar y reabrir el formato nativo XML, preservando curvas, referencias, regiones, capas y grabación. |
| FR-12 | PNG | Exportar la composición vectorial con tamaño configurable y fondo transparente; referencias ocultas por defecto. |
| FR-13 | SVG | Exportar curvas compatibles de forma nativa y aproximar las restantes con tolerancia explícita, respetando rellenos y orden. |
| FR-14 | Grabación y timeline | Iniciar/detener grabación; guardar secuencia temporal de confección; reproducir desde el estado inicial sin capas de referencia. |
| FR-15 | MP4 | Renderizar la reproducción a tamaño y frecuencia configurados; codificar, mostrar progreso y permitir cancelar sin dejar un archivo presentado como completo. |
| FR-16 | Operación local | Realizar edición, guardado, reproducción y exportación sin autenticación ni servicios online. |
| FR-17 | Acceso a herramientas y consola | Las herramientas de edición se invocan desde la caja de herramientas, los menús y la consola integrada con el mismo comportamiento. La consola permite seleccionar curvas por ID y elegir un extremo directamente para continuar. Guardar y reabrir conserva el ID de la curva. |

La [especificación de herramientas y comandos](commands.md) describe los flujos de consola y las propuestas de dibujo por texto y automatización local.

## Flujo de trazado propuesto

1. Seleccionar herramienta de dibujo asistido, opcionalmente asignar vértices existentes.
2. Dibujar sobre la referencia; almacenar puntos y tiempos relativos.
3. Al terminar un tramo, calcular candidatos. Un trazo puede componerse de varios tramos.
4. Elegir candidato, ajustar restricciones y parámetros; visualizar la curva y el original opcionalmente.
5. Confirmar una alternativa como una única operación deshacible o cancelar sin modificar el documento.
6. Continuar desde el extremo previo o iniciar otro tramo.

Un vértice intermedio obligatorio puede dividir el gesto en varios bordes o imponer una restricción a una única curva; decidir la semántica exacta en E02/E03. Si los vértices se mueven, recalcular o actualizar los bordes asociados conforme a una regla explícita; mostrar conflictos en lugar de romper relaciones.

## Atajos iniciales (propuesta, no definitivos)

| Tecla | Acción |
|---|---|
| V / D / N | Selección / dibujo asistido / nuevo vértice |
| S / E | Seleccionar vértice inicial / final |
| Shift + clic | Asignar vértice intermedio |
| F / B | Crear región / borde sin outline |
| Tab | Recorrer candidatos cuando su panel tenga foco |
| Enter / Esc | Confirmar / cancelar |
| Ctrl+Z / Ctrl+Shift+Z | Undo / redo |
| Ctrl+J | Duplicar selección o capa según contexto |
| Espacio + arrastrar | Pan |

No interceptar atajos de campos de texto. Proporcionar comandos en menú para acciones esenciales; diseñar remapeo y equivalentes de macOS cuando corresponda.

## Casos de aceptación end-to-end

- **Una caja de videojuego:** importar referencia, seleccionar esquinas comunes, ajustar tramos rectos y curvos, cerrar las caras mediante límites sin trazo, asignar colores, añadir outline, exportar PNG transparente.
- **Contorno orgánico:** dibujar una silueta con pulso irregular, comparar candidatos, modificar suavidad y conservar extremos; reabrir documento y cambiar la familia de curva sin recalcar.
- **Capas y grabación:** crear dos capas vectoriales, duplicar una, modificar su orden, grabar operaciones, guardar y reabrir; reproducir sin referencias y exportar un MP4.

## Pendientes de diseño

Semántica de intersecciones, huecos y contornos auto-intersectados; selección de subtramos de bordes y división de aristas; presión de tableta; estilos detallados de línea; manejo de bordes compartidos entre capas; modo histórico frente a modo de reproducción artística; opciones de recorte y resolución para exportaciones; comportamiento de cambios posteriores a una grabación.
