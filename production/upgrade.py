"""基础文件生成后执行，覆盖商业使用版功能并保留原模拟数据。"""
from base import *
import re
here=Path(__file__).resolve().parent
for sub in out.glob('???/story.mp4'):
    i=int(sub.parent.name)
    shutil.copyfile(here/'fulfil_media.py',sub.parent/'fulfil_media.py')
    write(i,'客户版制作.txt',f"""本包的 story.mp4、captions.srt 与 replace.py 仅供试跑。replace.py 会保留演示声音。
请为每单在仓库之外新建独立目录，放入已确认授权范围的资料。
1. 从 01.jpg 开始连续编号，每段字幕对应一张同色彩空间的 JPEG。
2. captions.srt 使用 UTF-8，从 00:00:00,000 开始，每段字幕首尾相接。
3. voice.wav 使用无压缩 PCM，时长与最后一段字幕结束时间相差不超过 0.1 秒。
4. 在工具目录运行
python -m pip install imageio-ffmpeg
python fulfil_media.py "素材目录" "新文件.mp4"{' --vertical' if i in (21,29,33,36) else ''}
5. 交付 H.264、AAC、25 帧每秒，默认横版 1920×1080，加 --vertical 则为 1080×1920。字幕为可切换轨道，若投放平台不显示，请另交 SRT。
6. 真机检查首尾、姓名和停顿，逐段确认没有黑边或遮挡。此工具只生成有声图片序列，不替代实拍、角色动画或数字人口型制作。""")
shutil.copyfile(here/'products.py',folder(93)/'093.py')
write(93,'启动.txt','python -m pip install pillow\npython 093.py "素材目录" --size 1200\n每个编号各需 front、back，例如 B-20-front.png 与 B-20-back.jpg。支持 JPG 和 PNG。只读取当前层；重复、缺图或无法解码时不发布。确认 processed 中的图与清单，源文件保持原样。')
for i in (57,67,73,95):
    old=(lab/'files/067.html').read_text(encoding='utf8')
    head=re.sub('<title>.*?</title>',f'<title>{items[i]["name"]}</title>',old.split('<header>')[0])
    data={57:'日期,类别,收入,支出\n2026-06-01,售货,80,0\n2026-06-01,原料,0,30\n2026-06-02,包装,0,5',
          67:'日期,金额\n2026-06-07,12\n2026-06-08,8\n,6',
          73:'明细编号,数量,单价\nA01,2,15\nA02,1,20\nA01,2,15',
          95:'地区,项目,截止日,原链\n杭州,弱电改造,2026-06-15,\n杭州,弱电巡检,,\n杭州,弱电工程,2026-06-09,'}[i]
    form='<label>地区<input id=area value="杭州"></label><label>关键词<input id=term value="弱电"></label><label>基准日<input type=date id=date value="2026-06-10"></label>' if i==95 else ''
    write(i,'index.html',head+f'''<body data-mode="{i}"><header>本地计算　/　请先替换示例</header><h1>{items[i]["name"]}</h1>
<p>UTF-8 CSV，列顺序为 {data.splitlines()[0]}。可省表头，每条占一行。请核对待核行后再使用结果。</p>{form}
<input id="upload" type=file accept=".csv,.txt"><textarea aria-label="明细" style="width:100%">{data}</textarea><button>重新计算</button><button id="save">下载核对表</button><pre aria-live="polite"></pre><script>{(here/'accounts.js').read_text(encoding='utf8')}</script></body></html>''')
write(67,'运行说明.txt','UTF-8 CSV，日期、金额两列，可省表头。日期用 YYYY-MM-DD，金额最多两位小数。周一归组，退单填负值，待核行不参与汇总。')
for p in out.glob('???/edit.html'):
    s=p.read_text(encoding='utf8')
    if 'id="clean"' in s: continue
    s=s.replace('<meta charset=utf-8>','<meta charset=utf-8><meta name="viewport" content="width=device-width, initial-scale=1">')
    s=s.replace('<article contenteditable="true">','''<button id="clean" onclick="publish()">导出客户阅读版</button>
<div id="notice" role="status"></div><article contenteditable="plaintext-only">''')
    s=s.replace('@media print{button{','body{overflow-wrap:anywhere;padding:0 12px} button{margin:4px} #notice{color:#9c421a} @media print{button,#notice,article>small{')
    s=s.replace('<script>',r'''<script>
function publish(){
  const a=document.querySelector('article').cloneNode(true)
  a.removeAttribute('contenteditable')
  a.querySelectorAll('small,script,iframe,object,embed').forEach(e=>e.remove())
  const title=a.querySelector('h1')?.textContent.trim()
  const notice=document.querySelector('#notice')
  notice.textContent=''
  if(!title||a.textContent.trim()===title){notice.textContent='请保留标题及正文';return}
  const marks=a.textContent.match(/模拟|示例|虚构|占位|待核|待补|待定|待确认|_{2,}/g)
  if(marks&&!confirm('正文中含有 '+[...new Set(marks)].join('、')+'。仅在这是约定交付的空白模板或练习时继续。'))return
  const doc=document.implementation.createHTMLDocument(title)
  doc.documentElement.lang='zh'
  doc.head.prepend(document.querySelector('meta[charset]').cloneNode())
  doc.head.append(document.querySelector('meta[name=viewport]').cloneNode(),document.querySelector('style').cloneNode(true))
  doc.body.append(a)
  const link=document.createElement('a')
  link.href=URL.createObjectURL(new Blob(['<!doctype html>'+doc.documentElement.outerHTML],{type:'text/html;charset=utf-8'}))
  link.download='阅读版.html';link.click()
  setTimeout(()=>URL.revokeObjectURL(link.href),1000)
}
''')
    p.write_text(s,encoding='utf8')


for i in (99,100):
    path=folder(i)/'index.html'
    s=path.read_text(encoding='utf8')
    logic="""const grouped=new Map()
for (const row of rows) {
  const [id,...rest]=row, text=rest.join(',')
  if(!id){res.push('待补编号　'+text);continue}
  if(!grouped.has(id))grouped.set(id,new Set())
  grouped.get(id).add(text)
}
for(const [id,values] of grouped) {
  if(values.size>1){res.push(id+'　同号冲突，待人工核对');continue}
  const [q]=values
"""
    if i==99:
        logic+="""const reason=q.includes('错误')&&q.includes('发票')?'跨组问题，人工判定':q.includes('发票')?'财务组，涉及发票':q.includes('错误')?'技术组，页面错误':'人工判定'
  res.push(id+'　'+q+' → '+reason+'　待人工确认，未派发')
}"""
    else:
        logic+="""const flow=new Map(Object.entries({'询价中':'补充需求','报价中':'等待确认范围','样稿已确认':'创建制作待办','制作中':'等待完稿','验收中':'等待反馈','退回':'返修','验收通过':'安排回访','回访':'记录反馈'}))
  res.push(id+' → '+(flow.get(q)||'状态待核'))
}"""
    write(i,'index.html',s[:s.index('let res=[]')]+ 'let res=[];\n'+logic+'\n'+s[s.index("$('pre').textContent=res.join"):])
