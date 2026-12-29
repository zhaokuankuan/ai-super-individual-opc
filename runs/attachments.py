"""在临时目录验证文件类附件，只有示例输出写进编号目录。"""
import csv
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile
import pymupdf as pdf
from PIL import Image

out = Path(__file__).resolve().parent
files = out.parent/'lab/files'
examples = out.parent/'examples'


def save(n, s):
    (out/n/'checks.txt').write_text(s+'\n', encoding='utf8', newline='\n')
    print(n, 'OK', flush=True)


def execute(n, *args, error=None):
    result = subprocess.run([sys.executable, '-X', 'utf8', str(files/f'{n}.py'), *args],
                            capture_output=True, encoding='utf8')
    if error:
        assert result.returncode and error in result.stderr, result.stderr
    else:
        assert result.returncode==0, result.stderr


for n in ['043','074']:
    with pdf.open(files/f'{n}.pdf') as doc:
        assert len(doc)==(7 if n=='043' else 2)
        for i,page in enumerate(doc):
            img=page.get_pixmap()
            if n=='074':
                with pdf.open(examples/('059.pdf','072.pdf')[i]) as src:
                    assert src[1].get_pixmap().samples==img.samples
        save(n,f'原附件 PDF 共 {len(doc)} 页，逐页渲染成功。'+('两页像素分别与 059、072 的第 2 页一致。' if n=='074' else ''))

for p in sorted(files.glob('*.pptx')):
    with ZipFile(p) as z:
        assert z.testzip() is None
        slides=[s for s in z.namelist() if s.startswith('ppt/slides/slide') and s.endswith('.xml')]
        assert len(slides)==5
        save(p.stem,'原附件 PPTX 压缩包完整，包含 5 张幻灯片。未启动 PowerPoint。')

for p in sorted(files.glob('*.xlsx')):
    with ZipFile(p) as z:
        assert z.testzip() is None
        sheets=[s for s in z.namelist() if s.startswith('xl/worksheets/sheet') and s.endswith('.xml')]
        assert sheets
        desc=f'原附件 XLSX 压缩包完整，工作表数量 {len(sheets)}。未调用 Excel 重算。'
        if p.stem in ['073','091']:
            rows=list(csv.reader((examples/(p.stem+'.csv')).read_text(encoding='utf-8-sig').splitlines()))[1:]
            if p.stem=='073':
                total=sum(int(q)*int(v) for k,q,v in set(map(tuple,rows)))
                assert total==50
                desc+='\n另读 073.csv，按整行去重后合计 50 元。'
            else:
                assert sum(int(v) for k,v in rows if v)==90 and sum(not v for k,v in rows)==1
                desc+='\n另读 091.csv，有效金额合计 90 元，1 行空值。'
        save(p.stem,desc)

with ZipFile(files/'066.zip') as z:
    rows=list(csv.reader(z.read('receipt-days/sample.csv').decode().splitlines()))[1:]
    groups={}
    for name,day in rows:
        groups.setdefault(day or '异常',[]).append(name)
    assert groups=={'2026-06-01':['A','B'],'异常':['C']}
    save('066','按附件 CSV 分组\n'+json.dumps(groups,ensure_ascii=False,indent=2))

with ZipFile(files/'084.zip') as z:
    code=z.read('pages/index.js').decode()
    subprocess.run(['node','-e',"""
    const assert=require('node:assert/strict'), store=new Map()
    let app
    const Page=p=>app={...p,setData(v){Object.assign(this.data,v)}}
    const wx={getStorageSync:k=>store.get(k),setStorageSync:(k,v)=>store.set(k,v)}
    """+code+"""
    app.onShow()
    for(const value of [10,15,-1]){app.typing({detail:{value}});app.add()}
    app.data.total=0
    app.onShow()
    assert.equal(app.data.total,25)
    assert.equal(app.data.rows.length,2)
    """],check=True)
    save('084','Node 模拟微信存储，录入 10、15、-1，重载后两条有效记录共 25 分钟。未上真机。')

with TemporaryDirectory() as root:
    tmp=Path(root)
    image=out/'087/out0.jpg'
    (tmp/'a.jpg').write_bytes(image.read_bytes())
    Image.new('RGB',(25,40),'teal').save(tmp/'b.png')
    funcs=runpy.run_path(str(files/'086.py'))
    with patch('tkinter.Tk'), patch('tkinter.filedialog.askdirectory',return_value=root), \
         patch('tkinter.messagebox.askyesno',side_effect=[False,True,True]), \
         patch('tkinter.messagebox.showinfo'), patch('tkinter.messagebox.showwarning') as warn:
        funcs['run']()
        assert not (tmp/'photo-output').exists()
        funcs['run']()
        funcs['run']()
        warn.assert_called_once()
    pairs=funcs['copy_to_new'](tmp)
    assert len(pairs)==2 and all(a.read_bytes()==b.read_bytes() for a,b in pairs)
    save('086','模拟对话框，实际运行复制。取消未建目录，确认后两份副本与原件一致，再次执行提示已存在。')

    source=examples/'059.pdf'
    execute('088',source,'0',tmp/'invalid.pdf',error='页码超出范围')
    execute('088',source,'2,1',tmp/'swap.pdf')
    with pdf.open(source) as src,pdf.open(tmp/'swap.pdf') as dst:
        assert len(dst)==2 and all(dst[i].get_pixmap().samples==src[1-i].get_pixmap().samples for i in range(2))
    (out/'088/swapped.pdf').write_bytes((tmp/'swap.pdf').read_bytes())
    save('088','页码 0 被拒绝。按 2,1 重排 059.pdf 后两页渲染与原件对应页一致。')

    folder=tmp/'sort'
    folder.mkdir()
    for name,data in [('橘猫.jpg',image.read_bytes()),('手册.pdf',source.read_bytes()),('note',b'demo')]:
        (folder/name).write_bytes(data)
    execute('092',folder)
    for name,kind in [('橘猫.jpg','图片'),('手册.pdf','文档'),('note','待确认')]:
        assert (folder/'output'/kind/name).read_bytes()==(folder/name).read_bytes()
    save('092','使用测试文件，三份副本与原件一致。\n'+(folder/'output/清单.txt').read_text(encoding='utf8'))

    folder=tmp/'sku'
    folder.mkdir()
    names=[f'SKU0{i}-{side}.jpg' for i in (1,2) for side in ('front','back')]
    for name in names[:-1]:
        (folder/name).write_bytes(image.read_bytes())
    execute('093',folder,error='SKU02-back.jpg')
    assert not (folder/'processed').exists()
    (folder/names[-1]).write_bytes(image.read_bytes())
    execute('093',folder)
    for name in names:
        with Image.open(folder/'processed'/name) as img:
            assert img.size==(1200,1200)
    save('093','使用纯色测试图。缺 SKU02-back.jpg 时中止，补齐后四张均为 1200 × 1200。\n'+'\n'.join(names))
