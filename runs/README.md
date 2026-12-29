# 100 项离线实操记录

[返回首页](../README.md) · [从 001 开始](001/README.md) · [复跑方法](#复跑方法)

点项目名看四步截图、修订内容、提示词、Skill 与相关附件。点效果图直接看修订稿。

- 本轮在 Chrome 159 中按编号依次打开工作台，用独立页面载入修订稿。每项保存四张新截图，打印一份 PDF 并下载一份 TXT。100 份 TXT 均逐字节核对，PDF 均重开检查页数与文字。
- 另有 16 项网页或插件弹窗操作截图、15 项文件或程序检查记录。编号页列明实测范围。
- 使用模拟单与原有图片。视频、配音项目提供分镜或台词等文字样稿。未重新生成客户原片、音视频，未调用第三方账号。Skill 和提示词供复用，未安装到外部客户端。验收建议需结合原件核实。

## 复跑方法

仓库根目录运行。需要 Python 3.12（含 Tk）、Chrome、Node.js。复跑会更新对应编号下的输出，保留旧版时请在仓库副本中运行。

~~~powershell
python -m pip install playwright pymupdf pillow
python runs/replay.py
python runs/apps.py
python runs/attachments.py
python runs/catalog.py
~~~

只重跑 028 工作台可用 python runs/replay.py 028 028。截图使用 1320 × 850 视口，编辑框按内容展开。PDF 来自预览页打印样式。


## 图片定制

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[001 证件照换底](001/README.md)|[效果图](001/3.jpg) · [PDF](001/proof.pdf) · [TXT](001/result.txt)|—|
|[002 老照片修复](002/README.md)|[效果图](002/3.jpg) · [PDF](002/proof.pdf) · [TXT](002/result.txt)|—|
|[003 个人写真](003/README.md)|[效果图](003/3.jpg) · [PDF](003/proof.pdf) · [TXT](003/result.txt)|—|
|[004 情侣头像](004/README.md)|[效果图](004/3.jpg) · [PDF](004/proof.pdf) · [TXT](004/result.txt)|—|
|[005 宠物拟人画像](005/README.md)|[效果图](005/3.jpg) · [PDF](005/proof.pdf) · [TXT](005/result.txt)|—|
|[006 宠物纪念照](006/README.md)|[效果图](006/3.jpg) · [PDF](006/proof.pdf) · [TXT](006/result.txt)|—|
|[007 婚纱写真](007/README.md)|[效果图](007/3.jpg) · [PDF](007/proof.pdf) · [TXT](007/result.txt)|—|
|[008 成长纪念照](008/README.md)|[效果图](008/3.jpg) · [PDF](008/proof.pdf) · [TXT](008/result.txt)|—|
|[009 手机壁纸](009/README.md)|[效果图](009/3.jpg) · [PDF](009/proof.pdf) · [TXT](009/result.txt)|—|
|[010 表情包](010/README.md)|[效果图](010/3.jpg) · [PDF](010/proof.pdf) · [TXT](010/result.txt)|—|
|[011 微信头像](011/README.md)|[效果图](011/3.jpg) · [PDF](011/proof.pdf) · [TXT](011/result.txt)|—|
|[012 原创卡通形象](012/README.md)|[效果图](012/3.jpg) · [PDF](012/proof.pdf) · [TXT](012/result.txt)|—|
|[013 活动海报](013/README.md)|[效果图](013/3.jpg) · [PDF](013/proof.pdf) · [TXT](013/result.txt)|—|
|[014 品牌标志](014/README.md)|[效果图](014/3.jpg) · [PDF](014/proof.pdf) · [TXT](014/result.txt)|—|
|[015 装修效果图](015/README.md)|[效果图](015/3.jpg) · [PDF](015/proof.pdf) · [TXT](015/result.txt)|—|

## 电商服务

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[016 商品主图](016/README.md)|[效果图](016/3.jpg) · [PDF](016/proof.pdf) · [TXT](016/result.txt)|—|
|[017 商品详情页](017/README.md)|[效果图](017/3.jpg) · [PDF](017/proof.pdf) · [TXT](017/result.txt)|—|
|[018 商品批量换底](018/README.md)|[效果图](018/3.jpg) · [PDF](018/proof.pdf) · [TXT](018/result.txt)|—|
|[019 服装换装展示](019/README.md)|[效果图](019/3.jpg) · [PDF](019/proof.pdf) · [TXT](019/result.txt)|—|
|[020 产品场景图](020/README.md)|[效果图](020/3.jpg) · [PDF](020/proof.pdf) · [TXT](020/result.txt)|—|
|[021 商品宣传短片](021/README.md)|[效果图](021/3.jpg) · [PDF](021/proof.pdf) · [TXT](021/result.txt)|—|
|[022 商品标题优化](022/README.md)|[效果图](022/3.jpg) · [PDF](022/proof.pdf) · [TXT](022/result.txt)|—|
|[023 跨境商品翻译](023/README.md)|[效果图](023/3.jpg) · [PDF](023/proof.pdf) · [TXT](023/result.txt)|—|
|[024 印花手机壳与T恤](024/README.md)|[效果图](024/3.jpg) · [PDF](024/proof.pdf) · [TXT](024/result.txt)|—|
|[025 个性化礼品](025/README.md)|[效果图](025/3.jpg) · [PDF](025/proof.pdf) · [TXT](025/result.txt)|—|

## 视频制作

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[026 老照片动态纪念](026/README.md)|[效果图](026/3.jpg) · [PDF](026/proof.pdf) · [TXT](026/result.txt)|—|
|[027 生日祝福视频](027/README.md)|[效果图](027/3.jpg) · [PDF](027/proof.pdf) · [TXT](027/result.txt)|—|
|[028 婚礼创意视频](028/README.md)|[效果图](028/3.jpg) · [PDF](028/proof.pdf) · [TXT](028/result.txt)|—|
|[029 宠物搞笑短片](029/README.md)|[效果图](029/3.jpg) · [PDF](029/proof.pdf) · [TXT](029/result.txt)|—|
|[030 数字人商品讲解](030/README.md)|[效果图](030/3.jpg) · [PDF](030/proof.pdf) · [TXT](030/result.txt)|—|
|[031 产品宣传片](031/README.md)|[效果图](031/3.jpg) · [PDF](031/proof.pdf) · [TXT](031/result.txt)|—|
|[032 企业宣传片](032/README.md)|[效果图](032/3.jpg) · [PDF](032/proof.pdf) · [TXT](032/result.txt)|—|
|[033 门店探店宣传](033/README.md)|[效果图](033/3.jpg) · [PDF](033/proof.pdf) · [TXT](033/result.txt)|—|
|[034 短视频剪辑](034/README.md)|[效果图](034/3.jpg) · [PDF](034/proof.pdf) · [TXT](034/result.txt)|—|
|[035 视频翻译与配音](035/README.md)|[效果图](035/3.jpg) · [PDF](035/proof.pdf) · [TXT](035/result.txt)|—|

## 故事与漫剧

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[036 沙雕动画](036/README.md)|[效果图](036/3.jpg) · [PDF](036/proof.pdf) · [TXT](036/result.txt)|—|
|[037 原创漫剧](037/README.md)|[效果图](037/3.jpg) · [PDF](037/proof.pdf) · [TXT](037/result.txt)|—|
|[038 玄幻短剧](038/README.md)|[效果图](038/3.jpg) · [PDF](038/proof.pdf) · [TXT](038/result.txt)|—|
|[039 民间故事](039/README.md)|[效果图](039/3.jpg) · [PDF](039/proof.pdf) · [TXT](039/result.txt)|—|
|[040 历史故事](040/README.md)|[效果图](040/3.jpg) · [PDF](040/proof.pdf) · [TXT](040/result.txt)|—|
|[041 科普动画](041/README.md)|[效果图](041/3.jpg) · [PDF](041/proof.pdf) · [TXT](041/result.txt)|—|
|[042 睡前故事](042/README.md)|[效果图](042/3.jpg) · [PDF](042/proof.pdf) · [TXT](042/result.txt)|—|
|[043 儿童专属绘本](043/README.md)|[效果图](043/3.jpg) · [PDF](043/proof.pdf) · [TXT](043/result.txt)|网页操作与文件检查|
|[044 情侣纪念漫画](044/README.md)|[效果图](044/3.jpg) · [PDF](044/proof.pdf) · [TXT](044/result.txt)|—|
|[045 原创有声故事](045/README.md)|[效果图](045/3.jpg) · [PDF](045/proof.pdf) · [TXT](045/result.txt)|—|

## 自媒体

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[046 公众号图文](046/README.md)|[效果图](046/3.jpg) · [PDF](046/proof.pdf) · [TXT](046/result.txt)|—|
|[047 小红书图文](047/README.md)|[效果图](047/3.jpg) · [PDF](047/proof.pdf) · [TXT](047/result.txt)|—|
|[048 抖音知识科普](048/README.md)|[效果图](048/3.jpg) · [PDF](048/proof.pdf) · [TXT](048/result.txt)|—|
|[049 B站知识分享](049/README.md)|[效果图](049/3.jpg) · [PDF](049/proof.pdf) · [TXT](049/result.txt)|—|
|[050 YouTube 原创频道](050/README.md)|[效果图](050/3.jpg) · [PDF](050/proof.pdf) · [TXT](050/result.txt)|—|
|[051 每日资讯](051/README.md)|[效果图](051/3.jpg) · [PDF](051/proof.pdf) · [TXT](051/result.txt)|—|
|[052 AI 工具测评](052/README.md)|[效果图](052/3.jpg) · [PDF](052/proof.pdf) · [TXT](052/result.txt)|—|
|[053 家庭教育资料账号](053/README.md)|[效果图](053/3.jpg) · [PDF](053/proof.pdf) · [TXT](053/result.txt)|—|
|[054 英语学习账号](054/README.md)|[效果图](054/3.jpg) · [PDF](054/proof.pdf) · [TXT](054/result.txt)|—|
|[055 原创虚拟角色账号](055/README.md)|[效果图](055/3.jpg) · [PDF](055/proof.pdf) · [TXT](055/result.txt)|—|

## 数字资料

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[056 PPT 模板](056/README.md)|[效果图](056/3.jpg) · [PDF](056/proof.pdf) · [TXT](056/result.txt)|文件检查|
|[057 Excel 模板](057/README.md)|[效果图](057/3.jpg) · [PDF](057/proof.pdf) · [TXT](057/result.txt)|文件检查|
|[058 简历模板](058/README.md)|[效果图](058/3.jpg) · [PDF](058/proof.pdf) · [TXT](058/result.txt)|—|
|[059 儿童学习资料](059/README.md)|[效果图](059/3.jpg) · [PDF](059/proof.pdf) · [TXT](059/result.txt)|—|
|[060 英语学习资料](060/README.md)|[效果图](060/3.jpg) · [PDF](060/proof.pdf) · [TXT](060/result.txt)|—|
|[061 面试题库](061/README.md)|[效果图](061/3.jpg) · [PDF](061/proof.pdf) · [TXT](061/result.txt)|—|
|[062 电子书](062/README.md)|[效果图](062/3.jpg) · [PDF](062/proof.pdf) · [TXT](062/result.txt)|—|
|[063 旅游攻略](063/README.md)|[效果图](063/3.jpg) · [PDF](063/proof.pdf) · [TXT](063/result.txt)|—|
|[064 行业资料包](064/README.md)|[效果图](064/3.jpg) · [PDF](064/proof.pdf) · [TXT](064/result.txt)|—|
|[065 提示词合集](065/README.md)|[效果图](065/3.jpg) · [PDF](065/proof.pdf) · [TXT](065/result.txt)|—|
|[066 Skills 工具包](066/README.md)|[效果图](066/3.jpg) · [PDF](066/proof.pdf) · [TXT](066/result.txt)|文件检查|
|[067 自动化工作流包](067/README.md)|[效果图](067/3.jpg) · [PDF](067/proof.pdf) · [TXT](067/result.txt)|网页操作|
|[068 可打印素材](068/README.md)|[效果图](068/3.jpg) · [PDF](068/proof.pdf) · [TXT](068/result.txt)|—|
|[069 自律打卡计划](069/README.md)|[效果图](069/3.jpg) · [PDF](069/proof.pdf) · [TXT](069/result.txt)|—|
|[070 付费知识库](070/README.md)|[效果图](070/3.jpg) · [PDF](070/proof.pdf) · [TXT](070/result.txt)|—|

## 办公接单

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[071 简历优化](071/README.md)|[效果图](071/3.jpg) · [PDF](071/proof.pdf) · [TXT](071/result.txt)|—|
|[072 PPT 代制作](072/README.md)|[效果图](072/3.jpg) · [PDF](072/proof.pdf) · [TXT](072/result.txt)|文件检查|
|[073 Excel 数据处理](073/README.md)|[效果图](073/3.jpg) · [PDF](073/proof.pdf) · [TXT](073/result.txt)|文件检查|
|[074 PDF 批量处理](074/README.md)|[效果图](074/3.jpg) · [PDF](074/proof.pdf) · [TXT](074/result.txt)|文件检查|
|[075 数据分析报告](075/README.md)|[效果图](075/3.jpg) · [PDF](075/proof.pdf) · [TXT](075/result.txt)|—|
|[076 商业计划书](076/README.md)|[效果图](076/3.jpg) · [PDF](076/proof.pdf) · [TXT](076/result.txt)|文件检查|
|[077 标书辅助制作](077/README.md)|[效果图](077/3.jpg) · [PDF](077/proof.pdf) · [TXT](077/result.txt)|文件检查|
|[078 文档排版转换](078/README.md)|[效果图](078/3.jpg) · [PDF](078/proof.pdf) · [TXT](078/result.txt)|—|
|[079 录音转写与纪要](079/README.md)|[效果图](079/3.jpg) · [PDF](079/proof.pdf) · [TXT](079/result.txt)|—|
|[080 企业宣传材料](080/README.md)|[效果图](080/3.jpg) · [PDF](080/proof.pdf) · [TXT](080/result.txt)|—|

## 软件开发

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[081 个人网站](081/README.md)|[效果图](081/3.jpg) · [PDF](081/proof.pdf) · [TXT](081/result.txt)|网页操作|
|[082 企业官网](082/README.md)|[效果图](082/3.jpg) · [PDF](082/proof.pdf) · [TXT](082/result.txt)|网页操作|
|[083 婚礼电子请柬](083/README.md)|[效果图](083/3.jpg) · [PDF](083/proof.pdf) · [TXT](083/result.txt)|网页操作|
|[084 微信小程序](084/README.md)|[效果图](084/3.jpg) · [PDF](084/proof.pdf) · [TXT](084/result.txt)|文件检查|
|[085 浏览器插件](085/README.md)|[效果图](085/3.jpg) · [PDF](085/proof.pdf) · [TXT](085/result.txt)|网页操作|
|[086 桌面小工具](086/README.md)|[效果图](086/3.jpg) · [PDF](086/proof.pdf) · [TXT](086/result.txt)|文件检查|
|[087 图片处理工具](087/README.md)|[效果图](087/3.jpg) · [PDF](087/proof.pdf) · [TXT](087/result.txt)|网页操作|
|[088 PDF 处理工具](088/README.md)|[效果图](088/3.jpg) · [PDF](088/proof.pdf) · [TXT](088/result.txt)|文件检查|
|[089 在线简历生成器](089/README.md)|[效果图](089/3.jpg) · [PDF](089/proof.pdf) · [TXT](089/result.txt)|网页操作|
|[090 付费工具网站](090/README.md)|[效果图](090/3.jpg) · [PDF](090/proof.pdf) · [TXT](090/result.txt)|网页操作|

## 自动化服务

|编号与过程|本轮输出|附件实测|
|---|---|---|
|[091 自动化 Excel 报表](091/README.md)|[效果图](091/3.jpg) · [PDF](091/proof.pdf) · [TXT](091/result.txt)|文件检查|
|[092 自动化文件整理](092/README.md)|[效果图](092/3.jpg) · [PDF](092/proof.pdf) · [TXT](092/result.txt)|文件检查|
|[093 自动化商品图片处理](093/README.md)|[效果图](093/3.jpg) · [PDF](093/proof.pdf) · [TXT](093/result.txt)|文件检查|
|[094 行业情报订阅](094/README.md)|[效果图](094/3.jpg) · [PDF](094/proof.pdf) · [TXT](094/result.txt)|网页操作|
|[095 招投标信息筛选](095/README.md)|[效果图](095/3.jpg) · [PDF](095/proof.pdf) · [TXT](095/result.txt)|网页操作|
|[096 自媒体内容生产](096/README.md)|[效果图](096/3.jpg) · [PDF](096/proof.pdf) · [TXT](096/result.txt)|网页操作|
|[097 客户咨询助手](097/README.md)|[效果图](097/3.jpg) · [PDF](097/proof.pdf) · [TXT](097/result.txt)|网页操作|
|[098 企业知识库搭建](098/README.md)|[效果图](098/3.jpg) · [PDF](098/proof.pdf) · [TXT](098/result.txt)|网页操作|
|[099 企业数字员工](099/README.md)|[效果图](099/3.jpg) · [PDF](099/proof.pdf) · [TXT](099/result.txt)|网页操作|
|[100 一人公司运营](100/README.md)|[效果图](100/3.jpg) · [PDF](100/proof.pdf) · [TXT](100/result.txt)|网页操作|
