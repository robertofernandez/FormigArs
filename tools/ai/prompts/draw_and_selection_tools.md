# FormigArs — Diseño e implementación de herramientas de dibujo y selección

## 1. Contexto y documentación existente

Continuamos el desarrollo de FormigArs sobre la implementación
actual y las decisiones arquitectónicas ya documentadas.

Leé AGENTS.md y la documentación relevante del proyecto.
Consultá el código existente en la medida necesaria para diseñar
la integración de las nuevas funcionalidades.

Utilizá la documentación existente como referencia principal,
evitando repetir relevamientos y análisis ya realizados.

Si encontrás inconsistencias entre la documentación y la
implementación, señalalas cuando afecten a esta tarea.

El objetivo del modo PLAN es diseñar la incorporación de las
nuevas funcionalidades y resolver las decisiones arquitectónicas
y matemáticas pendientes.

Priorizá propuestas concretas, extensibilidad y simplicidad.
Evitá abstracciones especulativas y etapas administrativas
que no aporten funcionalidad al proyecto.

Incluí las pruebas y la actualización de la documentación
como parte de cada etapa de desarrollo.

## 2. Objetivo arquitectónico general

FormigArs será una aplicación de dibujo vectorial asistido que permitirá
capturar trazos realizados por el usuario y transformarlos en
representaciones matemáticas editables.

La arquitectura deberá contemplar el crecimiento futuro hacia:

- Diferentes algoritmos de aproximación de curvas.
- Curvas polinómicas, splines y otras representaciones paramétricas.
- Aproximaciones que minimicen el error con una cantidad limitada
  de parámetros.
- Diferentes estrategias de segmentación.
- Restricciones geométricas entre curvas.
- Edición de vértices finales e intermedios.
- Edición de puntos de control.
- Selección múltiple.
- Reajuste matemático de curvas existentes.
- Capas.
- Agrupación de objetos.
- Rellenos por sectores.
- Bordes invisibles utilizados para delimitar rellenos.
- Outlines por capa.
- Persistencia futura de documentos.
- Shortcuts configurables.
- Undo y Redo.

Estos elementos representan objetivos de extensibilidad.

No deben implementarse todos en esta etapa ni utilizarse como justificación
para incorporar abstracciones innecesarias.

Priorizar una arquitectura simple, modular, testeable e incremental.

Evitar tanto el acoplamiento excesivo como la sobreingeniería.

## 3. Sistema de herramientas

Diseñar un sistema de herramientas seleccionables desde una botonera
o toolbar.

Inicialmente deberá contemplar:

1. Single Curve.
2. Functional Curve.
3. Adaptive Curve.
4. Select.

La herramienta seleccionada determina cómo se interpretan los eventos
de interacción sobre el lienzo.

Debe existir un mecanismo centralizado para:

- Registrar herramientas.
- Activar una herramienta.
- Desactivar una herramienta.
- Consultar la herramienta activa.
- Mostrar sus opciones.
- Asociar shortcuts.
- Cancelar una operación en curso.
- Gestionar el cursor correspondiente.
- Gestionar previsualizaciones temporales.
- Evitar que varias herramientas procesen simultáneamente el mismo
  evento de dibujo.

Evaluar una arquitectura basada en conceptos equivalentes a:

- Tool
- ToolManager
- ToolContext
- DrawingTool
- SelectionTool
- ToolOptions
- ToolRegistry

Los nombres son orientativos.

Adaptarlos a las convenciones y estructura reales del proyecto.

Evitar que las herramientas tengan dependencias directas innecesarias
sobre ventanas, widgets concretos o detalles internos del renderer.

Analizar si conviene implementar las herramientas de dibujo como
clases diferentes o como configuraciones de una misma herramienta
con distintas estrategias intercambiables.

Justificar la alternativa recomendada.

## 4. Interfaz gráfica

Proponer una evolución de la interfaz actual que incluya:

### 4.1. Toolbar de herramientas

Una botonera con herramientas mutuamente seleccionables.

Debe permitir identificar claramente:

- Herramienta activa.
- Herramientas disponibles.
- Herramientas deshabilitadas.
- Nombre de la herramienta.
- Shortcut asociado mediante tooltip.

Contemplar inicialmente botones con iconos simples y distinguibles.

Evaluar una disposición vertical lateral para las herramientas y una
barra superior horizontal para las opciones contextuales, considerando
la estructura actual de la aplicación y el aprovechamiento del lienzo.

No realizar todavía un rediseño visual completo.

### 4.2. Panel de opciones contextuales

Las opciones visibles deben depender de la herramienta activa y,
cuando corresponda, de los objetos seleccionados.

Evitar implementar un panel monolítico con lógica condicional creciente
para todas las herramientas futuras.

Evaluar mecanismos que permitan definir y reutilizar grupos de opciones
compartidas.

Por ejemplo:

- Appearance
- Reference Stroke
- Start Constraint
- End Constraint
- Fitting
- Segmentation
- Selection

Las opciones comunes deben reutilizar sus componentes y modelos de
configuración.

Proponer cómo sincronizar los valores mostrados en la interfaz con
el estado de las herramientas y la selección.

## 5. Herramienta Single Curve

Esta herramienta debe conservar el comportamiento de dibujo individual
que existe actualmente en FormigArs.

El flujo esperado es:

1. El usuario presiona el botón principal del mouse o apoya el pen.
2. Se comienza a capturar el trazo.
3. Se registran los puntos durante el movimiento.
4. Se presenta la referencia visual correspondiente.
5. El usuario suelta el botón o levanta el pen.
6. Se calcula y confirma una única curva según el algoritmo de ajuste correspondiente.
7. La curva pasa a formar parte del documento.

Un trazo completo debe producir una única curva.

Analizar cómo preservar la implementación actual y extraer los componentes reutilizables por otras herramientas.

Contemplar:

- Cancelación mediante Escape.
- Pérdida de foco.
- Interrupción de eventos.
- Cambio de herramienta durante un trazo.
- Trazos demasiado cortos.
- Puntos repetidos.
- Fallos de convergencia matemática.
- Alternancia entre mouse y pen.
- Prevención de eventos duplicados producidos por dispositivos que emulan eventos del mouse.

No introducir cambios en el algoritmo matemático actual sin identificar previamente sus ventajas, riesgos y diferencias de comportamiento.

## 6. Opciones de apariencia y referencia

Las herramientas de dibujo compartirán inicialmente las siguientes opciones.

### 6.1. Reference Stroke Alpha
Esta es sólo para las que utilicen trazo base manual.
Permite controlar la transparencia del trazo original realizado por
el usuario, que servirá como referencia visual para comparar el trazo
capturado con la curva calculada.

Características:

- Valor global de visualización durante la sesión.
- Interfaz mediante slider y, si resulta conveniente, valor numérico.
- Rango de 0% a 100%.
- Los cambios deben reflejarse inmediatamente sobre las referencias disponibles.
- No debe ser una propiedad individual de cada curva.
- No debe modificar el resultado matemático del ajuste.
- No debe formar parte del historial de edición del documento.
- No debe marcar el documento como modificado.
- No deberá guardarse dentro del futuro archivo del documento.

El trazo original de referencia deberá considerarse inicialmente información transitoria.

Al cerrar y volver a abrir un documento no se recuperará esa referencia, salvo que posteriormente se defina otra política al diseñar el formato de archivo.

Separar conceptualmente:

- Las muestras originales capturadas.
- Su representación visual.
- La configuración global de transparencia.
- La geometría definitiva de la curva.

Analizar cómo asociar temporalmente las muestras originales con las
curvas correspondientes, incluyendo su comportamiento ante eliminación,
Undo/Redo y modificaciones posteriores.

Los trazos originales irán desapareciendo, en un tiempo configurable, tanto con una configuración inicial como en un menú que permita que el usuario lo configure.

No implementar todavía un formato de archivo.

### 6.2. Stroke Color

Color del trazo vectorial.

Debe:

- Poder configurarse antes de comenzar a dibujar.
- Aplicarse a las nuevas curvas.
- Ser una propiedad editable de las curvas existentes.
- Poder modificarse mediante la herramienta de selección.
- Permitir modificaciones sobre múltiples curvas seleccionadas.

Separar el color utilizado por defecto para nuevas curvas del color
de las curvas existentes.

### 6.3. Stroke Width

Grosor del trazo vectorial.

Debe:

- Poder configurarse antes de dibujar.
- Ser una propiedad individual de cada curva.
- Poder modificarse mediante selección.
- Permitir edición múltiple.
- Mantener un comportamiento coherente con el zoom.

Proponer una política de unidades para el grosor, preferentemente
en coordenadas del documento, diferenciándolo de los grosores
de elementos auxiliares de la interfaz.

### 6.4. Modelo de estilo

Evaluar la conveniencia de introducir una estructura reutilizable
equivalente a StrokeStyle.

Debe permitir extender las propiedades visuales en el futuro con:

- Opacidad del trazo definitivo.
- Patrones de línea.
- Variaciones de grosor.
- Otros atributos gráficos.

No implementar todavía estas propiedades adicionales.

Evitar que los cambios en el estilo por defecto alteren accidentalmente
las curvas ya creadas.

## 7. Restricciones geométricas de inicio y fin

Cada herramienta de dibujo deberá poder configurar restricciones
independientes para el inicio y el final de la curva.

En la interfaz deben contemplarse dos grupos:

- Start Constraint.
- End Constraint.

Cada extremo podrá tener una configuración diferente.

Las restricciones iniciales son las siguientes.

### 7.1. Free

El extremo no tiene restricciones geométricas adicionales.

Es el comportamiento libre convencional.

### 7.2. Endpoint

El extremo debe coincidir con un vértice inicial o final de otra
curva existente.

Analizar:

- Detección de candidatos.
- Distancia de snapping.
- Elección entre múltiples candidatos.
- Previsualización del candidato.
- Coincidencia geométrica exacta.
- Posibilidad futura de compartir un mismo vértice topológico.

### 7.3. Smooth

Cuando se produce un empalme con otra curva, ambas deben compartir
la dirección tangente en el punto de unión.

El objetivo inicial es continuidad geométrica G1.

No exigir continuidad paramétrica C1 salvo que exista una razón
matemática o funcional para hacerlo.

Contemplar:

- Empalmes entre extremos iniciales y finales.
- Orientación de las curvas.
- Dirección correcta de las tangentes.
- Prevención de cúspides no deseadas.
- Tangentes verticales.
- Derivadas nulas o degeneradas.
- Curvas con representaciones matemáticas diferentes.

Utilizar formulaciones vectoriales cuando corresponda.

Evitar representar la condición exclusivamente mediante la igualdad
de pendientes escalares.

### 7.4. Perpendicular

La dirección tangente de la nueva curva debe ser perpendicular
a la dirección tangente de la curva objetivo en el punto de contacto.

La condición matemática puede expresarse mediante el producto
escalar de los vectores tangentes.

Contemplar:

- Contacto con extremos.
- Contacto con puntos interiores.
- Vértices con varias curvas incidentes.
- Selección de la curva que define la dirección de referencia.
- Tangentes degeneradas.
- Tolerancias numéricas.

### 7.5. Contact

Representa una curva apoyada sobre otro elemento geométrico.

El extremo debe tocar un vértice o un punto de otra curva sin
atravesar localmente la geometría objetivo.

Se propone el nombre Contact y el concepto matemático de contacto
unilateral.

No debe exigirse tangencia como condición general.

Por ejemplo, una curva puede terminar sobre otra formando un ángulo
de 45 grados.

Debe analizarse cómo definir correctamente:

- Coincidencia del punto de contacto.
- Aproximación desde uno de los lados de la curva objetivo.
- Prevención de atravesamientos locales.
- Contacto sobre puntos interiores.
- Contacto sobre vértices.
- Contacto en esquinas o uniones con múltiples ramas.
- Casos donde el usuario haya sobrepasado ligeramente el objetivo.
- Posible recorte o reajuste del tramo.
- Diferencia entre contacto geométrico y contacto visual considerando
  el grosor del trazo.

Proponer una definición matemática precisa y explicar las limitaciones
en los casos ambiguos.

El comportamiento inicial deberá referirse a la geometría central
de la curva, dejando la expansión por grosor como una decisión futura
a menos que el análisis justifique otra alternativa.

### 7.6. Composición de restricciones

No asumir que todas estas opciones deben representarse internamente
mediante un único enum mutuamente excluyente.

Analizar la separación entre:

- Tipo de objetivo geométrico.
- Condición de posición.
- Condición de orientación.
- Condición de contacto o no atravesamiento.
- Política de búsqueda y snapping.

Por ejemplo, deberían poder representarse conceptualmente:

- Endpoint + Smooth.
- Endpoint + Perpendicular.
- Interior Point + Perpendicular.
- Interior Point + Contact.

La primera versión de la interfaz puede presentar presets simples,
si eso mejora la usabilidad.

La arquitectura debe permitir futuras combinaciones sin tener que
reescribir el sistema de restricciones.

Evaluar también cómo agregar nuevas restricciones en el futuro:

- Tangent.
- Parallel.
- Horizontal.
- Vertical.
- Fixed Angle.
- Curvature Continuity.
- Symmetry.

No implementarlas en esta etapa.

### 7.7. Política de aplicación

Analizar y proponer el comportamiento adecuado para:

- No encontrar un candidato válido.
- Encontrar varios candidatos.
- Encontrar restricciones incompatibles.
- No poder satisfacer simultáneamente las restricciones de ambos
  extremos.
- Obtener un ajuste con un error excesivo.
- Cancelar una restricción durante el dibujo.
- Aplicar restricciones obligatorias u opcionales.

Distinguir entre:

- Snapping interactivo.
- Restricciones aplicadas durante el ajuste matemático.
- Relaciones geométricas persistentes entre objetos.

Evaluar cuál debería ser el alcance de la primera implementación
y cómo evolucionar posteriormente hacia relaciones persistentes.

Evitar introducir prematuramente un solver geométrico global si
las necesidades iniciales pueden resolverse de manera más simple.

## 8. Herramienta Select

Permite seleccionar curvas existentes para inspeccionar y modificar
sus propiedades.

### 8.1. Selección por click

Al hacer click cerca de una curva debe seleccionarse la curva
correspondiente.

Contemplar:

- Hit testing sobre la curva.
- Tolerancia de selección configurable.
- Independencia razonable respecto del nivel de zoom.
- Grosor visual de la curva.
- Curvas superpuestas.
- Prioridad según orden de dibujo.
- Selección de la curva más cercana.
- Click sobre espacio vacío para deseleccionar.

Evitar depender exclusivamente de la bounding box de la curva.

Evaluar una estrategia de búsqueda mediante bounding boxes y
una segunda etapa de evaluación geométrica más precisa.

### 8.2. Selección rectangular

Permitir arrastrar sobre el lienzo para crear un rectángulo
de selección.

Inicialmente se desea seleccionar las curvas completamente
contenidas dentro del rectángulo.

Evaluar la posibilidad de incorporar también selección por
intersección, mediante modificadores o dirección del arrastre.

Distinguir correctamente entre:

- Curvas completamente contenidas.
- Curvas parcialmente contenidas.
- Curvas que intersectan el rectángulo.
- Curvas cuya bounding box intersecta el rectángulo pero cuya
  geometría no lo hace.

### 8.3. Selección múltiple

Proponer convenciones coherentes para:

- Agregar elementos a la selección.
- Quitar elementos.
- Alternar selección.
- Seleccionar todo.
- Deseleccionar.
- Cancelar una operación.

Considerar Shift, Ctrl y Escape, respetando las convenciones
existentes del proyecto.

### 8.4. Edición de propiedades

Cuando haya curvas seleccionadas, permitir editar:

- Color.
- Grosor.

Cuando la selección contenga curvas con diferentes valores,
la interfaz deberá representar correctamente el estado mixto.

Modificar una propiedad no debe sobrescribir accidentalmente
las demás propiedades de la selección.

Una modificación sobre múltiples curvas debe constituir una
única operación lógica de Undo/Redo.

### 8.5. Representación visual

Proponer mecanismos para distinguir:

- Hover.
- Curvas seleccionadas.
- Vértices.
- Puntos de control.
- Rectángulo de selección.
- Candidatos de snapping.

Los elementos auxiliares deben ser independientes del estilo
real de las curvas.

No deben alterar el documento ni formar parte de la futura
exportación de imágenes.

Preparar la arquitectura para futuras herramientas de edición
de vértices y puntos de control, sin implementarlas en esta etapa.

### 8.6. Selección de vértices

La herramienta de selección deberá permitir seleccionar vértices
existentes y definir nuevos vértices sobre las curvas.

Se contemplan inicialmente los siguientes tipos de vértices:

- Endpoint: vértice correspondiente al inicio o final de una curva.
- Intersection: vértice correspondiente al cruce de dos o más curvas.
- Intermediate: vértice creado por el usuario en un punto interior
  de una curva.

#### Selección de vértices existentes

Al posicionar el cursor suficientemente cerca de un vértice,
deberá presentarse una indicación visual que permita anticipar
su selección.

La selección de un vértice tendrá prioridad sobre la selección
de la curva cuando ambos se encuentren dentro de la tolerancia
de selección correspondiente.

Contemplar:

- Vértices pertenecientes a una única curva.
- Vértices compartidos por varias curvas.
- Intersecciones entre curvas.
- Intersecciones de una curva consigo misma.
- Vértices coincidentes en posición pero topológicamente independientes.
- Selección múltiple de vértices.

#### Creación de vértices intermedios

El usuario podrá crear y seleccionar un nuevo vértice mediante
un click sobre un punto interior de una curva.

Proponer un mecanismo de interacción que permita distinguir entre
la selección de una curva y la creación de un vértice intermedio,
evaluando alternativas como un modificador de teclado, doble click
o un modo específico de selección de vértices.

El nuevo vértice deberá:

- Ubicarse exactamente sobre la geometría matemática de la curva,
  calculando el punto correspondiente más cercano al click.
- Quedar seleccionado luego de su creación.
- Poder utilizarse posteriormente como punto de edición.
- Poder utilizarse como referencia para restricciones geométricas
  y snapping de nuevas curvas.
- Preservar la geometría original de la curva durante su creación.

Evaluar si conviene representar inicialmente estos vértices mediante
una referencia paramétrica sobre la curva o mediante una subdivisión
matemática en dos tramos.

Evitar introducir aproximaciones adicionales o pérdidas de precisión
por el solo hecho de crear un vértice.

#### Vértices de intersección

Los cruces entre curvas deberán poder seleccionarse como vértices.

Analizar la conveniencia de distinguir entre:

- Intersección geométrica: dos o más curvas coinciden en un punto
  del espacio.
- Unión topológica: dos o más curvas comparten efectivamente
  un mismo vértice editable.

Evaluar un mecanismo que permita detectar y seleccionar una
intersección geométrica y convertirla en una unión topológica
cuando corresponda.

No asumir que todas las curvas que se cruzan deben quedar
automáticamente vinculadas.

Esta distinción será importante para las futuras herramientas
de edición, composición de figuras y relleno por sectores.

#### Edición de vértices compartidos

La arquitectura deberá permitir que un mismo vértice pertenezca
a múltiples curvas o tramos.

La selección de un vértice compartido permitirá posteriormente
realizar operaciones sobre todas las curvas incidentes de manera
simultánea.

Por ejemplo, al desplazar un vértice compartido, todas las curvas
vinculadas deberán poder recalcularse para conservar la unión
en la nueva posición.

Contemplar futuras operaciones como:

- Desplazamiento del vértice.
- Reajuste de las curvas incidentes.
- Modificación de restricciones geométricas.
- Modificación de las direcciones tangentes.
- Conversión entre uniones suaves y angulares.
- Incorporación de nuevas curvas al vértice.
- Separación de curvas vinculadas.

Distinguir entre la posición compartida del vértice y las
restricciones particulares de cada una de las curvas incidentes.

#### Separación de vértices (Detach / Split Vertex)

Deberá contemplarse una operación que permita separar las curvas
que comparten un vértice, generando vértices independientes.

La separación podrá realizarse sobre:

- Una curva individual respecto del resto.
- Un subconjunto de curvas incidentes.
- Todas las curvas incidentes, independizando cada una.

Inicialmente, los vértices resultantes deberán conservar la misma
posición geométrica que el vértice original, permitiendo que
posteriormente sean desplazados o modificados de manera independiente.

La separación no deberá alterar por sí misma la apariencia ni
la geometría de las curvas.

Analizar el tratamiento de las restricciones geométricas existentes
cuando se realiza una separación.

Una separación explícita no deberá revertirse automáticamente
por el simple hecho de que los vértices continúen coincidiendo
espacialmente.

#### Representación visual

Proponer una representación visual que permita distinguir:

- Vértices disponibles para selección.
- Vértices bajo el cursor.
- Vértices seleccionados.
- Vértices intermedios.
- Intersecciones geométricas.
- Vértices compartidos topológicamente.
- Curvas incidentes al vértice seleccionado.

Mantener los indicadores auxiliares en un tamaño visual adecuado
independientemente del zoom.

Evitar sobrecargar visualmente el lienzo cuando exista una gran
cantidad de vértices.

#### Consideraciones arquitectónicas

Evaluar un modelo de relaciones entre curvas y vértices que permita
representar una estructura topológica de grafo.

Considerar:

- Identidad propia de cada vértice.
- Relaciones de incidencia entre vértices y curvas.
- Referencias a posiciones paramétricas interiores.
- Identificación de los tramos afectados por una edición.
- Vértices compartidos por una cantidad arbitraria de curvas.
- Múltiples incidencias de una misma curva sobre un vértice.
- Independencia entre coincidencia espacial e identidad topológica.
- Operaciones reversibles de creación, vinculación y separación.
- Compatibilidad futura con detección de regiones cerradas y
  rellenos por sectores.

No asumir que un vértice geométrico y un punto de control matemático
son necesariamente la misma entidad.

La arquitectura deberá permitir editar un vértice situado sobre
la curva independientemente de la representación matemática
subyacente.

En esta etapa priorizar la selección y creación de vértices y
la definición de un modelo que permita implementar posteriormente
las operaciones de edición conjunta y separación, sin exigir
todavía la implementación completa de dichas operaciones.

## 9. Herramienta Functional Curve

Esta herramienta debe permitir realizar un único trazo continuo
y dividirlo automáticamente en varias curvas de acuerdo con
la definición matemática de función.

Cada segmento debe poder representarse como una función en al
menos uno de los ejes:

- y = f(x)
- x = g(y)

Mientras exista al menos una representación válida, el segmento
actual puede continuar.

Cuando ambas representaciones dejen de ser válidas, se deberá
finalizar el segmento actual y comenzar uno nuevo.

El proceso se repetirá hasta que el usuario termine el trazo.

### 9.1. Criterio matemático

Analizar cómo evaluar incrementalmente esta condición sobre
las muestras capturadas.

Considerar como punto de partida la monotonía de las coordenadas
del recorrido para trazos continuos sin retrocesos sobre sí mismos.

Distinguir entre:

- Monotonía estricta.
- Monotonía no estricta.
- Coordenadas repetidas.
- Segmentos verticales.
- Segmentos horizontales.
- Retrocesos.
- Muestras duplicadas.
- Ruido de entrada.
- Cumplimiento de la condición de valor único para cada eje.

No asumir que una pérdida de monotonía en X obliga a segmentar
si la curva todavía puede representarse como función de Y.

No confundir la definición matemática de función con la capacidad
de un polinomio de determinado grado para aproximar el trazo.

Analizar qué condiciones son suficientes y cuáles necesarias según
la representación discreta e interpolada elegida.

### 9.2. Estabilidad

Evitar que pequeños temblores del mouse o del pen generen
una gran cantidad de segmentos innecesarios.

Evaluar:

- Tolerancia espacial.
- Filtrado de muestras.
- Remuestreo.
- Histéresis.
- Confirmación de cambios de dirección mediante varias muestras.
- Longitud mínima de segmento.
- Tratamiento de puntos cercanos a extremos locales.

Explicar cuál de estas técnicas conviene aplicar y por qué.

Separar la tolerancia utilizada para interpretar ruido del criterio
matemático definitivo de validez.

### 9.3. Segmentación

Cuando se detecte que debe comenzar otra curva:

- Determinar el último punto válido del segmento anterior.
- Determinar el punto de división más apropiado.
- Preservar las muestras pendientes.
- Compartir el punto de unión entre ambos segmentos.
- Evitar huecos y duplicaciones geométricas.
- Reiniciar la evaluación de ambos ejes para el nuevo segmento.
- Mantener la dirección del trazo original.

Analizar cómo evitar segmentos finales degenerados y cómo tratar
los casos ambiguos.

### 9.4. Ajuste matemático

Evaluar la compatibilidad del algoritmo de ajuste existente con:

- Funciones de X.
- Funciones de Y.
- Curvas paramétricas.
- Restricciones geométricas.
- Cambios de eje independiente.

Determinar si conviene almacenar la representación funcional
explícita o utilizarla solamente como criterio de segmentación.

En caso de utilizar una representación paramétrica, explicar
cómo garantizar que la curva ajustada conserve la propiedad
funcional buscada y no introduzca retrocesos artificiales.

### 9.5. Casos de prueba

Incluir entre otros:

- Línea horizontal.
- Línea vertical.
- Diagonal.
- Parábola.
- Parábola rotada.
- Circunferencia.
- Semicircunferencia.
- Curva en forma de S.
- Curva con múltiples cambios de dirección.
- Espiral.
- Curva con ruido.
- Trazo que retrocede sobre sí mismo.

Definir los resultados esperados de acuerdo con el algoritmo
propuesto.

## 10. Herramienta Adaptive Curve

Esta herramienta divide automáticamente un trazo continuo en varias
curvas en función del error de aproximación matemática.

El usuario podrá seleccionar una tolerancia de error desde las
opciones de la herramienta.

Mientras el segmento actual pueda aproximarse dentro de la tolerancia
establecida, se continuará extendiendo.

Cuando deje de poder aproximarse satisfactoriamente, se finalizará
el segmento correspondiente y se comenzará uno nuevo.

### 10.1. Definición del error

Analizar las métricas existentes en el proyecto y evaluar alternativas:

- Error máximo.
- Error cuadrático medio.
- RMSE.
- Distancia euclídea.
- Distancia ortogonal a la curva.
- Distancia aproximada mediante discretización.
- Otras métricas adecuadas.

Explicar las diferencias entre las métricas y recomendar una
para la primera implementación.

Debe distinguirse el error matemático utilizado por el algoritmo
de ajuste del error geométrico utilizado para decidir si segmentar.

Preferir una métrica geométrica que se comporte consistentemente
ante rotaciones y cambios de orientación.

Analizar si conviene utilizar un límite de error máximo junto
con una métrica promedio.

### 10.2. Unidades

Determinar cómo expresar la tolerancia.

Evaluar:

- Unidades del documento.
- Píxeles de pantalla.
- Valores relativos al tamaño del documento.
- Valores relativos al grosor del trazo.

El resultado geométrico debería ser reproducible independientemente
del nivel de zoom, salvo que se defina explícitamente otro modo.

### 10.3. Complejidad matemática

La segmentación por error debe considerar la complejidad permitida
para cada curva.

Si el algoritmo puede incrementar indefinidamente la cantidad
de parámetros, podría satisfacer cualquier tolerancia sin necesidad
de segmentar.

Analizar cómo configurar o limitar:

- Grado polinómico.
- Cantidad de coeficientes.
- Cantidad de puntos de control.
- Cantidad de parámetros libres.
- Tipo de representación matemática.

El objetivo es poder obtener curvas simples y editables que aproximen
el trazo dentro de la tolerancia indicada.

La arquitectura debe permitir que posteriormente el usuario pueda
seleccionar diferentes niveles de complejidad matemática y diferentes
algoritmos de aproximación.

### 10.4. Algoritmo incremental

Analizar estrategias para:

- Incorporar nuevas muestras.
- Reutilizar resultados de ajustes anteriores.
- Determinar el último ajuste aceptable.
- Detectar cuándo superar la tolerancia debe provocar una división.
- Recuperar muestras pendientes.
- Evitar pérdida de puntos.
- Evitar segmentos excesivamente pequeños.
- Evitar cambios visuales bruscos durante la previsualización.
- Gestionar casos donde el error no sea monótono al agregar muestras.

No asumir que recalcular completamente el ajuste por cada evento
del mouse tendrá un rendimiento aceptable.

Evaluar alternativas como:

- Procesamiento por lotes.
- Actualización a frecuencia limitada.
- Ajuste incremental.
- Reutilización de cálculos.
- Previsualización simplificada.
- Ajuste definitivo al finalizar el trazo.

Separar el resultado interactivo provisional del resultado definitivo.

### 10.5. Opciones iniciales

Como mínimo:

- Error Tolerance.
- Color.
- Stroke Width.
- Reference Stroke Alpha.
- Start Constraint.
- End Constraint.

Evaluar si conviene exponer inicialmente una opción de complejidad
matemática o mantenerla como configuración interna hasta contar
con una interfaz de ajuste más avanzada.

## 11. Relación entre trazos y curvas

Distinguir conceptualmente entre:

- Stroke: gesto continuo realizado por el usuario.
- Sample: muestra individual capturada.
- Segment: porción de muestras procesada.
- Curve: entidad geométrica vectorial resultante.
- Vertex: punto geométrico relevante.
- Path: posible agrupación futura de curvas conectadas.

Los nombres son orientativos.

Un único Stroke podrá generar:

- Una curva con Single Curve.
- Varias curvas con Functional Curve.
- Varias curvas con Adaptive Curve.

Cada curva resultante deberá poder seleccionarse y editarse
individualmente.

Al mismo tiempo, analizar cómo conservar la relación entre curvas
originadas en un mismo gesto para futuras operaciones de agrupación
o reajuste.

Como comportamiento inicial recomendado:

- Un gesto completo constituye una única operación de Undo/Redo.
- Las curvas resultantes son individualmente seleccionables.
- No deben introducirse huecos entre segmentos consecutivos.

Analizar cómo representar los vértices compartidos sin generar
dependencias innecesarias.

Distinguir entre igualdad de coordenadas y pertenencia a un mismo
vértice topológico.

## 12. Restricciones en trazos segmentados

Las restricciones Start Constraint y End Constraint configuradas
por el usuario se aplicarán inicialmente a los extremos externos
del gesto completo.

No deben aplicarse automáticamente a cada división interna.

Las uniones internas deberán seguir una política propia.

Como mínimo deberán preservar continuidad de posición G0.

Analizar cuándo conviene preservar también continuidad tangencial G1
y cuándo hacerlo impediría respetar una esquina intencional del dibujo.

Evaluar una futura política configurable de unión:

- Free Corner.
- Smooth.
- Automatic.

Considerar que forzar continuidad tangencial podría hacer que una
curva deje de satisfacer la tolerancia de error o su condición
de función.

Explicar cómo resolver o comunicar estos conflictos.

## 13. Arquitectura de procesamiento de trazos

Diseñar una separación clara entre las siguientes responsabilidades:

1. Captura de eventos de entrada.
2. Normalización de coordenadas.
3. Captura de muestras.
4. Preprocesamiento.
5. Segmentación.
6. Ajuste matemático.
7. Evaluación de error.
8. Resolución de restricciones.
9. Construcción de entidades geométricas.
10. Confirmación de operaciones sobre el documento.
11. Renderizado de previsualizaciones.
12. Renderizado del documento.

Evaluar interfaces o protocolos equivalentes a:

- InputSample
- Stroke
- StrokeCapture
- StrokePreprocessor
- SegmentationStrategy
- CurveFitter
- ErrorMetric
- GeometricConstraint
- ConstraintResolver
- SnapService
- CurveGeometry
- StrokeStyle
- SelectionModel
- HitTestService
- DrawingSession
- DocumentCommand

No es obligatorio introducir todas estas clases.

Identificar cuáles representan responsabilidades verdaderamente
independientes y cuáles pueden mantenerse juntas inicialmente.

Evitar crear interfaces sin una necesidad concreta.

Separar las estrategias de segmentación de los algoritmos
de aproximación matemática.

Por ejemplo, una estrategia Adaptive debería poder utilizar diferentes
CurveFitters sin duplicar el código de captura de trazos.

Considerar que algunas estrategias, como la segmentación por error,
necesitarán interactuar con el algoritmo de ajuste durante la propia
segmentación.

No forzar un pipeline estrictamente lineal si existen dependencias
iterativas justificadas.

La arquitectura debe permitir incorporar posteriormente estrategias
combinadas, por ejemplo:

- Functional + Error Tolerance.
- Error Tolerance + Maximum Length.
- Functional + Maximum Complexity.
- Segmentación por cambios de curvatura.
- Detección automática de esquinas.

No implementar estas combinaciones todavía.

## 14. Separación de estados

Definir explícitamente qué información pertenece a cada categoría.

### Estado del documento

- Curvas definitivas.
- Geometría.
- Estilos individuales.
- Vértices.
- Relaciones geométricas persistentes, si se incorporan.

### Estado de la aplicación

- Herramienta activa.
- Valores por defecto de dibujo.
- Configuración de las herramientas.
- Shortcuts.
- Preferencias generales.

### Estado de visualización

- Zoom.
- Desplazamiento.
- Alpha del trazo de referencia.
- Visibilidad de elementos auxiliares.

### Estado de interacción

- Trazo en curso.
- Muestras pendientes.
- Previsualización.
- Hover.
- Rectángulo de selección.
- Candidatos de snapping.
- Selección actual.

### Información transitoria asociada al documento

- Muestras originales utilizadas como referencia durante la sesión.
- Datos auxiliares de cálculo.
- Cachés geométricas.

Determinar qué estados deben:

- Participar en Undo/Redo.
- Marcar el documento como modificado.
- Ser descartados al cerrar el documento.
- Poder persistirse como preferencias en el futuro.
- Formar parte del futuro formato de archivo.

Presentar esta clasificación mediante una tabla.

## 15. Undo/Redo

Revisar el mecanismo existente.

Si no existe, proponer una implementación incremental basada en
operaciones o comandos reversibles.

Considerar inicialmente:

- Creación de una curva.
- Creación de múltiples curvas mediante un gesto.
- Modificación de color.
- Modificación de grosor.
- Modificación de una selección múltiple.
- Eliminación de curvas.

Una interacción continua con un slider no debería generar cientos
de operaciones independientes de Undo.

Analizar mecanismos de agrupación, transacciones o consolidación
de cambios.

Los cambios de herramienta, zoom, selección o transparencia de
referencia no deben modificar el historial geométrico del documento.

No incorporar un framework complejo de comandos si la arquitectura
existente permite resolverlo de manera sencilla.

## 16. Rendimiento

FormigArs debe permitir dibujar de manera fluida incluso cuando
el documento contenga una cantidad considerable de curvas.

Analizar los posibles cuellos de botella de:

- Captura de muestras.
- Ajuste matemático.
- Segmentación incremental.
- Evaluación de distancias.
- Snapping.
- Hit testing.
- Renderizado de referencias.
- Actualización de la selección.
- Redibujado del lienzo.

Evaluar:

- Cachés.
- Bounding boxes.
- Índices espaciales.
- Invalidación selectiva.
- Remuestreo.
- Procesamiento incremental.
- Separación entre preview y geometría definitiva.

No introducir optimizaciones prematuras.

Identificar qué aspectos requieren medición antes de tomar decisiones.

Definir una propuesta de benchmarks reproducibles para documentos
con distintas cantidades de curvas y trazos de distinta longitud.

Evaluar la necesidad de procesamiento fuera del hilo de la interfaz
únicamente si existen evidencias o riesgos concretos de bloqueo.

En ese caso, contemplar cancelación, resultados obsoletos y consistencia
del documento.

## 17. Pruebas

Proponer pruebas de caracterización del comportamiento existente
antes de comenzar cualquier refactorización importante.

Separar las pruebas matemáticas de las pruebas que requieren
interfaz gráfica.

Incluir una matriz de pruebas para:

### Herramientas

- Activación.
- Desactivación.
- Cancelación.
- Cambio durante una operación.
- Mouse.
- Pen.
- Eventos incompletos.

### Geometría

- Curvas horizontales y verticales.
- Derivadas nulas.
- Puntos repetidos.
- Distancias pequeñas.
- Coordenadas negativas.
- Diferentes escalas.
- Curvas degeneradas.

### Segmentación funcional

- Cumplimiento de la definición de función.
- Cambio de eje independiente.
- Cambios de dirección.
- Ruido.
- Preservación de muestras.
- Ausencia de huecos.

### Segmentación adaptativa

- Diferentes tolerancias.
- Diferentes complejidades matemáticas.
- Error dentro y fuera del límite.
- Ajustes fallidos.
- Segmentos mínimos.
- Determinismo.

### Restricciones

- Coincidencia.
- Continuidad tangencial.
- Perpendicularidad.
- Contacto unilateral.
- Restricciones incompatibles.
- Ausencia de candidatos.

### Selección

- Selección individual.
- Selección rectangular.
- Selección múltiple.
- Curvas superpuestas.
- Cambios de zoom.
- Valores mixtos.
- Edición múltiple.

### Estado e historial

- Undo de un gesto con múltiples curvas.
- Redo.
- Cambios de estilo.
- Transparencia de referencia.
- Conservación del estado del documento.
- Cancelación sin modificaciones residuales.

Considerar pruebas parametrizadas y pruebas basadas en propiedades
matemáticas cuando aporten valor.

No agregar dependencias de testing sin justificar su necesidad.

## 18. Plan de implementación incremental

Proponer etapas pequeñas, verificables y funcionales.

Como punto de partida, evaluar la siguiente organización:

### E00 — Assessment

- Relevamiento de la arquitectura actual.
- Identificación de riesgos.
- Inventario de componentes reutilizables.
- Análisis de dependencias.

### E01 — Pruebas de caracterización

- Preservar el comportamiento actual.
- Establecer casos de referencia matemáticos y de interacción.

### E02 — Modelo de documento y separación de estados

- Geometría.
- Estilos.
- Configuraciones.
- Estado de interacción.
- Referencias transitorias.
- Preparación de operaciones reversibles.

### E03 — Infraestructura de herramientas

- Tool Manager.
- Toolbar.
- Opciones contextuales.
- Ciclo de vida de herramientas.
- Migración de Single Curve.

### E04 — Apariencia de curvas

- Color.
- Grosor.
- Reference Stroke Alpha.
- Valores por defecto.
- Renderizado independiente de referencias.

### E05 — Selección y edición

- Hit testing.
- Selección individual.
- Selección rectangular.
- Selección múltiple.
- Edición de propiedades.
- Integración con Undo/Redo.

### E06 — Infraestructura de segmentación y ajuste

- Extracción de estrategias reutilizables.
- Integración con el algoritmo matemático existente.
- Representación de gestos con múltiples curvas.
- Métricas de error.

### E07 — Functional Curve

- Criterio de función.
- Segmentación incremental.
- Cambios de eje.
- Estabilización ante ruido.
- Integración con la interfaz.

### E08 — Adaptive Curve

- Tolerancia configurable.
- Complejidad limitada.
- Segmentación basada en error.
- Optimización de la previsualización.

### E09 — Snapping y restricciones posicionales

- Búsqueda de candidatos.
- Detección de extremos y puntos interiores.
- Previsualización de snapping.
- Endpoint.

### E10 — Restricciones geométricas avanzadas

- Smooth.
- Perpendicular.
- Contact.
- Resolución de incompatibilidades.
- Integración con los algoritmos de ajuste.

### E11 — Consolidación

- Integración entre herramientas.
- Rendimiento.
- Pruebas de regresión.
- Documentación técnica.
- Documentación de uso.

Esta división es orientativa.

Podés modificar el orden, subdividir etapas o combinar algunas
si el análisis de dependencias reales lo justifica.

Identificar qué contratos o decisiones arquitectónicas deben
anticiparse para evitar tener que reescribir herramientas anteriores.

Cada etapa debe dejar la aplicación en un estado funcional.

## 19. Entregables del modo PLAN

Presentar el resultado en castellano con las siguientes secciones:

1. Resumen ejecutivo.
2. Estado actual de la implementación.
3. Componentes existentes reutilizables.
4. Problemas arquitectónicos detectados.
5. Arquitectura propuesta.
6. Diagrama de componentes y dependencias.
7. Flujo de eventos desde el dispositivo hasta el documento.
8. Modelo de datos propuesto.
9. Clasificación de estados y responsabilidades.
10. Diseño del sistema de herramientas.
11. Diseño de la toolbar y opciones contextuales.
12. Diseño del sistema de segmentación.
13. Análisis matemático de Functional Curve.
14. Análisis matemático de Adaptive Curve.
15. Diseño del sistema de restricciones geométricas.
16. Diseño de selección e hit testing.
17. Estrategia de Undo/Redo.
18. Estrategia de rendimiento.
19. Estructura propuesta de directorios y archivos.
20. Archivos existentes que deberían modificarse.
21. Dependencias nuevas, si fueran necesarias, con justificación.
22. Plan incremental de implementación.
23. Matriz de pruebas.
24. Riesgos técnicos y medidas de mitigación.
25. Decisiones pendientes de aprobación.

Para cada etapa del plan indicar:

- Objetivo.
- Alcance.
- Fuera de alcance.
- Dependencias.
- Archivos afectados.
- Componentes nuevos.
- Comportamiento observable.
- Pruebas necesarias.
- Criterios de aceptación.
- Riesgos.
- Estimación relativa de complejidad.

Incluir diagramas Mermaid cuando faciliten la comprensión.

Cuando existan varias alternativas arquitectónicas razonables,
presentar sus ventajas y desventajas y realizar una recomendación
concreta.

Identificar especialmente las decisiones que podrían resultar
costosas de cambiar en el futuro.

No trasladar decisiones rutinarias de implementación al usuario.

Reservar las preguntas para cuestiones funcionales, matemáticas
o arquitectónicas que realmente requieran una definición del producto.

## 20. Restricciones de esta ejecución

Esta ejecución es exclusivamente de planificación.

- No implementar código.
- No modificar archivos (excepto los mencionados en la siguiente sección).
- No instalar dependencias.
- No cambiar versiones.
- No realizar commits.
- No iniciar refactorizaciones.
- No asumir que la arquitectura orientativa de este prompt debe aplicarse literalmente.
- No reemplazar componentes existentes sin justificarlo.
- No modificar el comportamiento matemático actual sin analizarlo.

Al finalizar, esperar mi revisión y aprobación del plan antes de comenzar la implementación.

---

## Formulario interactivo de revisión y aprobación del plan

Como excepción a las instrucciones anteriores de no modificar archivos
durante esta ejecución en modo PLAN, autorizo exclusivamente la creación
de un archivo HTML interactivo destinado a facilitar la revisión y
aprobación de las decisiones del plan.

No modificar el código fuente ni otros archivos del proyecto.

Crear el archivo en:

tools/ai/plans/drawing-tools-review.html

El objetivo es disponer de una herramienta que me permita revisar
las decisiones propuestas, seleccionar alternativas, introducir
aclaraciones y generar automáticamente un documento de respuesta
que pueda utilizar como prompt para continuar la implementación
con Codex.

### 1. Requisitos técnicos

- Un único archivo HTML autocontenido.
- HTML, CSS y JavaScript vanilla.
- Sin dependencias externas.
- Sin necesidad de servidor.
- Compatible con apertura directa desde el sistema de archivos.
- Interfaz en castellano.
- Codificación UTF-8.
- Diseño responsive, priorizando el uso en escritorio.
- Soporte para tema claro y oscuro.
- Navegación mediante teclado.
- Estilos apropiados para impresión y exportación a PDF.

### 2. Organización del formulario

Organizar las decisiones en secciones temáticas, siguiendo la
estructura del plan generado.

Por ejemplo:

- Arquitectura general.
- Modelo de datos.
- Herramientas e interfaz.
- Opciones de dibujo.
- Selección de curvas.
- Selección y gestión de vértices.
- Topología.
- Restricciones geométricas.
- Segmentación funcional.
- Segmentación adaptativa.
- Algoritmos matemáticos.
- Undo/Redo.
- Rendimiento.
- Alcance y orden de implementación.

Incluir un índice lateral navegable, secciones plegables y un
indicador general de progreso.

Adaptar las secciones a las decisiones reales identificadas durante
la planificación.

### 3. Representación de las decisiones

Asignar a cada decisión un identificador único y estable.

Por ejemplo:

- ARCH-001
- UI-001
- GEO-001
- SEL-001
- TOP-001
- FIT-001

Cada decisión deberá incluir:

- Identificador.
- Título descriptivo.
- Explicación breve del problema.
- Alternativas disponibles.
- Ventajas y desventajas relevantes.
- Alternativa recomendada por Codex.
- Justificación de la recomendación.
- Impacto sobre otras funcionalidades.
- Etapa de implementación relacionada.
- Campo para introducir observaciones personales.
- Estado de revisión.

Distinguir visualmente las decisiones de mayor impacto arquitectónico
y aquellas que resulten costosas de modificar posteriormente.

Evitar convertir decisiones triviales de implementación en preguntas
innecesarias para el usuario.

### 4. Controles interactivos

Utilizar el control HTML más adecuado para cada decisión:

- Checkbox para opciones booleanas.
- Grupos de checkboxes para selección múltiple.
- Radio buttons para alternativas mutuamente excluyentes.
- Select para listas de alternativas.
- Campos numéricos para parámetros y tolerancias.
- Sliders acompañados de valores numéricos cuando corresponda.
- Campos de texto para respuestas breves.
- Textareas para aclaraciones y especificaciones adicionales.

Incluir una alternativa personalizada cuando las opciones propuestas
puedan resultar insuficientes.

Permitir agregar observaciones libres a cualquier decisión,
independientemente de la alternativa seleccionada.

### 5. Recomendaciones predeterminadas

Todas las decisiones que tengan una recomendación técnica fundamentada
deberán presentarse con dicha alternativa preseleccionada.

Identificar visualmente:

- Valor recomendado.
- Valor actualmente seleccionado.
- Valores modificados respecto de la recomendación.
- Decisiones pendientes de revisión.

Distinguir entre una recomendación preseleccionada y una decisión
explícitamente aprobada por el usuario.

Permitir:

- Aceptar una recomendación individual.
- Aceptar todas las recomendaciones de una sección.
- Aceptar todas las recomendaciones pendientes.
- Restaurar la recomendación original de una decisión.
- Restaurar los valores de una sección.
- Posponer una decisión.
- Solicitar una reformulación.

Las operaciones masivas deben preservar las modificaciones y
observaciones introducidas manualmente.

### 6. Estados de revisión

Cada decisión podrá encontrarse en alguno de los siguientes estados:

- Pendiente de revisión.
- Aprobada según recomendación.
- Aprobada con modificaciones.
- Pospuesta.
- Requiere reformulación.

Mostrar un resumen actualizado con la cantidad de decisiones en
cada estado y el porcentaje de revisión completado.

Permitir filtrar las decisiones por:

- Estado.
- Sección.
- Etapa de implementación.
- Nivel de impacto.
- Decisiones modificadas.
- Decisiones con observaciones.

Incluir búsqueda por texto e identificador.

### 7. Dependencias y compatibilidad

Cuando existan decisiones relacionadas, reflejar sus dependencias
en el formulario.

Por ejemplo, si una decisión habilita una funcionalidad opcional,
mostrar sus parámetros específicos solamente cuando corresponda.

Detectar combinaciones incompatibles cuando sea posible y presentar
advertencias explicativas.

No modificar silenciosamente las respuestas del usuario para resolver
incompatibilidades.

Distinguir entre:

- Errores que impiden una implementación coherente.
- Advertencias que requieren revisión.
- Recomendaciones informativas.

Preservar los valores previamente introducidos cuando una opción
quede temporalmente deshabilitada.

### 8. Revisión de etapas de implementación

Incluir una sección específica para revisar las etapas del plan.

Para cada etapa mostrar:

- Identificador.
- Nombre.
- Objetivo.
- Alcance.
- Dependencias.
- Criterios de aceptación.
- Complejidad estimada.

Permitir seleccionar:

- Aprobar la etapa.
- Aprobar con modificaciones.
- Posponer.
- Solicitar reformulación.

Incluir un campo de observaciones por etapa.

Permitir definir hasta qué etapa se autoriza avanzar en la siguiente
ejecución de Codex.

Validar que las etapas autorizadas tengan satisfechas sus dependencias.

### 9. Persistencia de las respuestas

Implementar guardado automático de las respuestas mediante
localStorage cuando esté disponible.

Incluir además mecanismos explícitos para:

- Exportar todas las respuestas a JSON.
- Importar respuestas desde JSON.
- Recuperar una revisión anterior.
- Reiniciar la revisión previa confirmación.

El funcionamiento principal del formulario no deberá depender
de la disponibilidad de localStorage, dado que se abrirá directamente
desde el sistema de archivos.

El JSON deberá incluir:

- Identificador del plan.
- Versión del plan.
- Fecha de exportación.
- Identificadores de las decisiones.
- Valores seleccionados.
- Estados de revisión.
- Observaciones.
- Etapas autorizadas.

Contemplar futuras revisiones del plan que agreguen o modifiquen
decisiones, permitiendo recuperar las respuestas compatibles
mediante sus identificadores estables.

Advertir cuando una decisión haya cambiado de significado o sus
alternativas ya no sean compatibles con una respuesta importada.

### 10. Generación de la respuesta para Codex

Incluir una sección final que permita generar automáticamente
un documento Markdown con las decisiones tomadas.

El documento deberá poder utilizarse directamente como prompt
para una nueva ejecución de Codex.

Ofrecer dos modalidades:

#### Respuesta completa

Incluir todas las decisiones, alternativas seleccionadas,
observaciones, estados y etapas autorizadas.

#### Respuesta resumida

Incluir únicamente:

- Aprobación general de las recomendaciones aceptadas.
- Decisiones modificadas.
- Observaciones personales.
- Decisiones pospuestas.
- Solicitudes de reformulación.
- Decisiones pendientes.
- Alcance autorizado para la implementación.

La respuesta resumida deberá identificar inequívocamente el plan
y la versión a la que hace referencia.

La salida generada deberá incluir una instrucción explícita para
que Codex respete las decisiones aprobadas y limite la implementación
al alcance autorizado.

No considerar aprobadas las decisiones que permanezcan pendientes.

Cuando existan decisiones pendientes o pospuestas, distinguir
aquellas que bloquean las etapas autorizadas de aquellas que
pueden resolverse posteriormente.

### 11. Exportación

Incluir botones para:

- Generar respuesta completa.
- Generar respuesta resumida.
- Copiar respuesta al portapapeles.
- Descargar respuesta como Markdown.
- Descargar respuestas como JSON.
- Importar respuestas desde JSON.
- Imprimir revisión.

Mostrar una previsualización editable del Markdown generado antes
de copiarlo o descargarlo.

Evitar perder modificaciones manuales de la previsualización al
regenerar el contenido sin advertir al usuario.

Sugerir el siguiente nombre para el archivo de aprobación:

drawing-tools-approval.md

### 12. Diseño y mantenibilidad del formulario

Separar internamente los datos de las decisiones de la lógica
de presentación y procesamiento del formulario.

Preferentemente, definir las decisiones mediante una estructura
de datos JavaScript o JSON embebida en el propio HTML.

Generar dinámicamente los controles a partir de esa estructura.

El objetivo es que este formulario pueda reutilizarse como base
para futuras planificaciones de FormigArs, reemplazando el conjunto
de decisiones sin tener que reescribir toda la aplicación HTML.

No desarrollar todavía un framework independiente ni incorporar
herramientas de compilación.

### 13. Validación

Verificar, en la medida que permita el entorno:

- Funcionamiento de los controles.
- Cálculo del progreso.
- Aplicación de recomendaciones.
- Detección de modificaciones.
- Exportación e importación de JSON.
- Generación de Markdown.
- Conservación de observaciones.
- Tratamiento de decisiones pendientes.
- Compatibilidad entre las decisiones y las etapas autorizadas.

Informar cualquier aspecto que no haya podido verificarse.

### 14. Finalización

Al finalizar esta ejecución:

- Presentar el plan de implementación.
- Indicar la ubicación del formulario HTML generado.
- Resumir las principales decisiones que requieren mi atención.
- Identificar especialmente las decisiones de alto impacto.
- Esperar mi revisión y aprobación mediante el documento generado
  por el formulario.

No comenzar la implementación de las funcionalidades de FormigArs
hasta recibir dicha aprobación.