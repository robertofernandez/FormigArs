@echo off
setlocal EnableExtensions
pushd "%~dp0.." || exit /b 1

set "QT_QPA_PLATFORM=offscreen"
set "PYTEST_QT_API=pyside6"

uv run --locked pytest
set "result=%ERRORLEVEL%"
if not "%result%"=="0" goto done

uv run --locked python -m formigars --smoke
set "result=%ERRORLEVEL%"

:done
popd
exit /b %result%
