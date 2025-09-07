@echo off
echo ========================================
echo    Gold Price Analysis System
echo ========================================
echo.

echo [1/2] Running Backend Analysis...
py analysis.py
echo.

echo [2/2] Starting Web Server...
echo Server will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
py server.py

pause
