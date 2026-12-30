from base import *
import sys, csv, zipfile, io
from PIL import Image
import pymupdf as pdf
import imageio_ffmpeg
from pptx import Presentation
import openpyxl
ff=imageio_ffmpeg.get_ffmpeg_exe()
screens=out/'previews'
screens.mkdir(exist_ok=True)
checks={57:'45.00',67:'2026-06-08',73:'合计 50',94:'补充二',95:'日期待查',96:'待审',97:'人工处理',98:'未提供依据',99:'待补编号',100:'创建制作待办'}
def test(i):
    f=folder(i)
    n=f.name
    x=items[i]
    shot=screens/(n+'.jpg')
    tests=[]
    files=[p for p in f.iterdir() if p.is_file()]
    for p in files:
        assert p.stat().st_size
        if p.suffix in ['.xlsx','.pptx','.zip']:
            with zipfile.ZipFile(p) as z:assert z.testzip() is None
            tests.append(p.name+' 压缩结构完整')
        if p.suffix=='.png':
            with Image.open(p) as image:
                image.load()
                tests.append(f'{p.name} {image.width} × {image.height}')
                if i==1:assert image.size==(295,413)
                if i==9:assert image.size==(1080,2400)
        if p.suffix=='.pdf':
            with pdf.open(p) as doc:
                for page in doc:
                    pix=page.get_pixmap(matrix=pdf.Matrix(.7,.7))
                    assert pix.color_count()>1
                tests.append(f'{p.name} 共 {len(doc)} 页，逐页渲染')
        if p.suffix in ['.mp4','.mp3','.wav']:
            subprocess.run([ff,'-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
            tests.append(p.name+' 全长解码')
    t.set_viewport_size({'width':1100,'height':750})
    src=None
    body=''
    if (f/'story.mp4').exists():
        src=f/'story.mp4'
        t.goto(src.as_uri())
        seconds=t.evaluate("""async()=>{let v=document.querySelector('video');v.pause();v.controls=false;
        await new Promise(r=>{v.onseeked=r;v.currentTime=.3});return v.duration}""")
        lines=(f/'captions.srt').read_text(encoding='utf8').strip().split('\n')
        a,b,c=map(int,lines[-2].split(' --> ')[1].split(',')[0].split(':'))
        assert abs(seconds-(a*3600+b*60+c))<.15
        tests.append(f'浏览器播放时长 {seconds:.1f} 秒与末条字幕一致')
    elif (f/'index.html').exists() or i==85:
        src=f/('popup.html' if i==85 else 'index.html')
        t.goto(src.as_uri())
        if i in checks:
            t.locator('button').first.click()
            value=t.text_content('pre')
            assert checks[i] in value,value
            with t.expect_download() as e:t.click('#save')
            assert e.value.path().read_text(encoding='utf8')==value
            if '--write' in sys.argv:
                write(i,'output.txt',value)
            else:
                assert (f/'output.txt').read_text(encoding='utf8').strip()==value.strip(), n
            tests.append('默认输入运行，核对输出关键词与下载结果')
        if i==81:
            for btn in t.locator('section button').all():
                btn.click()
                assert t.is_visible('dialog')
                t.keyboard.press('Escape')
            tests.append('三幅作品弹窗及返回')
        if i in (82,83):
            t.click('button')
            assert t.eval_on_selector('textarea','a=>a.selectionEnd===a.value.length')
            tests.append('选中留言')
        if i==85:
            t.fill('textarea','A B')
            assert '去空白 2' in t.text_content('p')
            tests.append('独立弹窗计数')
        if i==87:
            t.set_input_files('input',str(root/'runs/087/out0.jpg'))
            with t.expect_download() as e:t.click('a')
            assert Image.open(e.value.path()).size==(1200,800)
            tests.append('下载并核对 JPEG 尺寸')
        if i==89:
            t.fill('input','小林')
            assert t.text_content('h2')=='小林'
            tests.append('实时预览姓名')
        if i==90:
            for _ in range(4):t.locator('button').first.click()
            assert '额度已用完' in t.text_content('pre')
            tests.append('第四次额度拦截')
    elif i in (56,72):
        src=f/(n+'.pptx')
        slides=Presentation(src).slides
        assert len(slides)==5
        body='<small>PPTX　/　逐页文字提取</small>'+''.join('<p>'+html.escape(' · '.join(s.text for s in slide.shapes if s.has_text_frame))+'</p>' for slide in slides)
        tests.append('打开并提取五张幻灯片文字')
    elif i in (76,77):
        src=f/(n+'.xlsx')
        book=openpyxl.load_workbook(src)
        body='<small>XLSX　/　单元格与公式</small>'+''.join('<p>'+html.escape('　'.join(str(v or '') for v in line))+'</p>' for line in list(book.active.values)[:10])
        tests.append('读取工作表单元格，未用 Excel 重算')
    elif list(f.glob('*.png')):
        choices={13:'poster.png',14:'brand.png',15:'wood.png',18:'collection.png',24:'case.png'}
        src=f/choices[i] if i in choices else sorted(f.glob('*.png'))[0]
        t.goto(src.as_uri())
        t.evaluate("""async()=>{let a=document.querySelector('img');await a.decode();a.style='margin:auto;max-height:94vh;max-width:95vw;object-fit:contain';document.body.style='margin:0;display:grid;place-items:center;height:100vh;background:#eeeae0'}""")
    elif list(f.glob('*.pdf')):
        src=f/'043.pdf' if i==43 else f/'print.pdf' if (f/'print.pdf').exists() else sorted(f.glob('*.pdf'))[0]
        with pdf.open(src) as doc:
            doc[1 if i==43 else 0].get_pixmap(matrix=pdf.Matrix(1.3,1.3)).save(str(shot),jpg_quality=84)
    else:
        src={66:'expected.txt',84:'pages/index.js',86:'086.py',88:'088.py',91:'summary.csv',92:'092.py',93:'093.py'}[i]
        src=f/src
        body='<small>'+src.name+'　/　文件内容</small><pre style="white-space:pre-wrap;font-size:17px">'+html.escape(src.read_text(encoding='utf-8-sig'))+'</pre>'
        tests.append('内容预览，运行范围参见对应实操记录')
    if body:
        t.goto('about:blank')
        t.set_content('<style>body{font:21px/1.7 Microsoft Yahei;padding:36px;background:#f7f5ee;color:#193d36}p{border-top:1px solid #abbbaa;padding:12px}</style><h2>'+x['name']+'</h2>'+body)
    if src.suffix!='.pdf':
        t.screenshot(path=shot,quality=83,full_page=True)
    assert shot.stat().st_size>2000
    print(n,src.name,flush=True)
    return [src.relative_to(f).as_posix(),tests]
if __name__=='__main__':
    import argparse
    from catalog import projects
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--id',type=int,choices=range(1,len(projects)+1))
    args=parser.parse_args()
    path=root/'production/checks.json'
    result=json.loads(path.read_text(encoding='utf8')) if args.id else {}
    with tempfile.TemporaryDirectory() as temp:
        if not args.write:
            screens=Path(temp)
        t=start()
        try:
            t.set_default_timeout(10000)
            for i in ([args.id] if args.id else range(1,len(projects)+1)):
                result[str(i)]=test(i)
                if result[str(i)][0]!=projects[i-1]['primary']:
                    raise ValueError(f'{i} 主文件不符')
        finally:
            end()
    if args.write:
        path.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8',newline='\n')
    else:
        saved=json.loads(path.read_text(encoding='utf8'))
        for k,v in result.items():
            if sorted(saved[k][1])!=sorted(v[1]) or saved[k][0]!=v[0]:
                raise ValueError(f'{k} 验证结果变化 {v}')
