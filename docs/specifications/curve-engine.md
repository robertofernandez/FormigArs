# Motor de curvas

Estado: especificación preliminar; fórmulas y criterios se validarán experimentalmente.

## Modelo

Representar un tramo como una curva paramétrica C(t; θ) = (x(t), y(t)), t ∈ [0,1]. Las muestras originales son puntos P_i con orden y opcionalmente tiempo y presión. Esto admite trazos verticales, curvas cerradas y contornos que no pueden describirse mediante y=f(x).

El motor no depende de Qt. Cada modelo ofrece evaluación, parámetros editables, dominio, derivadas cuando están disponibles, validación y conversión para renderizado. Los ajustadores se registran por identificadores estables de familia y versión.

Familias iniciales propuestas:
- recta y arco circular/elíptico;
- Bézier cuadrática y cúbica;
- polinomios paramétricos de grado acotado;
- splines cúbicas y B-splines.

Familias para futuras pruebas: trigonométricas, NURBS, espirales y clothoids. No asumir que menor error implica mayor calidad visual.

## Formulación de ajuste

J(θ) = E(θ) + λ R(θ) + μ K(θ)

- E: error de aproximación a las muestras.
- R: regularización específica del modelo: cantidad de grados de libertad, desviación de parámetros respecto de un prior o complejidad estructural.
- K: penalización geométrica, por ejemplo energía de flexión o variaciones de curvatura, cuando sea aplicable.

Como primer paso, usar RMS de las distancias entre muestras y puntos correspondientes en la curva, con parámetros t según longitud de cuerda. Investigar distancias geométricas de proyección y remuestreo por longitud de arco para reducir sensibilidad a velocidad del puntero. RMS y desviación máxima son útiles para comparación; no comparar directamente objetivos con penalizaciones de distintas unidades.

Normalizar coordenadas respecto de una escala del trazo y convertir métricas a unidades de documento al presentar resultados. Los pesos de regularización, número de grados de libertad, tolerancia y parametrización serán explícitos. No penalizar coeficientes de familias distintas como si fueran comparables sin normalización. Evaluar la complejidad de manera transparente y explorar fronteras de Pareto (error vs. complejidad) en lugar de imponer un único ranking.

## Restricciones

Los extremos elegidos y vértices obligatorios son restricciones duras. Las preferencias de suavidad y continuidad pueden ser blandas o duras según la herramienta. Diferenciar continuidad posicional C0, tangencial geométrica G1 y paramétrica C1. Limitar grado, número de segmentos, rangos válidos de parámetros y complejidad del problema. Si no existe candidato viable, informar la causa y no aceptar un ajuste inválido.

## Interfaz conceptual

- RawStroke: puntos originales, tiempos, versión.
- CurveModel: familia, versión; evaluate(t), derivative(t), editable_parameters(), validate().
- FitRequest: muestras, vértices, restricciones y opciones.
- CurveCandidate: modelo evaluable, métricas, complejidad, factibilidad y advertencias.
- CurveFitter: produce candidatos, admite cancelación cooperativa o descarte de resultados obsoletos.
- CurveApproximator: convierte una definición a primitivas de renderizado y exportación con tolerancia explícita.

## Experimentos reproducibles

Laboratorio en experiments/curve_fitting/ con notebooks, fixtures sintéticas y trazos autorizados. Incluir rectas, curvas verticales, cúspides, arcos, ruido irregular, muestras duplicadas, trazo degenerado, lazos y extremos fijados fuera del gesto. Comparar error, suavidad, segmentos, tiempo y estabilidad entre escalas y densidades de muestreo.

El código reutilizable debe vivir en src/formigars/curves/, no duplicarse entre notebooks y aplicación. NumPy/SciPy son herramientas de investigación e implementación; preferir mínimos cuadrados lineales cuando la formulación lo permita y optimización no lineal cuando sea necesaria.

Un candidato se acepta únicamente si cumple las restricciones y puede reproducirse de forma estable a partir de su definición persistida, sin ejecutar de nuevo el optimizador.
