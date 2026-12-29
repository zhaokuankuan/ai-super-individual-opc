# 交付包复跑

在 Windows 仓库副本运行，先安装 Chrome、含 tkinter 的 Python 3.12，并确认 Windows 提供 Microsoft Huihui Desktop 语音。以下脚本会重建本轮同名文件。请在副本中操作，编辑过的交付文件应单独保存。

~~~powershell
python -m pip install playwright pillow imageio-ffmpeg pymupdf python-pptx openpyxl
$env:PYTHONUTF8='1'
$env:PYTHONDONTWRITEBYTECODE='1'
python production/art.py
python production/media.py
python production/editorial.py
python production/finish.py
python production/tools.py
python production/addons.py
python production/upgrade.py
python production/verify.py
python production/package.py
python production/check_packages.py
python production/test_client.py
~~~

使用 lab/art 中的模拟图片、lab/files 原附件、examples 表格和 runs/087 纯色测试图。每个 ZIP 包含 files 和 reference 两个目录。verify.py 读取实际文件并保存预览和检查记录，check_packages.py 在临时目录解压，验证文件哈希、链接和独立 HTML 加载。

个别附件保留了仓库的旧版文件供比对。视频为静态插画或示意图配字幕与合成语音。修改时间轴后请重新检查字幕、画面和语音。输出目录含 100 个独立包，仓库压缩包会同时包含单项包与未压缩文件。
