"""验证工作台文件，生成 GitHub 索引。"""
from pathlib import Path
from zipfile import ZipFile
import json
from PIL import Image
import pymupdf as pdf

out = Path(__file__).resolve().parent
root = out.parent
items = json.loads((root/'lab/data.js').read_text(encoding='utf8').split('=',1)[1])
assert len(items)==100
index = ['''# 100 项离线实操记录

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
''']
steps = {
    '043':'打开绘本 HTML，依次滚动到六段图文并检查文字非空。',
    '081':'逐个打开三张大图，用 Esc 返回，重新打开第一张。',
    '082':'填入四人烘焙课询价，点击选中并验证选择范围。',
    '083':'写入祝福并验证全文选中。',
    '085':'解压弹窗，测试空格、换行和清空。未在扩展管理器安装。',
    '087':'输入三种尺寸的纯色 JPEG，下载后重开，尺寸依次为 1200 × 800、600 × 400、600 × 1200。',
    '089':'输入两段项目经历，检查预览文字，打印简历。',
    '090':'连续统计三次，刷新再试，检查额度已用完提示。'
}


def write(path, text):
    path.write_text(text.strip()+'\n',encoding='utf8',newline='\n')


group = ''
for i, x in enumerate(items,1):
    n = x['n']
    assert n == f'{i:03}'
    folder = out/n
    assert (folder/'result.txt').read_bytes()=='\n'.join(x['parts']).encode()
    with pdf.open(folder/'proof.pdf') as doc:
        assert len(doc)==1 and doc[0].get_text().strip()
    for shot in range(1,5):
        with Image.open(folder/f'{shot}.jpg') as img:
            assert img.width==1320
            img.verify()
    project = (root/f'projects/{n}.md').read_text(encoding='utf8')
    prompt = project.split(chr(96)*3+'text\n',1)[1].split(chr(96)*3)[0].strip()
    assert (root/f'skills/opc-{n}/SKILL.md').exists()
    with ZipFile(root/f'skills/opc-{n}.zip') as z:
        assert z.testzip() is None
    extra = []
    tests = '—'
    if (folder/'app.jpg').exists():
        tests = '网页操作'
        extra.append(steps.get(n,'用附件内置数据运行，检查关键结果，下载并逐字对照输出。'))
        extra.append('![附件操作结果](app.jpg)')
    if (folder/'checks.txt').exists():
        tests = '文件检查' if tests=='—' else '网页操作与文件检查'
        extra.append((folder/'checks.txt').read_text(encoding='utf8').strip())
    links = [f'[{p.name}]({p.name})' for p in sorted(folder.iterdir())
             if p.name not in {'README.md','result.txt','proof.pdf','1.jpg','2.jpg','3.jpg','4.jpg','app.jpg'}]
    if links:
        extra.append('本轮附加文件　'+' · '.join(links))
    refs = [p for p in sorted((root/'lab/files').glob(n+'.*')) if p.suffix!='.txt']
    refs += sorted((root/'examples').glob(n+'.*'))
    if refs:
        extra.append('仓库原附件　'+' · '.join(f'[{p.parent.name}/{p.name}](../../{p.relative_to(root).as_posix()})' for p in refs))
    if group!=x['group']:
        group=x['group']
        index.append(f'\n## {group}\n\n|编号与过程|本轮输出|附件实测|\n|---|---|---|')
    index.append(f"|[{n} {x['name']}]({n}/README.md)|[效果图]({n}/3.jpg) · [PDF]({n}/proof.pdf) · [TXT]({n}/result.txt)|{tests}|")
    nav = ['[全部项目](../README.md)']
    for j,label in [(i-1,'上一项'),(i+1,'下一项')]:
        if 1<=j<=100:
            nav.append(f'[{label}](../{j:03}/README.md)')
    details = '\n\n'.join(extra)
    write(folder/'README.md', f"""# {n}　{x['name']}

{' · '.join(nav)} · [原教程](../../projects/{n}.md) · [工作台](../../lab/index.html#{n})

**本轮完善**　{x['parts'][-1]}

[排版 PDF](proof.pdf) · [下载文字稿](result.txt) · [Skill 原文](../../skills/opc-{n}/SKILL.md) · [Skill 压缩包](../../skills/opc-{n}.zip)

![工作台效果](3.jpg)

## 操作记录

1. [查看模拟单](1.jpg)　{x['brief']}。
2. [载入并填写修订稿](2.jpg)　{x['task']}。
3. [预览并打印](3.jpg)　标题和各段与稿件一致。PDF 重开为一页，包含文字。
4. [点击下载](4.jpg)　保存浏览器下载内容为 result.txt，与修订稿按 UTF-8 字节比对一致。

**验收提示**　{x['check']}。

{x['scope']}

{details}

## 可复用提示词

以下为原教程试单提示词。本次在本地工作台操作，未向外部模型发送。

~~~text
{prompt}
~~~
""")

write(out/'README.md','\n'.join(index))
print('100 entries verified')
