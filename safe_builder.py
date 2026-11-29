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
    
    # 逐字檢查中文字元之 Big5 位元組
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

# 1. LINE一鍵雙開.bat 內容 (完全避開 徑、尚、回、功、許、蓋 等衝碼字，且採用 goto 標籤架構)
line_dual_bat = '''@echo off
title LINE 電腦版一鍵雙開工具

echo ======================================================
echo          LINE 電腦版一鍵雙開工具 (自動檢測與啟動)
echo ======================================================
echo.

REM 步驟一：自動偵測電腦上的 LINE 安裝位置
set "LINE_EXE="
if exist "%LocalAppData%\\LINE\\bin\\LINE.exe" set "LINE_EXE=%LocalAppData%\\LINE\\bin\\LINE.exe"
if exist "%LocalAppData%\\LINE\\bin\\current\\LINE.exe" set "LINE_EXE=%LocalAppData%\\LINE\\bin\\current\\LINE.exe"
if exist "%ProgramFiles%\\LINE\\bin\\LINE.exe" set "LINE_EXE=%ProgramFiles%\\LINE\\bin\\LINE.exe"
if exist "%ProgramFiles(x86)%\\LINE\\bin\\LINE.exe" set "LINE_EXE=%ProgramFiles(x86)%\\LINE\\bin\\LINE.exe"

if "%LINE_EXE%"=="" goto NO_LINE

REM 步驟二：自動偵測沙盒隔離軟體
set "SANDBOX_EXE="
if exist "C:\\Program Files\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=C:\\Program Files\\Sandboxie-Plus\\Start.exe"
if exist "C:\\Program Files\\Sandboxie\\Start.exe" set "SANDBOX_EXE=C:\\Program Files\\Sandboxie\\Start.exe"
if exist "%ProgramFiles%\\Sandboxie-Plus\\Start.exe" set "SANDBOX_EXE=%ProgramFiles%\\Sandboxie-Plus\\Start.exe"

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
'''

# 2. 建立桌面快捷圖示.bat 內容 (檔名與內容避開「徑」字，改用「快捷圖示」)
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

# 執行安全掃描
ok1 = scan_text_safety(line_dual_bat, "LINE一鍵雙開.bat")
ok2 = scan_text_safety(create_shortcut_bat, "建立桌面快捷圖示.bat")

if ok1 and ok2:
    target_dir = r"f:\雜記\LINE一鍵雙開分享工具"
    
    # 寫入 CP950 / Big5 編碼批次檔 (使用 CRLF 標準換行)
    p1 = os.path.join(target_dir, "LINE一鍵雙開.bat")
    with open(p1, "w", encoding="cp950", newline="\r\n") as f:
        f.write(line_dual_bat)
    print("寫入成功 (CP950):", p1)

    p2 = os.path.join(target_dir, "建立桌面快捷圖示.bat")
    with open(p2, "w", encoding="cp950", newline="\r\n") as f:
        f.write(create_shortcut_bat)
    print("寫入成功 (CP950):", p2)
