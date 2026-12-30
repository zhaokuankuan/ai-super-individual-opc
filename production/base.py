from pathlib import Path
import json, shutil, subprocess, tempfile, html
from playwright.sync_api import sync_playwright

if not __debug__:
    raise RuntimeError("验证依赖断言，请关闭 Python 优化模式")

root=Path(__file__).resolve().parents[1]
lab=root/'lab'
out=root/'delivery'
items=[None]+json.loads((lab/'data.js').read_text(encoding='utf8').split('=',1)[1])
def folder(i):
    f=out/f'{i:03}'
    f.mkdir(exist_ok=True)
    return f

def write(i,name,s):
    (folder(i)/name).write_text(s.strip()+'\n',encoding='utf8',newline='\n')

def tile(code,extra=''):
    a=int(code[1:])-1
    return f'<div style="background:url({(lab / "art" / (code[0]+".png")).as_uri()}) {a%4*100/3}% {a//4*100/3}%/408% 408%;width:100%;aspect-ratio:1;{extra}"></div>'

def start():
    global pw,b,t
    pw=sync_playwright().start()
    b=pw.chromium.launch(channel='chrome')
    t=b.new_page()
    t.goto((lab/'index.html').as_uri())
    return t

def draw(f,w,h,body):
    t.set_viewport_size({'width':w,'height':h})
    t.set_content('<meta charset=utf-8><style>*{box-sizing:border-box}body{margin:0;overflow:hidden;color:#153c37;background:#fff9ed;font-family:Microsoft Yahei}svg{display:block}</style>'+body)
    t.evaluate("""async()=>{await document.fonts.ready;for(const d of document.querySelectorAll('div')){
    let bg=d.style.backgroundImage;if(bg.startsWith('url')){let img=new Image();img.src=bg.slice(5,-2);await img.decode()}}}""")
    t.screenshot(path=f)

def end():
    b.close()
    pw.stop()