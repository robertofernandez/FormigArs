# Herramientas y línea de comandos

## Acceso a las herramientas

Las herramientas de edición deben estar disponibles desde la caja de herramientas (toolbox), los menús y una línea de comandos integrada al editor. La referencia de interacción es la consola de CAD clásica de AutoCAD 10. El usuario escribe una orden, lee qué dato falta y puede completarlo con el puntero en el lienzo o con el teclado. La consola muestra las solicitudes de datos, los identificadores seleccionados y el resultado de la operación.

Cada entrada activa el mismo caso de uso y comparte sus reglas de selección, validación, confirmación e historial. Un recorrido completo por teclado debe poder llevar a cabo una operación cuando todos sus datos pueden expresarse explícitamente. Los menús y la caja de herramientas pueden ofrecer accesos directos a variantes frecuentes de la misma operación.

## Continuar desde un extremo

Como ejemplo de sintaxis propuesta, `continue soft from endpoint` entra directamente en modo de elegir un extremo. El usuario puede hacer clic sobre el extremo de interés en el lienzo sin preseleccionar el trazado completo en el menú de continuación. La consola informa la curva y el extremo identificados y pide el resto de los datos de la operación. Si varias curvas comparten el extremo y la elección cambia la continuación, la consola solicita cuál de ellas se debe prolongar.

```text
> continue soft from endpoint
Elegí un extremo en el lienzo o ingresá la curva y su extremo.
> c42 end
Curva c42, extremo final. Definí el tramo siguiente.
```

El punto de conexión es una restricción posicional. Queda por definir en E02/E03 si `soft` exige continuidad tangencial (G1), igualdad de derivadas (C1) o una preferencia de suavidad en el ajuste. El flujo debe indicar por qué una unión es inviable cuando las restricciones aplicables no se pueden cumplir.

## Identidad y selección por texto

- Toda curva confirmada tiene un identificador estable y único dentro del documento. Se conserva en el formato nativo al guardar y reabrir y sigue identificando la misma curva al editar su geometría.
- La consola muestra el ID al crear o seleccionar una curva. El usuario puede seleccionar una curva mediante su ID o usarlo como argumento. Cuando una operación necesita un extremo, la referencia debe distinguir el inicial del final.
- Un ID inexistente o una selección ambigua se informa antes de modificar el documento. Si una operación de topología elimina o divide una curva, se aplican las reglas de identidad y referencias de E03 y se muestran los IDs resultantes.
- `c42`, `start` y `end` son ejemplos. El contrato de identidad y los tokens públicos se concretarán con el modelo de edición y la especificación del formato.

## Dibujo por texto

Se propone que la misma línea de comandos pueda crear líneas y curvas con coordenadas de documento. Como diseño inicial, la recta recibe sus extremos y una Bézier cúbica recibe cuatro puntos ordenados, con los extremos primero y último. La interacción puede pedir datos uno a uno o aceptar una orden completa.

```text
line from 20,30 to 180,40
bezier cubic 20,30 60,10 140,80 180,40
select curve c42
```

La sintaxis es ilustrativa. La capa de aplicación recibe tipos y coordenadas validados. La consola de escritorio puede ofrecer una vista previa antes de confirmar. La operación confirmada participa del historial y devuelve el ID de la nueva curva.

## Posible CLI local

Se propone un ejecutable de terminal para automatizar operaciones por lotes y permitir que scripts o agentes trabajen con documentos locales. Es una evolución pendiente de planificación. Depende de los casos de uso de edición y de la persistencia nativa. El primer alcance podría incluir inspeccionar curvas, crearlas con argumentos explícitos y guardar un documento de salida.

La CLI llamaría a los mismos casos de uso de la capa de aplicación sin iniciar el lienzo. Una llamada no interactiva debe poder especificar el documento, los IDs o coordenadas y el destino de escritura. Códigos de salida y una opción de respuesta estructurada, por ejemplo JSON, permitirían que el invocador identifique el resultado y los errores. Los textos ingresados se interpretan con una gramática de operaciones de FormigArs. El procesamiento local requiere los permisos de archivo ordinarios del proceso.

## Trazabilidad

- **E01-S04.** Definir la invocación común y verificar que caja de herramientas, menú y consola llegan al mismo caso de uso.
- **E02/E03.** Definir las opciones de continuación, selección de extremos, validación de restricciones y semántica de identidad durante cambios topológicos.
- **E05.** Verificar que el mismo ID identifica la curva al reabrir el documento.
- **Evolución posterior.** Evaluar la interfaz de terminal y la automatización local con los contratos anteriores.
