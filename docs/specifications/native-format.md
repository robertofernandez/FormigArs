# Formato nativo

Estado: borrador de diseño. No constituye una especificación estable ni autoriza fijar la extensión o un esquema definitivo.

## Objetivos

XML como representación principal, abierto, legible, versionado y preservando la definición matemática original. SVG es un formato de intercambio, no sustituye el documento nativo. Se propone un contenedor ZIP de extensión provisional .formigars para incorporar recursos binarios sin Base64; confirmar ADR antes de publicar el formato.

Propuesta de contenido:

    illustration.formigars
      manifest.xml
      document.xml
      references/
      strokes/
      timeline/
      preview.png

## Modelo conceptual

- Document: versión, dimensiones de lienzo, espacio de coordenadas y capas ordenadas.
- Layer: identidad, nombre, visibilidad, bloqueo, tipo (vectorial o referencia), opacidad.
- Vertex: identidad estable, coordenadas.
- Edge: referencias a vértices, definición de curva, referencia a muestras y estilo; rol outline, contenido o límite sin trazo.
- Region: relleno y uno o más ciclos ordenados de referencias orientadas a aristas. Los sectores de arista pueden requerir subdivisión explícita; pendiente.
- Recording: estado inicial o snapshot, eventos ordenados, tiempos relativos y referencias a estados/objetos necesarios.

Ejemplo ilustrativo, no normativo:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<formigars version="0.1">
  <canvas width="1024" height="1024"/>
  <layers>
    <layer id="l1" kind="vector" name="Objeto" visible="true">
      <vertices>
        <vertex id="v1" x="100" y="200"/>
        <vertex id="v2" x="300" y="200"/>
      </vertices>
      <edges>
        <edge id="e1" from="v1" to="v2" role="outline">
          <curve type="bezier-cubic" version="1">
            <control x="150" y="80"/>
            <control x="250" y="80"/>
          </curve>
          <stroke color="#382719" width="4"/>
        </edge>
        <edge id="e2" from="v2" to="v1" role="boundary">
          <curve type="line" version="1"/>
        </edge>
      </edges>
      <regions>
        <region id="r1">
          <boundary>
            <edge-ref id="e1" direction="forward"/>
            <edge-ref id="e2" direction="forward"/>
          </boundary>
          <fill color="#bd874c"/>
        </region>
      </regions>
    </layer>
  </layers>
</formigars>
```

## Reglas a consolidar

- Identificadores únicos y referencias verificadas, orientación explícita de aristas y cierre de ciclos.
- Preservar al reabrir el documento los identificadores de las curvas que usa la consola. La relación exacta entre el identificador visible y la identidad de la entidad topológica se consolida en E03/E05. Véase [identidad y selección por texto](commands.md#identidad-y-selección-por-texto).
- Valores numéricos finitos, independientes del locale, con precisión documentada.
- Separar versión del formato, de las familias matemáticas y de eventos.
- Validar XSD y coherencia semántica; los esquemas no sustituyen la validación topológica.
- Carga segura: deshabilitar entidades externas y resolución de red; rechazar rutas absolutas o traversal en ZIP; limitar tamaño, cantidad de elementos y expansión.
- Guardado atómico, sin destruir el original ante error. Migraciones explícitas y fixtures de versiones anteriores.
- Ante una familia desconocida, informar incompatibilidad y nunca sustituir silenciosamente su definición.
- Referencias embebidas por defecto (propuesta), no incluir material de terceros en ejemplos públicos sin derechos suficientes.
