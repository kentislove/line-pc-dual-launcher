import os

def scan_text_safety(text, label=""):
    dangerous_bytes = {
        0x5C: '\\',
        0x7C: '|',
        0x5E: '^',
        0x22: '"',
        0x26: '&',
        0x3E: '>',
        0x3C: '<'
    }
    issues = []
    for char in text:
        if ord(char) > 127:
            try:
                b = char.encode('cp950')
                for byte in b:
                    if byte in dangerous_bytes:
                        issues.append((char, hex(byte), dangerous_bytes[byte]))
            except Exception as e:
                issues.append((char, 'encode_error', str(e)))
                
    if issues:
        print(f"[{label}] 發現衝碼字 (共 {len(issues)} 處):", issues)
    else:
        print(f"[{label}] 恭喜！全文字元 100% 通過 Big5 安全檢查，無任何衝碼字！")
    return len(issues) == 0

line_dual_bat = '''@echo off
title LINE 電腦版一鍵雙開工具

echo ======================================================
echo          LINE 電腦版一鍵雙開工具 (自動檢測與啟動)
echo ======================================================
echo.

REM 步驟一：自動偵測電腦上的 LINE 核心執行檔位置 (優先採用官方啟動器 LineLauncher)
set "LINE_EXE="
if exist "%LocalAppData%\\LINE\\bin\\LineLauncher.exe" set "LINE_EXE=%LocalAppData%\\LINE\\bin\\LineLauncher.exe"
if "%LINE_EXE%"=="" if exist "%LocalAppData%\\LINE\\bin\\current\\LINE.exe" set "LINE_EXE=%LocalAppData%\\LINE\\bin\\current\\LINE.exe"
if "%LINE_EXE%"=="" if exist "%LocalAppData%\\LINE\\bin\\LINE.exe" set "LINE_EXE=%LocalAppData%\\LINE\\bin\\LINE.exe"

if "%LINE_EXE%"=="" if exist "%ProgramFiles%\\LINE\\bin\\LineLauncher.exe" set "LINE_EXE=%ProgramFiles%\\LINE\\bin\\LineLauncher.exe"
if "%LINE_EXE%"=="" if exist "%ProgramFiles%\\LINE\\bin\\current\\LINE.exe" set "LINE_EXE=%ProgramFiles%\\LINE\\bin\\current\\LINE.exe"
if "%LINE_EXE%"=="" if exist "%ProgramFiles%\\LINE\\bin\\LINE.exe" set "LINE_EXE=%ProgramFiles%\\LINE\\bin\\LINE.exe"

if "%LINE_EXE%"=="" if exist "%ProgramFiles(x86)%\\LINE\\bin\\LineLauncher.exe" set "LINE_EXE=%ProgramFiles(x86)%\\LINE\\bin\\LineLauncher.exe"
if "%LINE_EXE%"=="" if exist "%ProgramFiles(x86)%\\LINE\\bin\\current\\LINE.exe" set "LINE_EXE=%ProgramFiles(x86)%\\LINE\\bin\\current\\LINE.exe"
if "%LINE_EXE%"=="" if exist "%ProgramFiles(x86)%\\LINE\\bin\\LINE.exe" set "LINE_EXE=%ProgramFiles(x86)%\\LINE\\bin\\LINE.exe"

if "%LINE_EXE%"=="" goto NO_LINE

REM 步驟二：全磁碟槽自動搜尋沙盒隔離軟體 (支援 C, D, E, F, G 槽與各版本)
set "SANDBOX_EXE="
if exist "%ProgramFiles%\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=%ProgramFiles%\\Sandboxie-Plus\\Start.exe"
if exist "%ProgramFiles%\\Sandboxie\\Start.exe" set "SANDBOX_EXE=%ProgramFiles%\\Sandboxie\\Start.exe"
if exist "%ProgramFiles(x86)%\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=%ProgramFiles(x86)%\\Sandboxie-Plus\\Start.exe"
if exist "%ProgramFiles(x86)%\\Sandboxie\\Start.exe" set "SANDBOX_EXE=%ProgramFiles(x86)%\\Sandboxie\\Start.exe"

if "%SANDBOX_EXE%"=="" if exist "C:\\Program Files\\Sandboxie\\Start.exe" set "SANDBOX_EXE=C:\\Program Files\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "C:\\Program Files\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=C:\\Program Files\\Sandboxie-Plus\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "C:\\Program Files (x86)\\Sandboxie\\Start.exe" set "SANDBOX_EXE=C:\\Program Files (x86)\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "C:\\Sandboxie\\Start.exe" set "SANDBOX_EXE=C:\\Sandboxie\\Start.exe"

if "%SANDBOX_EXE%"=="" if exist "D:\\Program Files\\Sandboxie\\Start.exe" set "SANDBOX_EXE=D:\\Program Files\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "D:\\Program Files\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=D:\\Program Files\\Sandboxie-Plus\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "D:\\Program Files (x86)\\Sandboxie\\Start.exe" set "SANDBOX_EXE=D:\\Program Files (x86)\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "D:\\Sandboxie\\Start.exe" set "SANDBOX_EXE=D:\\Sandboxie\\Start.exe"

if "%SANDBOX_EXE%"=="" if exist "E:\\Program Files\\Sandboxie\\Start.exe" set "SANDBOX_EXE=E:\\Program Files\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "E:\\Program Files\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=E:\\Program Files\\Sandboxie-Plus\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "E:\\Program Files (x86)\\Sandboxie\\Start.exe" set "SANDBOX_EXE=E:\\Program Files (x86)\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "E:\\Sandboxie\\Start.exe" set "SANDBOX_EXE=E:\\Sandboxie\\Start.exe"

if "%SANDBOX_EXE%"=="" if exist "F:\\Program Files\\Sandboxie\\Start.exe" set "SANDBOX_EXE=F:\\Program Files\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "F:\\Program Files\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=F:\\Program Files\\Sandboxie-Plus\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "F:\\Program Files (x86)\\Sandboxie\\Start.exe" set "SANDBOX_EXE=F:\\Program Files (x86)\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "F:\\Sandboxie\\Start.exe" set "SANDBOX_EXE=F:\\Sandboxie\\Start.exe"

if "%SANDBOX_EXE%"=="" if exist "G:\\Program Files\\Sandboxie\\Start.exe" set "SANDBOX_EXE=G:\\Program Files\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "G:\\Program Files\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=G:\\Program Files\\Sandboxie-Plus\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "G:\\Program Files (x86)\\Sandboxie\\Start.exe" set "SANDBOX_EXE=G:\\Program Files (x86)\\Sandboxie\\Start.exe"
if "%SANDBOX_EXE%"=="" if exist "G:\\Sandboxie\\Start.exe" set "SANDBOX_EXE=G:\\Sandboxie\\Start.exe"

if "%SANDBOX_EXE%"=="" goto NO_SANDBOX

REM 步驟三：一切就緒，啟動主帳號與第二帳號
echo 【啟動中】正在為您啟動第一個 LINE (主帳號)...
start "" "%LINE_EXE%"

echo 【啟動中】正在為您在獨立隔離箱中啟動第二個 LINE (第二帳號)...
"%SANDBOX_EXE%" /box:DefaultBox "%LINE_EXE%"

echo.
echo ======================================================
echo 【完成】兩個 LINE 視窗已順利為您喚起！
echo 提示：第二個視窗外圍帶有亮色保護邊框，請安心登入。
echo ======================================================
echo 本視窗將於 3 秒後自動關閉...
timeout /t 3 >nul
exit /b 0

:NO_LINE
echo 【重要提示】在這台電腦上找不到 LINE 電腦版！
echo ------------------------------------------------------------------
echo 說明：
echo 本工具為「雙開輔助工具」，使用前提為該電腦原本就已經安裝好 LINE 電腦版。
echo 若這台新電腦還未安裝過 LINE，請先至 LINE 官方網站下載安裝：
echo https://line.me/
echo.
echo 安裝完成後，再次點擊本按鈕，即可享受一鍵雙開！
echo ------------------------------------------------------------------
echo.
pause
exit /b 1

:NO_SANDBOX
REM 檢查當前資料夾是否有內建的安裝檔
set "LOCAL_INSTALLER="
for %%F in ("%~dp0Sandboxie*.exe") do set "LOCAL_INSTALLER=%%~fF"

if not "%LOCAL_INSTALLER%"=="" goto RUN_LOCAL_INSTALLER

REM 資料夾內沒有安裝檔時的處理
echo 【溫馨提醒】偵測到這台電腦目前還未安裝隔離工具 (Sandboxie)！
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

:RUN_LOCAL_INSTALLER
echo 【貼心提示】偵測到這台電腦還未安裝隔離工具，但本資料夾已附帶正版安裝檔！
echo ------------------------------------------------------------------
echo 說明：
echo 第一次在全新電腦使用時，只需花三十秒快速安裝隔離核心。
echo 安裝完成後，以後只要點擊本按鈕就能永遠一鍵雙開！
echo ------------------------------------------------------------------
echo.
echo 請問是否要立刻啟動安裝精靈？
set /p run_choice="請輸入 Y (啟動安裝) 或 N (離開)，然後按 Enter: "
if /i "%run_choice%"=="Y" (
    echo 正在為您啟動安裝程式，請依畫面提示點選下一步完成安裝...
    start "" "%LOCAL_INSTALLER%"
)
echo.
echo 安裝完成後，請再次點擊本按鈕，即可享受一鍵雙開！
pause
exit /b 0
'''

create_shortcut_bat = '''@echo off
title 建立 LINE 雙開桌面快捷圖示

echo ======================================================
echo           正在為您建立 LINE 雙開桌面專屬圖示
echo ======================================================
echo.

powershell -ExecutionPolicy Bypass -File "%~dp0create_shortcut.ps1"

echo.
echo 【完成】桌面圖示已建立！已自動套用專屬雙開圖示。
echo 您可以直接至桌面查看「LINE一鍵雙開」圖示。
echo.
pause
'''

ok1 = scan_text_safety(line_dual_bat, "LINE一鍵雙開.bat")
ok2 = scan_text_safety(create_shortcut_bat, "建立桌面快捷圖示.bat")

if ok1 and ok2:
    target_dir = r"f:\雜記\LINE一鍵雙開分享工具"
    p1 = os.path.join(target_dir, "LINE一鍵雙開.bat")
    with open(p1, "w", encoding="cp950", newline="\r\n") as f:
        f.write(line_dual_bat)
    print("寫入成功 (CP950):", p1)

    p2 = os.path.join(target_dir, "建立桌面快捷圖示.bat")
    with open(p2, "w", encoding="cp950", newline="\r\n") as f:
        f.write(create_shortcut_bat)
    print("寫入成功 (CP950):", p2)
