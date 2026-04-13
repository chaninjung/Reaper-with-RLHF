@echo off
chcp 65001 >nul
echo Bridge Server 시작 중...
cd /d "%~dp0bridge-server"
call venv\Scripts\activate.bat
uvicorn main:app --reload --port 8000
