from base import *
import sys
from PIL import Image
import imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
def run(*args,**kw):
    subprocess.run(args,check=True,**kw)
for f in sorted(out.glob('???/story.mp4')):
    i=int(f.parent.name)
    write(i,'replace.py',r'''
"""python replace.py 图片目录 新文件.mp4。按每段字幕提供 01.jpg、02.jpg 等，保留配音。"""
import sys, subprocess, tempfile, re
from pathlib import Path
import imageio_ffmpeg
base=Path(__file__).resolve().parent
ff=imageio_ffmpeg.get_ffmpeg_exe()
target=Path(sys.argv[2]).resolve()
if target.exists():raise SystemExit('请使用新文件名')
def secs(s):
    h,m,s=map(int,s.split(':'))
    return 3600*h+60*m+s
ranges=re.findall(r'(\d\d:\d\d:\d\d),000 --> (\d\d:\d\d:\d\d),000',(base/'captions.srt').read_text(encoding='utf8'))
paths=[Path(sys.argv[1])/f'{j:02}.jpg' for j in range(1,len(ranges)+1)]
for p in paths:
    if not p.is_file():raise SystemExit(f'缺少图片 {p}')
with tempfile.TemporaryDirectory() as temp:
    files=[]
    for j,(p,(a,b)) in enumerate(zip(paths,ranges)):
        (Path(temp)/f'{j}.jpg').write_bytes(p.read_bytes())
        files.extend([f'file {j}.jpg',f'duration {secs(b)-secs(a)}'])
    listing=Path(temp)/'list.txt'
    listing.write_text('\n'.join(files+[files[-2]]))
    scale='scale=SIZE:force_original_aspect_ratio=decrease,pad=SIZE:(ow-iw)/2:(oh-ih)/2,fps=12,format=yuv420p'
    subprocess.run([ff,'-loglevel','error','-n','-f','concat','-i',str(listing),'-i',str(base/'story.mp4'),'-map','0:v','-map','1:a','-vf',scale,'-c:v','libx264','-c:a','copy','-t',str(secs(ranges[-1][1])),str(target)],check=True)
'''.replace('SIZE','720:1280' if i in [21,29,33,36] else '1280:720'))
    write(i,'换图说明.txt','安装 Python 3，执行 python -m pip install imageio-ffmpeg。按 captions.srt 每段各放一张 01.jpg、02.jpg 等到素材目录。运行 python replace.py 素材目录 新片.mp4。输出保留合成语音，字幕为独立 SRT，可在播放器载入。')
write(34,'render.py',r'''
"""先按原片修改下方三段秒数。python -m pip install imageio-ffmpeg；python render.py 原片.mp4 新片.mp4"""
import subprocess,sys,imageio_ffmpeg
segments=[(8,16),(50,72),(150,160)]
filters=[]
inputs=''
for j,(start,end) in enumerate(segments):
    filters.append(f'[0:v]trim={start}:{end},setpts=PTS-STARTPTS[v{j}]')
    filters.append(f'[0:a]atrim={start}:{end},asetpts=PTS-STARTPTS[a{j}]')
    inputs+=f'[v{j}][a{j}]'
filters.append(inputs+f'concat=n={len(segments)}:v=1:a=1[v][a]')
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-n','-i',sys.argv[1],'-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-c:a','aac',sys.argv[2]],check=True)
''')
write(18,'layout.html',"""<!doctype html><meta charset=utf-8><title>手工皂分件排版</title><style>body{margin:5%;background:#eeeade;color:#173c37;font:18px Microsoft YaHei}canvas{width:260px;display:block}section{display:inline-block;margin:20px}button{padding:10px}</style><h1>手工皂 · 分件排版</h1>请分别选用已去底的透明 PNG，按原比例居中并导出。<main></main><script>
for(let n of ['S01','S02','S03']){
let s=document.createElement('section');s.innerHTML='<h2>'+n+'</h2><input type=file accept="image/png"><canvas width=1200 height=1200></canvas><button disabled>下载 PNG</button>'
document.querySelector('main').append(s)
let c=s.querySelector('canvas'),ctx=c.getContext('2d'),b=s.querySelector('button')
s.querySelector('input').onchange=async e=>{b.disabled=true;let im=await createImageBitmap(e.target.files[0]);ctx.fillStyle='#fff9ed';ctx.fillRect(0,0,1200,1200);let r=940/Math.max(im.width,im.height);ctx.save();ctx.shadowColor='#50361436';ctx.shadowBlur=35;ctx.shadowOffsetY=20;ctx.drawImage(im,(1200-im.width*r)/2,(1200-im.height*r)/2,im.width*r,im.height*r);ctx.restore();im.close();b.disabled=false}
b.onclick=()=>{let a=document.createElement('a');a.href=c.toDataURL();a.download=n+'.png';a.click()}
}</script>""")
with tempfile.TemporaryDirectory() as temp:
    d=Path(temp)
    for j in range(1,4):
        shutil.copy(root/'runs/087/out0.jpg',d/f'{j:02}.jpg')
    run(sys.executable,folder(26)/'replace.py',d,d/'out.mp4')
    run(ff,'-loglevel','error','-f','lavfi','-i','color=c=blue:s=320x180:r=10:d=180','-f','lavfi','-i','anullsrc=channel_layout=mono:sample_rate=16000','-shortest','-c:v','libx264','-c:a','aac',str(d/'test.mp4'))
    run(sys.executable,folder(34)/'render.py',d/'test.mp4',d/'cut.mp4')
    for name,length in [('out',6),('cut',40)]:
        data=subprocess.check_output([ff,'-loglevel','error','-i',str(d/f'{name}.mp4'),'-map','0:a','-ar','8000','-ac','1','-f','s16le','-'])
        assert abs(len(data)/16000-length)<.2
    import pymupdf,runpy
    from unittest.mock import patch
    run(sys.executable,folder(88)/'088.py',folder(59)/'059.pdf','2,1',d/'swap.pdf')
    with pymupdf.open(d/'swap.pdf') as doc:
        assert len(doc)==2
    (d/'note').write_text('demo')
    run(sys.executable,folder(92)/'092.py',d,stdout=subprocess.DEVNULL)
    assert not (d/'output').exists()
    run(sys.executable,folder(92)/'092.py',d,'--copy',stdout=subprocess.DEVNULL)
    assert (d/'output/待确认/note').read_text()=='demo'
    with patch('tkinter.Tk'),patch('tkinter.filedialog.askdirectory',return_value=temp),patch('tkinter.messagebox.askyesno',return_value=True),patch('tkinter.messagebox.showinfo'):
        runpy.run_path(str(folder(86)/'086.py'))['run']()
    assert (d/'photo-output/photo-001.jpg').read_bytes()==(d/'01.jpg').read_bytes()
    for n in ['01','02']:
        for side in ['front','back']:shutil.copy(d/'01.jpg',d/f'SKU{n}-{side}.jpg')
    run(sys.executable,folder(93)/'093.py',d)
    assert len(list((d/'processed').glob('*.jpg')))==4
    page=start()
    page.goto((folder(18)/'layout.html').as_uri())
    page.locator('input').first.set_input_files(folder(24)/'chest.png')
    with page.expect_download() as dl:page.locator('button').first.click()
    assert Image.open(dl.value.path()).size==(1200,1200)
    page.goto((folder(8)/'album.html').as_uri())
    for x in page.locator('input').all():x.set_input_files(folder(4)/'bear.png')
    page.pdf(path=d/'album.pdf',prefer_css_page_size=True)
    assert len(pymupdf.open(d/'album.pdf'))==1
    end()
print('media replacement, cutting, 086/088/092/093, 008/018 OK')