from base import *
import base64, re, sys, zipfile
for p in (lab/'files').iterdir():
    if p.suffix in ['.pdf','.pptx','.xlsx','.zip','.py']:
        shutil.copyfile(p,folder(int(p.stem))/p.name)
for i in (59,71,72,73,91):
    for src in (root/'examples').glob(f'{i:03}.*'):
        if src.suffix!='.html':
            shutil.copy(src,folder(i))
for n in (66,84,85):
    with zipfile.ZipFile(folder(n)/f'{n:03}.zip') as z:
        z.extractall(folder(n))
write(56,'使用说明.txt','打开 056.pptx，另存项目副本。依次改活动标题、议程、报名与到场数、配图说明和书单截止日。用选择窗格逐个修改文本与形状，发布前移除示例数据。')
write(66,'expected.txt','2026-06-01　A、B\n日期缺失　C\n记录数　3')
write(74,'mapping.txt','输出 1 ← 059.pdf（2 页）第 2 页\n输出 2 ← 072.pdf（5 页）第 2 页')
write(84,'启动.txt','微信开发者工具导入含 app.json 的目录，使用自己的测试账号。依次录入 10 和 15，重开当天累计应为 25。缓存保存在当前设备。')
write(85,'启动.txt','Chrome 扩展程序 → 开发者模式 → 加载已解压的扩展程序 → 选择含 manifest.json 的目录。选中弹窗输入 A 空格 B，结果应为 3 和 2。')
write(88,'启动.txt','python -m pip install pymupdf\npython 088.py 输入.pdf 2,1 输出.pdf\n输出文件必须尚不存在。')
write(93,'启动.txt','python -m pip install pillow\npython 093.py 素材目录\n文件名 SKU01-front.jpg、SKU01-back.jpg、SKU02-front.jpg、SKU02-back.jpg。输出 processed 子目录。')
write(86,'启动.txt','安装含 tkinter 的 Python 3，运行 python 086.py，选择照片所在目录。核对清单后确认，输出至 photo-output，源文件不动。')
write(92,'启动.txt','运行 python 092.py 待整理目录 预览映射。核对后运行 python 092.py 待整理目录 --copy 生成 output 目录和清单。')
p=folder(92)/'092.py'
write(92,p.name,p.read_text(encoding='utf8').replace('target.mkdir()',"""for f,kind in rows: print(f.name,'→',kind)
if sys.argv[2:]!=['--copy']: raise SystemExit(0)
target.mkdir()"""))
write(91,'daily.py',r'''
"""python daily.py 091.csv 日报.csv"""
import csv,sys,re
from decimal import Decimal
from collections import defaultdict
totals=defaultdict(list)
errors=[]
with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:
    rows=csv.DictReader(f)
    if not {'门店','金额'} <= set(rows.fieldnames or []):
        raise SystemExit('须含门店、金额两列')
    for r in rows:
        name=(r['门店'] or '').strip()
        value=(r['金额'] or '').strip()
        if not name or not re.fullmatch(r'-?\d+(?:\.\d{1,2})?',value):
            errors.append([f'第 {rows.line_num} 行待核','',''])
            continue
        if name.startswith(('=','+','-','@')):name="'"+name
        totals[name].append(Decimal(value))
with open(sys.argv[2],'x',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['门店','笔数','收入'])
    for k,v in totals.items():w.writerow([k,len(v),sum(v)])
    w.writerow(['合计',sum(map(len,totals.values())),sum(sum(v) for v in totals.values())])
    w.writerows(errors)
''')
with tempfile.TemporaryDirectory() as d:
    path=Path(d)/'summary.csv'
    subprocess.run([sys.executable,'daily.py','091.csv',str(path)],cwd=folder(91),check=True)
    assert '合计,3,90' in path.read_text(encoding='utf-8-sig')
    shutil.copyfile(path,folder(91)/'summary.csv')

extras={
57:('日期,类别,收入,支出','2026-06-01,售货,80,0\n2026-06-01,原料,0,30\n2026-06-02,包装,0,5',
"""let m=new Map;for(let [d,c,a,b] of rows){
if(!valid(d)||!c||![a,b].every(x=>/^\\d+(\\.\\d{1,2})?$/.test(x||''))){res.push('待核 '+d);continue}
let k=d.slice(0,7),v=m.get(k)||[0,0];v[0]+=Math.round(+a*100);v[1]+=Math.round(+b*100);m.set(k,v)}
for(let [k,[a,b]] of m)res.push(k+'　收入 '+(a/100).toFixed(2)+'　支出 '+(b/100).toFixed(2)+'　结余 '+((a-b)/100).toFixed(2));"""),
73:('明细编号,数量,单价','A01,2,15\nA02,1,20\nA01,2,15',
"""let m=new Map,total=0;for(let [k,q,p] of rows){let a=m.get(k)||[];a.push([q,p]);m.set(k,a)}
for(let [k,v] of m){let [q,p]=v[0];if(!k||!/^\\d+$/.test(q)||!/^\\d+(\\.\\d{1,2})?$/.test(p)||new Set(v.map(String)).size>1){res.push('异常 '+k);continue}
let fee=+q*Math.round(+p*100);total+=fee;res.push(k+'　'+fee/100+' 元　排除重复 '+(v.length-1)+' 条')}res.push('合计 '+total/100+' 元');"""),
94:('主体,事件,日期,来源,采集时间','A,提货变更,2026-06-01,原文一,09:30\nA,提货变更,2026-06-02,补充二,11:00\nB,新包装,2026-06-03,原文三,16:20',
"""let m=new Map;res.push('主题｜本周公告更新（待核稿）');for(let [a,b,d,u,h] of rows){let k=a+' / '+b;let s=m.get(k)||new Set;s.add([d,u,h].join(' '));m.set(k,s)}for(let [k,v] of m)res.push(k+'　'+[...v].sort().join(' → '));"""),
95:('地区,关键词,截止日,原链。基准日 2026-06-10','杭州,弱电改造,2026-06-15,\n杭州,弱电巡检,,\n杭州,弱电工程,2026-06-09,',
"""for(let [a,b,d,u] of rows)res.push((a!=='杭州'||!b?.includes('弱电')?'地区或关键词不符':!valid(d)?'日期待查':d<'2026-06-10'?'已过期':d==='2026-06-10'?'今日截止，人工核时':'保留，杭州且含弱电')+'　'+a+b+'　'+d+'　'+(u||'缺原链，暂不转发'));"""),
96:('商品名称,规格','蓝釉陶杯,320 毫升',"""for(let [a,b] of rows){if(!a||!b){res.push('请补齐品名与规格');continue}res.push('事实表　'+a+' / '+b,'图文　今天上新：'+a+'。规格 '+b+'。','视频　拍全貌 → 细节特写 → 定格 '+b,'□ 核规格　□ 核价格　□ 核日期　待审，未排期')}"""),
97:('顾客提问','怎么拿货\n能快递吗\n我要退款\n在哪里',"""for(const r of rows){let q=r.join(',');res.push(q+' → '+(/退款|快递|配送|投诉|退货/.test(q)?'人工处理，请核查订单及规则':/拿货|自取/.test(q)?'可答，取货说明第 1 条：请到店自取':'需补充，请说明咨询的商品与事项'))}"""),
98:('问题。v2 为现行手册，v1 已归档，生效日期待提供','何时登记\n周几登记\n旧版何时登记\n几点截止',"""for(let [q] of rows)res.push(q+' → '+(!/登记/.test(q)||/几点|截止/.test(q)?'资料未提供依据':/旧版/.test(q)?'归档 v1 第 1 段　周三，已失效':/周几|何时|哪天/.test(q)?'现行 v2 第 1 段　周一登记':'资料未提供依据'));"""),
99:('工单编号,问题','T01,页面错误\nT02,发票咨询\n,其他',"""for(let [k,q] of rows)res.push((k||'缺编号')+' → '+(!k?'待补编号':q?.includes('发票')?'财务组，涉及发票':q?.includes('错误')?'技术组，页面错误':'待核问题类型')+'　待人工确认，未派发');"""),
100:('项目,状态','A,询价中\nB,报价中\nC,样稿已确认',"""const flow=new Map(Object.entries({'询价中':'补充需求','报价中':'等待确认范围','样稿已确认':'创建制作待办','制作中':'等待完稿','验收中':'等待反馈','退回':'返修','验收通过':'安排回访','回访':'记录反馈'}));for(let [k,s] of rows)res.push(k+' → '+(k?flow.get(s)||'状态待核':'缺编号'));""")}
for i in [57,67,73,81,82,83,87,89,90,*range(94,101)]:
    src=lab/'files'/f'{i:03}.html'
    s=(src if src.exists() else lab/'files/067.html').read_text(encoding='utf8')
    s=re.sub('<header>.*?</header>',f'<header>OPC　/　{i:03}</header>',s)
    if i in extras:
        spec,demo,logic=extras[i]
        s=s[:s.index('<h1>')]+f'<h1>{items[i]["name"]}</h1><p>每行一条，英文逗号分隔。{spec}</p><textarea>{demo}'+s[s.index('</textarea>'):]
        s=s[:s.index('let res=[]')]+"""let res=[];function valid(d){let t=new Date(d+'T00:00:00Z');return !isNaN(t)&&t.toISOString().slice(0,10)===d}"""+logic+s[s.index("$('pre').textContent=res.join"):]
        s=re.sub('<title>.*?</title>',f'<title>{items[i]["name"]}</title>',s)
    if i==87:s=s.replace("f.name+'　'+c.width","f.name+'　'+b.width+' × '+b.height+' → '+c.width").replace('b.close()','').replace("document.createElement('br'))","document.createElement('br'));b.close()")
    if i==89:s=s.replace('负责三家门店的报表汇总。','门店周报整理｜负责三家门店报表汇总。&#10;活动报名整理｜汇总名单并跟进缺项。').replace('</style>','@page{size:A4;margin:16mm}h2:empty,article:empty{display:none}</style>')
    if i==83:s=s.replace('时间和地点待确认后单独通知。','')
    if i in [81,82,83]:
        (folder(i)/'art').mkdir(exist_ok=True)
        for name in set(re.findall(r'\.\./art/(\w\.png)',s)):
            shutil.copy(lab/'art'/name,folder(i)/'art'/name)
        s=s.replace('../art/','art/')
    if i in [57,67,73]:
        s=s.replace('<textarea>',"""<input type=file accept=".csv,.txt" onchange="if(this.files.length)this.files[0].text().then(v=>{document.querySelector('textarea').value=v;run()})"><textarea>""")
    write(i,'index.html',s)
write(67,'sample.csv','2026-06-07,12\n2026-06-08,8\n,6')
write(67,'运行说明.txt','Chrome 159 本地试跑。无表头 UTF-8 CSV，日期 YYYY-MM-DD 与金额用英文逗号分隔。读取 → 日期金额校验 → 周一归组 → 下载新 TXT。跨周样例为 12、8，异常 6。')