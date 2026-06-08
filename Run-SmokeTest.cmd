@echo off
setlocal
set "ROOT=%~dp0"
set "NODE_EXE=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe"

if not exist "%NODE_EXE%" (
  echo Bundled Node.js not found:
  echo %NODE_EXE%
  exit /b 1
)

"%NODE_EXE%" "%ROOT%tests\smoke-test.js"
