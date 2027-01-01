# Licencias y distribución

Decisión de producto: proyecto de software libre GPL v3, inicialmente gratuito. Se adopta en estos documentos GPL-3.0-only (versión 3 exclusivamente) como interpretación inicial; confirmar si se desea permitir versiones posteriores antes de publicar.

## Código y contribuciones

LICENSE contiene el texto íntegro en inglés de GNU GPL v3, sin adaptaciones. El identificador SPDX previsto en el código propio es GPL-3.0-only. Agregar a archivos nuevos avisos de autoría veraces según corresponda. Las contribuciones entran bajo la licencia del proyecto; no incorporar código, fuentes, iconos ni ejemplos que no tengan licencias compatibles.

En distribuciones binarias, conservar avisos y licencias y cumplir los requisitos GPL de disponibilidad del código fuente correspondiente, incluyendo scripts e información de build aplicables. No prometer que una tienda o un binario cumple automáticamente todos los requisitos. La GPL permite cobrar por el software; los receptores mantienen los derechos otorgados por la licencia, incluida redistribución en sus términos. Las obras de usuario no quedan automáticamente bajo GPL por haber sido producidas con el editor.

## Estrategia de publicación

- Repositorio público, documentación de desarrollo y releases gratuitas.
- Windows como primera plataforma de QA propuesta; Linux y macOS como objetivos. Construir y probar por sistema operativo y arquitectura.
- Evaluar pyside6-deploy (Nuitka) y PyInstaller con una aplicación PoC; preferir una distribución autónoma que no exija Python al usuario.
- Validación local de distribución con build reproducible en lo posible, versiones bloqueadas, manifiesto, checksums, smoke test de arranque y pruebas de guardado y exportación.
- Considerar firma de Windows y firma/notarización de macOS, compatibilidad de Linux y análisis de dependencias nativas.
- Steam/itch.io, SDK y monetización quedan fuera de V1. Reevaluar adopción, costos y condiciones de distribución si se decide avanzar. No introducir DRM ni dependencias de tienda como requisito técnico.

La [evidencia de E00](roadmap/e00-evidence.md#empaquetado-de-windows-s05) registra el smoke test y el inventario inicial del artefacto experimental de Windows.

## Revisión antes de distribuir

| Componente | Acción |
|---|---|
| Qt / PySide6 | Inventariar módulos y sus licencias GPL/LGPL/comerciales; seleccionar una vía compatible y cumplir obligaciones concretas. |
| NumPy / SciPy y otras wheels | Registrar textos de licencia propios y de bibliotecas nativas transitivas incluidas. |
| FFmpeg | Auditar exactamente el binario, configuración (LGPL/GPL y opciones relevantes), codecs, avisos y obligaciones de fuente; considerar patentes según jurisdicción y uso. |
| Recursos gráficos / tipografías | Registrar procedencia, licencia y atribuciones; evitar importar material sin permiso. |
| Runtime y empaquetado | Verificar licencias del intérprete, módulos, compiler/runtime y artefactos incluidos. |
| Tiendas | Revisar términos, SDK y ausencia de restricciones adicionales incompatibles antes de publicar. |

Esta es una lista de control preliminar, no una auditoría legal de un producto aún inexistente.

Referencias oficiales:
- GPL v3: https://www.gnu.org/licenses/gpl-3.0.html
- Aplicación de licencias GNU: https://www.gnu.org/licenses/gpl-howto.html
- Qt for Python (licencia): https://doc.qt.io/qtforpython-6/
- FFmpeg (licencias y cuestiones legales): https://ffmpeg.org/legal.html
