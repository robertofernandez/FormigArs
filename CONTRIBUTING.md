# Contribuir a FormigArs

El proyecto está en etapa de diseño. Antes de incorporar una funcionalidad grande, discutir su objetivo, requisitos, alternativas y criterios de aceptación. Se recibirán reportes, propuestas de algoritmos, pruebas, muestras autorizadas y mejoras de documentación.

## Flujo propuesto

1. Abrir un issue con contexto, casos reproducibles y resultado esperado.
2. Crear rama desde la base vigente y trabajar en cambios pequeños.
3. Añadir pruebas que cubran comportamiento y regresiones.
4. Ejecutar la regresión local antes de cada commit y actualizar el roadmap, especificaciones y ADR afectados.
5. Presentar PR con descripción del cambio, validaciones, limitaciones y decisiones pendientes.

Python con anotaciones de tipos en las APIs, convenciones PEP 8, Ruff y pytest. Usar nombres de código en inglés y documentación de planificación inicialmente en español. La [guía de configuración](docs/setup.html#checks) reúne el batch de regresión de Windows y los comandos de verificación local.

## Algoritmos y rendimiento

Incluir fixtures reproducibles, restricciones, métrica de error, casos degenerados y evidencia de rendimiento si corresponde. Los notebooks no son la única fuente de una implementación. No introducir dependencias compiladas para optimizar sin medir primero.

## Licencia

Las contribuciones propias se ofrecen bajo GPL-3.0-only, salvo componentes de terceros con licencia documentada y compatible. Asegurarse de tener derecho a contribuir los materiales. No publicar dibujos, fotos o referencias de terceros sin autorización adecuada.

## Conducta

Tratar a las personas con respeto; centrar las discusiones en decisiones técnicas y artísticas. No se requiere experiencia avanzada en dibujo ni matemática para reportar una dificultad de uso.

Para regenerar el roadmap HTML desde la fuente Markdown, ejecutar desde la raíz:

```bash
python tools/render_roadmap.py
```

El generador utiliza exclusivamente la biblioteca estándar y admite encabezados, párrafos, listas simples y tablas de barras verticales; mantener la fuente dentro de ese subconjunto o ampliar el generador con pruebas.
