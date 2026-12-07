@echo off
cd /d "%~dp0"
echo Installing Moneyfront (first run only)...
if not exist node_modules call npm install
echo.
echo Starting Moneyfront on http://localhost:3000
start "" http://localhost:3000
node server.js
pause
