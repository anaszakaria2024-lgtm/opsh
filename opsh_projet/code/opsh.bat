@echo off
chcp 65001 >nul
cd /d "%~dp0"
python opsh.py
if errorlevel 1 (
  echo.
  echo Une erreur est survenue. Verifiez que Python 3 est installe et ajoute au PATH.
  pause
)
