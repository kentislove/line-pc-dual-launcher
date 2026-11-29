import os
import shutil
import zipfile

source_dir = r"F:\雜記\LINE一鍵雙開分享工具"
stage_dir = os.path.join(source_dir, "dist_stage", "LINE一鍵雙開_離線全包懶人版")
zip_path = os.path.join(source_dir, "LINE_PC_Dual_Launcher_v1.0.0_Offline.zip")

# 1. 建立打包暫存目錄
if os.path.exists(stage_dir):
    shutil.rmtree(stage_dir)
os.makedirs(stage_dir, exist_ok=True)

# 2. 挑選發行專用核心檔案
release_files = [
    "LINE一鍵雙開.bat",
    "建立桌面快捷圖示.bat",
    "create_shortcut.ps1",
    "Sandboxie-Classic-x64-v5.74.1.exe",
    "LINE雙開圖示.ico",
    "LINE雙開圖示.png",
    "說明文件.txt",
    "README.md",
]

for filename in release_files:
    src = os.path.join(source_dir, filename)
    dst = os.path.join(stage_dir, filename)
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"已加入檔案: {filename}")
    else:
        print(f"[警告] 找不到檔案: {filename}")

# 3. 建立 ZIP 壓縮檔
if os.path.exists(zip_path):
    os.remove(zip_path)

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(stage_dir):
        for file in files:
            full_path = os.path.join(root, file)
            # 在壓縮檔內保持以「LINE一鍵雙開_離線全包懶人版」為根目錄
            rel_path = os.path.relpath(full_path, os.path.dirname(stage_dir))
            zipf.write(full_path, rel_path)

print(f"成功打包 ZIP: {zip_path}")
print(f"ZIP 檔案大小: {os.path.getsize(zip_path):,} 位元組")
