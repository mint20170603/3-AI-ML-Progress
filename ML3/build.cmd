@echo off
rem Makes the product of this folder.  README.md explains it.
rem There are no labels here, because Windows can miss them in a copy with other line endings.
setlocal
set "TOOL=%~dp0tools\make.py"
set "PY=%~dp0python\python.exe"
set "CODE=1"
if not exist "%PY%" set "PY=python"
if not exist "%TOOL%" echo The folder tools is not beside this file.  Unpack or copy the whole folder first.
if exist "%TOOL%" "%PY%" -I -B -X utf8 "%TOOL%" %*
if exist "%TOOL%" set "CODE=%ERRORLEVEL%"
if "%CODE%"=="9009" echo This folder has no python\, and no Python is installed.  Install Python 3.10 or later.
if "%~1"=="" pause
exit /b %CODE%
