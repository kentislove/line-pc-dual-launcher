@echo off
@chcp 65001 >nul
title 建立 LINE 雙開桌面捷徑

echo ======================================================
echo           正在為您建立 LINE 雙開桌面專屬捷徑
echo ======================================================
echo.

powershell -ExecutionPolicy Bypass -File "%~dp0create_shortcut.ps1"

echo.
echo 【完成】桌面捷徑已建立！已自動套用專屬雙開圖示。
echo 您可以直接回到桌面查看「LINE一鍵雙開」按鈕。
echo.
pause
