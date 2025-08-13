import PyInstaller.__main__
import os
import shutil

# 打包配置
app_name = "必剪字幕导出工具"
script_path = "GUI.py"
icon_path = "TablerScissorsOff.ico"
version_info = "1.0.0"

# 清理旧构建
if os.path.exists("dist"):
    shutil.rmtree("dist")
if os.path.exists("build"):
    shutil.rmtree("build")

# 构建参数
params = [
    script_path,
    "--name", app_name,
    "--onefile",
    "--windowed",
    "--clean",
    "--add-data", "TablerScissorsOff.ico;.",
    "--icon", icon_path
]
# 执行打包
PyInstaller.__main__.run(params)

print(f"\n打包完成！EXE文件位于: dist/{app_name}.exe")