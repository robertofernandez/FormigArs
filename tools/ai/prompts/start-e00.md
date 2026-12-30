Continuá con la planificación e implementación de E00 de FormigArs desde el repositorio `C:\Sodhium\FormigArs`.

Antes de realizar cambios, leé `AGENTS.md` y toda la documentación de referencia que allí se indica, incluyendo el roadmap, las especificaciones y los ADR.

## Estado actual del entorno

Ya realicé manualmente la configuración inicial:

- Windows como plataforma principal de desarrollo.
- Git instalado y repositorio inicializado.
- Python 3.12.16 instalado mediante uv.
- Entorno virtual `.venv` creado y verificado.
- Proyecto uv inicializado.
- `.python-version` establecido en `3.12`.
- `.gitignore` existente y configurado.

El contenido actual de `pyproject.toml` es:

```toml
[project]
name = "formigars"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []
```

No recrees el entorno virtual ni reinicialices el proyecto o Git.

## Objetivos

- Revisar y completar la configuración de `pyproject.toml` según las decisiones arquitectónicas.
- Validar la compatibilidad de las dependencias con Python 3.12.
- Configurar las dependencias de producción y desarrollo mediante uv.
- Generar y versionar `uv.lock`.
- Definir la estructura inicial del código, preservando la independencia del motor matemático respecto de la interfaz gráfica.
- Configurar las herramientas de testing, análisis estático y calidad de código.
- Continuar con las historias de E00 respetando sus dependencias y criterios de aceptación.

## Compatibilidad multiplataforma

Windows será la plataforma principal de desarrollo y validación inicial. El proyecto deberá preservar la compatibilidad con Linux y macOS, evitando dependencias específicas de un sistema operativo cuando no sean necesarias.

No declares compatibilidad con plataformas que todavía no hayan sido verificadas.

## Documentación del entorno

Generá `docs/setup.html`, en castellano, con instrucciones completas y reproducibles para configurar FormigArs en nuevas máquinas.

Incluí:

- Instalación de herramientas y prerrequisitos.
- Instalación y configuración de PowerShell 7 en Windows.
- Configuración de UTF-8 cuando corresponda.
- Instalación de Python y uv.
- Clonación del repositorio.
- Reconstrucción del entorno virtual a partir de los archivos versionados.
- Ejecución de la aplicación, los tests y las herramientas de calidad.
- Instrucciones diferenciadas para Windows, Linux, WSL2 y macOS.
- Solución de problemas frecuentes.

Mantené este documento actualizado durante el desarrollo.

## Seguimiento

Mantené actualizado el roadmap Markdown y regenerá su versión HTML conforme avancemos.

Antes de implementar, presentame el plan actualizado de E00, considerando la configuración manual que ya está completada. Identificá las decisiones arquitectónicas pendientes y solicitá mi aprobación para los cambios significativos.

No marques historias como completadas sin verificar sus criterios de aceptación.