# 离线生产和验证

使用 Windows、Chrome、Python 3.12 以上版本。当前验证环境为 Python 3.14。仓库根目录运行以下命令。

~~~powershell
python -m pip install -r production/requirements.txt
python production/build.py doctor
python production/build.py verify
~~~

requirements.txt 固定本次验证所用的直接依赖版本。doctor 检查依赖、Chrome 和清单。verify 对照已保存的成品、生成内容和校验记录，运行浏览器及交付回归，不刷新仓库中的预览。禁用 Python 优化模式。

## 更新项目

主数据在 data/projects.json。每项 n 为三位连续编号，name、brief、task、method、check 用于生成提示词，need、output、qa 为交付规则，practice 和 repair 为练习与返修。parts 等字段供原样稿工作台使用。files 是逐项批准的交付目录相对路径，primary 必须在清单中。新增成品先人工检查内容与用途，再更新清单。不要用扫描结果自动批准文件。

~~~powershell
python production/build.py build --id 022
python production/build.py all
~~~

build --id 更新指定项目的文档、Skill、预览、验证记录、制作包和共享索引。all 更新全部项目并回归。二者均以现有成品为输入。项目页的收件、首个提示词、制作指导和核对返修段由 publish.py 同步，历史实操、外部来源和其他手写段落保留。修改模拟题后还要核对旧截图和独立素材脚本是否需要重做。未改项目保持原有独立包，发布前运行全量验证。

## 重制原始素材

仅在独立仓库副本操作，重制会覆盖同名文件。需要 tkinter 与 Microsoft Huihui Desktop 语音，使用 lab/art、lab/files、examples 和 runs/087 内部素材。

~~~powershell
python production/build.py doctor --media
python production/build.py all --media
~~~

按顺序运行 art、media、editorial、finish、tools、addons、upgrade，再生成预览、检查记录、制作包及交付说明。浏览器、字体和音视频编码环境可能影响二进制内容，发布前复核画面、语音、字幕和打印效果。

## 离线发行

在 Git 工作树中运行 `python production/build.py release`。通过全量验证后从 Git 跟踪路径读取当前工作区文件，生成 dist/opc-learn.zip、dist/opc-practice.zip、dist/opc-full.zip 与 SHA256SUMS。先检查 git status，确保新增发行文件已纳入 Git，且无客户资料。发行目录不入库。发行包只供内部练习与制作，不可当客户定稿。
