@echo off
chcp 65001 >nul
echo ============================================
echo   REAPER + Dify 자동 설치 스크립트
echo ============================================
echo.

:: 현재 디렉토리 저장
set PROJECT_DIR=%~dp0

:: =========================================
:: Step 1: Python 가상환경 & Bridge Server
:: =========================================
echo [1/4] Python 가상환경 생성 중...
cd /d "%PROJECT_DIR%bridge-server"

if not exist "venv" (
    python -m venv venv
    echo       가상환경 생성 완료
) else (
    echo       가상환경이 이미 존재합니다
)

echo [2/4] Python 패키지 설치 중...
call venv\Scripts\activate.bat
pip install -r requirements.txt --quiet
echo       패키지 설치 완료

:: =========================================
:: Step 2: REAPER distant API 설정
:: =========================================
echo [3/4] REAPER distant API 설정 중...
pip install python-reapy --quiet
python -c "import reapy; reapy.configure_reaper()" 2>nul
if %errorlevel% neq 0 (
    echo       [!] REAPER가 실행 중이지 않거나 설정에 실패했습니다.
    echo       [!] REAPER를 먼저 실행한 후 이 스크립트를 다시 실행해주세요.
    echo       [!] 또는 수동으로: python -c "import reapy; reapy.configure_reaper()"
) else (
    echo       distant API 설정 완료 - REAPER를 재시작해주세요
)

:: =========================================
:: Step 3: Dify Docker 설치
:: =========================================
echo [4/4] Dify 셀프호스팅 설치 중...
cd /d "%PROJECT_DIR%"

if not exist "dify-docker" (
    echo       Dify 저장소 클론 중...
    git clone https://github.com/langgenius/dify.git dify-docker --depth 1
    echo       클론 완료
) else (
    echo       Dify 저장소가 이미 존재합니다
)

cd /d "%PROJECT_DIR%dify-docker\docker"

if not exist ".env" (
    copy .env.example .env >nul
    echo       .env 파일 생성 완료
)

echo       Docker Compose로 Dify 시작 중...
docker compose up -d
if %errorlevel% neq 0 (
    echo       [!] Docker Compose 실패. Docker Desktop이 실행 중인지 확인해주세요.
    pause
    exit /b 1
)

echo.
echo ============================================
echo   설치 완료!
echo ============================================
echo.
echo   Dify 웹 UI:        http://localhost/install
echo   Bridge Server:      아래 명령으로 실행
echo.
echo   Bridge Server 실행 방법:
echo     cd "%PROJECT_DIR%bridge-server"
echo     venv\Scripts\activate
echo     uvicorn main:app --reload --port 8000
echo.
echo   다음 단계:
echo     1. REAPER를 재시작하세요 (distant API 적용)
echo     2. Dify (http://localhost/install) 에서 관리자 계정 생성
echo     3. Dify에서 워크플로우 가져오기:
echo        Studio > 앱 만들기 > DSL 가져오기 > dify\reaper-eq-workflow.yml
echo     4. LLM 공급자 설정 (Settings > Model Provider > OpenAI API Key)
echo     5. Bridge Server 실행 후 채팅 시작!
echo.
pause
