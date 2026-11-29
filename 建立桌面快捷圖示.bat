@echo off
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
