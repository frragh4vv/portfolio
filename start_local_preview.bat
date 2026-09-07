@echo off
title Lando Norris Clone Local Server
cd /d "%~dp0"
echo ====================================================
echo Starting local web server on http://localhost:8085 ...
echo Press Ctrl+C in this window to stop the server.
echo ====================================================
start "" http://localhost:8085
python -m http.server 8085

