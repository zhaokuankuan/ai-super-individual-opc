from base import *
from catalog import projects,files_for,prompt
import zipfile,hashlib,re,argparse
parser=argparse.ArgumentParser()
parser.add_argument('--id',type=int,choices=range(1,len(projects)+1))
args=parser.parse_args()
checks=json.loads((root/'production/checks.json').read_text(encoding='utf8'))
packs=out/'packages'
packs.mkdir(exist_ok=True)
limits={
1:'合成人像按 295 × 413 输出，未经接收方证照审核。',2:'基于仓库修复图。胸花和发丝仍需与真实原件核对。',3:'使用仓库合成人像。',4:'联图拆分，信封靠近接缝。',5:'使用仓库猫咪插画，耳斑与实宠须核对。',6:'保留无题字版本。',7:'合成人物示例。',8:'待补三张按月份排序的照片。用 album.html 选择文件，点击文字改月份，打印。',10:'四枚静态图标，表情与符号有变化，未制作动态贴纸。',12:'正侧背为矢量简图，侧向以眼睛位置示意。',13:'活动时间与地点为模拟信息。',14:'字标间距 24 SVG 单位。未做商标检索。',15:'冷灰版是全图调色参考，需客厅原片才能局部改软装。',16:'合成样品，真实 SKU 需原图与釉色确认。',17:'四屏采用同一袋身图，需补袋口及使用场景照片。',18:'合照与三张色卡，待补三份透明底原图。用 layout.html 排版下载。',19:'模拟正面展示，需模特和服装原件核对。',20:'仅用于氛围展示，未核实实物比例。',24:'无刀模，需印厂套版核准孔位与出血。',25:'SVG 的 date 文本节点留空，按实测印刷区缩放。',26:'合影静帧，未做镜头推进。',27:'三张旅行照待换。',28:'模拟图人物不连续，需三张授权原照与日期。',29:'没有橘猫实拍动作。',30:'无数字人驱动和口型。',31:'未实拍安装过程。',32:'无现场采访。',33:'地址与营业时间待店主确认。',34:'缺原口播。EDL 使用模拟时间码。render.py 需含音轨的原片，先改 segments。',35:'依据仓库两句英文样段，未收到完整教程。',36:'图文对白版本，未做人物动画。',37:'六段旁白使用同一人物插图。',38:'三幕为有声图文。',40:'缺两份可引用史料，目前为分镜和取材表。',43:'043.pdf 为原七页绘本，print.pdf 为配套画面说明。',44:'四格采用同一原画的不同构图。',45:'reading.mp3 为一款合成语音分语速试读，未加入音效。',47:'预算为模拟价格，缺真实前后照片与收据。',48:'录屏脚本，未含实际录屏。',49:'教学脚本，未含实际录屏。',50:'拍摄脚本，未含实际拍摄。',51:'内部练习，缺公告日期和来源，暂不可发。',52:'模拟对照，缺真实工具测量数据。',57:'原 Excel 用于流水核算。按月汇总使用 index.html，导入无表头日期、类别、收入、支出四列。',58:'姓名和经历为虚构，替换空格，选中不用的段落删除。',63:'虚构街区，未核实站点、开放时段与交通。',67:'限简单无表头 CSV，不处理引号内逗号。',71:'个人经历需本人复核。',73:'网页导入无表头三列，先去掉示例 CSV 的表头。',75:'未提供自然周日期。',77:'证据与时限缺失，不可作为已盖章响应文件。',79:'仅有文字记录，没有录音可校对。',81:'未配置联系邮箱。',82:'未接预约后台。',83:'待定日期与地点未显示。',84:'未做微信真机测试。',85:'仅弹窗测试，未安装扩展。',86:'模拟目录选择与确认框，实测文件复制。',87:'仅支持 JPEG。',88:'命令行操作，需 PyMuPDF。',90:'仅本地额度演示，无付款功能。',91:'运行 python daily.py 091.csv 新日报.csv，使用带表头的 UTF-8 CSV。',93:'固定 SKU01、SKU02 的 front 与 back 四图。',94:'输入为手填模拟公告，不抓取、不发送。',95:'筛选固定杭州、弱电与 2026-06-10，缺原链待核。',96:'不自动发布。',97:'仅规则匹配，无客服系统接入。',98:'仅演示手册版本，日期待补。',99:'只建议分流，不自动派单。',100:'本地状态映射，不写入业务系统。'}
extra={8:'三图替换后单页打印',18:'下载透明图排版并核对尺寸',26:'换图脚本用测试图输出 6 秒',34:'合成测试片剪出 40 秒',86:'模拟对话框后复制内容一致',88:'提取 2,1 后复核页数',91:'示例输出合计 90 元',92:'预览不建目录，复制后检查待确认文件',93:'测试目录输出四张图'}
source=Path(__file__).parent
template=(source/'client.html').read_text(encoding='utf8')
rules={}
approved={}
for x in projects:
    n=x['n']
    rules[n]=dict(need=x['need'],scope=x['output'],qa=x['qa'])
    approved[n]=files_for(out/n,x)
    if checks[str(int(n))][0]!=x['primary']:
        raise ValueError('主文件与验证记录不符 '+n)
def add(z,name,data):
    info=zipfile.ZipInfo(name)
    z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=5)
def desk(config):
    return template.replace('__SPECS__',json.dumps(config,ensure_ascii=False).replace('</','<\\/'))
limits.update({57:'原流水表另附，月汇总工具按分计算，负数请按收支方向分列。',67:'按周一归组，退单可负数，异常不参与汇总。',73:'可直接载入带表头的 UTF-8 CSV，同编号冲突整组待核。',93:'商品编号可变，每个编号须有 front、back 两个视角。',95:'请先设定地区、关键词和基准日期，并人工核验原链。'})
rows=[]; hashes=[]; cards=[]
for i,project in enumerate(projects,1):
    f=folder(i)
    n=f.name
    x=items[i]
    name=x['name']
    primary,tests=checks[str(i)]
    if i in extra:tests.append(extra[i])
    typ='有声图文' if (f/'story.mp4').exists() else '模板或方案' if i in [8,15,18,34,40,48,49,50,51,52,63,77] else '本地工具' if i>=81 or i in [57,67,73] else '图像' if i<=20 or i in [24,25,44,47] else '资料'
    note=limits.get(i,'按模拟单制作，使用前核对实际参数。')
    if typ=='有声图文':note='插图或示意图配 Windows 合成语音，非实拍。'+note
    if i in [43,56,57,59,66,71,72,73,74,76,77,81,82,83,84,85,86,87,88,89,90,91,92,93]:
        note+=' 包内包含仓库原附件或其改版。'
    if (f/'edit.html').exists():note+=' 在 edit.html 编辑后导出客户阅读版或打印。'
    paths=approved[n]
    listing=' · '.join(f'[{p.name}]({p.relative_to(f).as_posix()})' for p in paths)
    rule=rules[n]
    demo=[p for p in paths if p.suffix.lower() in ('.mp4','.mp3','.wav','.srt','.csv','.pptx','.xlsx') or p.name in ('print.pdf','copy.txt','output.txt','edit.html','cut.edl') or (i in (1,2,3,5,6,7,8,15,16,17,18,19,20,44,47,71,72,74,81,82,83) and p.suffix in ('.png','.pdf','.html'))]
    signatures=set()
    for p in demo:
        data=p.read_bytes()
        signatures.add(hashlib.sha256(data).hexdigest())
        if p.suffix in ('.txt','.html','.csv','.srt','.edl'):
            signatures.add(hashlib.sha256(data.replace(b'\r\n',b'\n')).hexdigest())
    rule.update(name=name,limit=note,samples=sorted(signatures))
    record=f'''{n} {name} · 内部制作资料，勿整包转发

先试用 files/{primary}。打开 client.html，确认需求后单独选择最终文件打包。
{note}

收件　{rule["need"]}
约定输出　{rule["scope"]}
复核　{rule["qa"]}

样稿验证记录
'''+'\n'.join(tests)
    zipname=packs/(n+'.zip')
    if not args.id or args.id==i:
        with zipfile.ZipFile(zipname,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
            z.comment=b'OPC-INTERNAL-V1'
            for p in paths:add(z,'files/'+p.relative_to(f).as_posix(),p.read_bytes())
            add(z,'README.txt',record)
            add(z,'client.html',desk({n:rule}))
            add(z,'reference/prompt.txt',prompt(project))
            add(z,f'reference/opc-{n}.zip',(root/f'skills/opc-{n}.zip').read_bytes())
            add(z,'reference/preview.jpg',(out/f'previews/{n}.jpg').read_bytes())
        with zipfile.ZipFile(zipname) as z:
            if z.testzip() or 'files/'+primary not in z.namelist():raise ValueError(zipname)
    hashes.append(hashlib.sha256(zipname.read_bytes()).hexdigest()+'  packages/'+zipname.name)
    write(i,'README.md',f'''# {n}　{name}

[全部项目](../README.md) · [单项 ZIP](../packages/{n}.zip) · [打开主文件]({primary}) · [操作步骤与提示词](../../runs/{n}/README.md)

{note}

## 客户交付

[离线工作台](../client.html#{n}) · [使用说明](../handoff.md)

- 收件　{rule["need"]}
- 建议约定　{rule["scope"]}
- 验收　{rule["qa"]}

![预览](../previews/{n}.jpg)

## 文件

{listing}

## 验证范围

'''+'\n'.join('- '+s for s in tests))
    rows.append(f'|[{n} {name}]({n}/README.md)|{typ}|[下载](packages/{n}.zip) · [预览](previews/{n}.jpg)|{note}|')
    cards.append(f'<article data-group="{typ}"><a href="{n}/{primary}"><img loading="lazy" src="previews/{n}.jpg" alt="{name}"></a><section><small>{n}　/　{typ}</small><h2>{name}</h2><p>{note}</p><footer><a href="{n}/{primary}">打开文件</a> · <a href="packages/{n}.zip" download>制作包</a> · <a href="client.html#{n}">客户交付</a> · <a href="../runs/index.html#{n}">看步骤</a></footer></section></article>')
(out/'client.html').write_text(desk(rules),encoding='utf8',newline='\n')
(out/'SHA256SUMS').write_text('\n'.join(hashes)+'\n',encoding='utf8',newline='\n')
(out/'README.md').write_text('''# 100 项模拟单交付目录

**单项 ZIP 为内部制作包，请勿原样转交。** 解压后打开 client.html，根据需求确认单制作定稿，再按清单选择文件导出独立客户包。[交接操作与限制](handoff.md) · [校验值](SHA256SUMS)

files 目录放工具与样稿，reference 目录放预览、提示词和 Skill，README.txt 写明验证范围。解压整个仓库可打开 delivery/index.html 按类型筛选。

图像以仓库合成素材或原创矢量图制作。视频是有声图文片。无原件的任务标明待补部分。未验证商业授权、外部账号、真实设备和正式上线效果。工作表和幻灯片预览可能为内容提取，非 Office 界面。

|项目|类型|文件|使用范围|
|---|---|---|---|
'''+'\n'.join(rows)+'\n',encoding='utf8',newline='\n')
(out/'index.html').write_text('''<!doctype html><html lang="zh"><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>交付文件 · 100 项</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f2f3ec;color:#173f37;font:16px/1.6 Microsoft YaHei,sans-serif}header{background:#163e39;color:white;padding:20px 5%}h1,h2{margin:6px 0}small{color:#965121}input,select{border:0;border-radius:6px;padding:10px;font:inherit;margin:4px;max-width:90%}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(320px,100%),1fr));gap:22px;padding:26px 5%}article{background:white;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}article[hidden]{display:none}img{width:100%;height:240px;object-fit:contain;background:#e6e8e1}section{display:flex;flex-direction:column;flex:1;padding:16px 22px}footer{margin-top:auto}p{margin:6px 0 18px}a{color:#175b46}</style>
<header><h1>交付文件 · 100 项</h1><p>制作包含模拟素材和内部资料。请点「客户交付」确认规格，选择定稿后另行打包。</p><input type=search placeholder="编号、名称或关键词" aria-label="搜索"><select aria-label="类型"><option value="">全部类型</option><option>图像</option><option>有声图文</option><option>资料</option><option>模板或方案</option><option>本地工具</option></select> <output>100 项</output></header><main>'''+''.join(cards)+'''</main><script>
function filter(){let count=0,q=document.querySelector("input").value.trim().toLowerCase(),g=document.querySelector("select").value;for(const a of document.querySelectorAll("article")){a.hidden=!!(g&&a.dataset.group!==g)||!a.textContent.toLowerCase().includes(q);if(!a.hidden)count++}document.querySelector("output").textContent=count+" 项"}
document.oninput=filter;document.onchange=filter</script></html>''',encoding='utf8',newline='\n')
print(len(rows),'packages')
