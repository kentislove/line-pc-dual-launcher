@echo off
title LINE 電腦版一鍵雙開工具

echo ======================================================
echo          LINE 電腦版一鍵雙開工具 (自動檢測與啟動)
echo ======================================================
echo.

REM 步驟一：自動偵測電腦上的 LINE 安裝位置
set "LINE_EXE="
if exist "%LocalAppData%\LINE\bin\LINE.exe" set "LINE_EXE=%LocalAppData%\LINE\bin\LINE.exe"
if exist "%LocalAppData%\LINE\bin\current\LINE.exe" set "LINE_EXE=%LocalAppData%\LINE\bin\current\LINE.exe"
if exist "%ProgramFiles%\LINE\bin\LINE.exe" set "LINE_EXE=%ProgramFiles%\LINE\bin\LINE.exe"
if exist "%ProgramFiles(x86)%\LINE\bin\LINE.exe" set "LINE_EXE=%ProgramFiles(x86)%\LINE\bin\LINE.exe"

if "%LINE_EXE%"=="" goto NO_LINE

REM 步驟二：自動偵測沙盒隔離軟體
set "SANDBOX_EXE="
if exist "C:\Program Files\Sandboxie-Plus\Start.exe" set "SANDBOX_EXE=C:\Program Files\Sandboxie-Plus\Start.exe"
if exist "C:\Program Files\Sandboxie\Start.exe" set "SANDBOX_EXE=C:\Program Files\Sandboxie\Start.exe"
if exist "%ProgramFiles%\Sandboxie-Plus\Start.exe" set "SANDBOX_EXE=%ProgramFiles%\Sandboxie-Plus\Start.exe"

if "%SANDBOX_EXE%"=="" goto NO_SANDBOX

REM 步驟三：一切就緒，啟動主帳號與第二帳號
echo 【啟動中】正在為您啟動第一個 LINE (主帳號)...
start "" "%LINE_EXE%"

echo 【啟動中】正在為您在獨立隔離箱中啟動第二個 LINE (第二帳號)...
start "" "%SANDBOX_EXE%" /box:DefaultBox "%LINE_EXE%"

echo.
echo 【完成】兩個 LINE 視窗已順利為您喚起！
timeout /t 3 >nul
exit /b 0

:NO_LINE
echo 【錯誤提示】在這台電腦上找不到 LINE 電腦版！
echo 請先確認這台電腦是否已經安裝好官方的 LINE 電腦版。
echo.
pause
exit /b 1

:NO_SANDBOX
echo 【溫馨提醒】偵測到這台電腦目前還未安裝隔離工具 (Sandboxie-Plus)！
echo ------------------------------------------------------------------
echo 說明：
echo 因為 LINE 原廠有防護限制，必須透過免費開源的沙盒工具進行隔離，
echo 才能在同一台電腦安全開出第二個互不衝突的 LINE 視窗。
echo ------------------------------------------------------------------
echo.
echo 請問是否要立刻開啟官方安全下載網站？
set /p user_choice="請輸入 Y (開啟下載網頁) 或 N (離開)，然後按 Enter: "
if /i "%user_choice%"=="Y" start https://sandboxie-plus.com/downloads/
echo.
echo 請下載安裝完成後，再次點擊本按鈕，就能永遠享受一鍵雙開囉！
pause
exit /b 1
