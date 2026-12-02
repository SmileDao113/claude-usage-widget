@echo off
chcp 65001 >nul 2>&1
setlocal
cd /d "%~dp0"
title Claude 사용량 위젯

if not exist "claude_usage_widget.py" goto NOSCRIPT

where python >nul 2>&1
if errorlevel 1 goto NOPYTHON

set "CLAUDEOK="
where claude >nul 2>&1
if not errorlevel 1 set "CLAUDEOK=1"
if not defined CLAUDEOK if exist "%USERPROFILE%\.local\bin\claude.exe" set "CLAUDEOK=1"
if not defined CLAUDEOK goto NOCLAUDE

if not exist "%USERPROFILE%\.claude\.credentials.json" goto NOLOGIN
goto LAUNCH


:LAUNCH
python -c "import PIL" >nul 2>&1
if errorlevel 1 (
    echo 그림 그리기용 Pillow 를 설치합니다...
    python -m pip install --user pillow
)
echo 위젯을 실행합니다. 화면 우측 상단을 확인하세요.
where pythonw >nul 2>&1
if errorlevel 1 goto LAUNCHFALLBACK
start "" pythonw "claude_usage_widget.py"
timeout /t 2 >nul
exit /b 0

:LAUNCHFALLBACK
start "" python "claude_usage_widget.py"
timeout /t 2 >nul
exit /b 0


:NOSCRIPT
echo.
echo [오류] claude_usage_widget.py 를 찾을 수 없습니다.
echo 이 배치 파일과 파이썬 파일을 같은 폴더에 두세요.
echo 현재 폴더: %CD%
echo.
pause
exit /b 1


:NOPYTHON
echo.
echo [오류] Python 이 설치되어 있지 않습니다.
echo.
echo 아래 명령으로 설치할 수 있습니다:
echo     winget install Python.Python.3.12
echo.
echo 설치할 때 "Add python.exe to PATH" 를 반드시 체크하세요.
echo 설치 후 이 창을 닫고 다시 실행하시면 됩니다.
echo.
pause
exit /b 1


:NOCLAUDE
echo.
echo Claude Code 가 설치되어 있지 않습니다.
echo 위젯이 사용량을 읽으려면 Claude Code 로그인이 한 번 필요합니다.
echo (코딩에 쓰실 필요는 없고, 로그인 정보만 쓰입니다.)
echo.
where winget >nul 2>&1
if errorlevel 1 goto NOWINGET
set /p ANSWER="지금 설치할까요? (Y/N): "
if /i not "%ANSWER%"=="Y" exit /b 1
echo.
winget install --id Anthropic.ClaudeCode -e --accept-source-agreements --accept-package-agreements
echo.
echo 설치가 끝났습니다. PATH 적용을 위해 이 창을 닫고 다시 실행해 주세요.
echo.
pause
exit /b 0

:NOWINGET
echo winget 을 찾을 수 없습니다. PowerShell 에서 아래를 실행하세요:
echo     irm https://claude.ai/install.ps1 ^| iex
echo.
pause
exit /b 1


:NOLOGIN
echo.
echo Claude Code 로그인 정보가 없습니다.
echo.
echo 잠시 후 claude 가 실행됩니다. 브라우저가 열리면 로그인하시고,
echo 로그인이 끝나 터미널로 돌아오면 Ctrl+C 를 눌러 빠져나오세요.
echo.
pause
call claude
echo.
if exist "%USERPROFILE%\.claude\.credentials.json" goto LAUNCH
echo 로그인 정보가 아직 생성되지 않았습니다.
echo 진단하려면: python claude_usage_widget.py --find
echo.
pause
exit /b 1
