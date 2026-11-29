$wsh = New-Object -ComObject WScript.Shell

# 取得腳本所在的真實目錄 (動態支援任何下載或存放路徑)
$scriptDir = $PSScriptRoot
if (-not $scriptDir) {
    $scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
}
if (-not $scriptDir) {
    $scriptDir = (Get-Location).Path
}

# 取得目前使用者實際的桌面路徑 (支援跨磁區如 E:\ 等自訂桌面位置)
$desktop = [Environment]::GetFolderPath('Desktop')
Write-Output "目標桌面路徑: $desktop"
Write-Output "工具所在目錄: $scriptDir"

# 捷徑目標檔案、工作目錄與專屬 ICO 圖示 (以動態相對路徑組合成絕對路徑)
$targetBat = Join-Path $scriptDir "LINE一鍵雙開.bat"
$workDir   = $scriptDir
$iconPath  = Join-Path $scriptDir "LINE雙開圖示.ico"

# 建立桌面捷徑
$shortcutPath = Join-Path $desktop "LINE一鍵雙開.lnk"
$shortcut = $wsh.CreateShortcut($shortcutPath)
$shortcut.TargetPath = $targetBat
$shortcut.WorkingDirectory = $workDir
$shortcut.IconLocation = "$iconPath, 0"
$shortcut.Description = "LINE 電腦版一鍵雙開工具"
$shortcut.Save()

Write-Output "捷徑建立結果: $(Test-Path $shortcutPath)"
