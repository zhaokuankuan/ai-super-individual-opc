"""离线交付、内容工具及异常场景回归。临时目录只使用测试资料。"""
from base import *
import hashlib,zipfile,wave,base64,io
from PIL import Image
from fulfil_media import build
from products import export

def ready():
    for check in t.locator('input[type=checkbox]').all():
        check.check()

def submit():
    ready()
    t.click('#release')
    t.locator('#release:enabled').wait_for()

def verify(d):
    for z in sorted((out/'packages').glob('*.zip')):
        with zipfile.ZipFile(z) as package:
            s=package.read('client.html').decode()
            config=json.loads(s.split('const specs=')[1].splitlines()[0])
            assert list(config)==[z.stem]
            assert config[z.stem]['name']==items[int(z.stem)]['name']
    t.goto((out/'client.html').as_uri()+'#022')
    assert t.locator('option').count()==100
    assert t.input_value('#case')=='022'
    for i in range(1,101):
        t.select_option('#case',f'{i:03}')
        assert t.input_value('#criteria') and t.input_value('#scope')
    t.select_option('#case','022')
    t.set_viewport_size({'width':1280,'height':930})
    t.screenshot(type='jpeg',full_page=True,quality=86)
    t.set_viewport_size({'width':375,'height':812})
    assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
    t.set_viewport_size({'width':1280,'height':930})
    t.click('#release')
    assert '填齐' in t.text_content('#status')
    for key,value in dict(order='QA-071',use='门店陈列',date='2027-02-20',terms='一轮修订，三日内反馈',rights='仅门店展示，不含源件',evidence='INTERNAL-ONLY').items():
        t.fill('#'+key,value)
    with t.expect_download() as ev:t.click('#brief')
    assert '待收材料' in ev.value.path().read_text(encoding='utf8')
    t.click('summary:has-text("本地订单草稿")')
    with t.expect_download() as draft:t.click('#exportDraft')
    draft.value.save_as(d/'订单.internal.json')
    t.fill('#order','替换')
    t.once('dialog',lambda dialog:dialog.accept())
    t.set_input_files('#importDraft',d/'订单.internal.json')
    t.wait_for_function("document.querySelector('#order').value==='QA-071'")
    assert not t.input_value('#evidence')
    t.fill('#evidence','INTERNAL-ONLY')
    t.set_input_files('#files',d/'订单.internal.json')
    assert not t.locator('#list li').count()
    t.set_input_files('#files',folder(22)/'copy.txt')
    submit()
    assert '演示稿' in t.text_content('#status'),t.text_content('#status')
    t.click('#list button')
    target=d/'标题定稿.txt'
    target.write_text('手拉坯青瓷茶杯 200 毫升',encoding='utf8')
    t.set_input_files('#files',target)
    t.set_input_files('#files',target)
    assert '未加入' in t.text_content('#status') and t.locator('#list li').count()==1
    ready()
    t.fill('#version','v2')
    assert not t.locator('input[type=checkbox]').first.is_checked()
    with t.expect_download() as ev:submit()
    with zipfile.ZipFile(ev.value.path()) as z:
        assert set(z.namelist())=={'标题定稿.txt','交付说明.txt','SHA256SUMS'}
        assert z.testzip() is None
        assert z.read(target.name)==target.read_bytes()
        assert b'INTERNAL-ONLY' not in z.read('交付说明.txt')
        for row in z.read('SHA256SUMS').decode().splitlines():
            h,name=row.split('  ',1)
            assert hashlib.sha256(z.read(name)).hexdigest()==h
    with t.expect_download() as ev:t.click('#record')
    assert 'INTERNAL-ONLY' in ev.value.path().read_text(encoding='utf8')
    t.click('#list button')
    t.set_input_files('#files',out/'packages/022.zip')
    submit()
    assert '内部制作包' in t.text_content('#status')
    # 仅测试每项默认范围能否走完整个打包流程，不代表订单实际内容验收。
    t.on('dialog',lambda dialog:dialog.accept())
    for i in range(1,101):
        n=f'{i:03}'
        t.select_option('#case',n)
        result=t.evaluate("""async()=>{
              let blob
              const previous=save
              save=(name,data)=>{blob=data}
              for(const [id,value] of Object.entries({order:'QA',use:'本地回归',date:'2027-02-20',terms:'一轮',rights:'内部测试',evidence:'INTERNAL-ONLY'}))$(id).value=value
              const dt=new DataTransfer()
              dt.items.add(new File(['QA'],'回归测试.txt'))
              $('files').files=dt.files
              $('files').dispatchEvent(new Event('change'))
              boxes.forEach(b=>b.checked=true)
              await $('release').onclick()
              save=previous
              if(!blob)return {error:$('status').textContent}
              return {zip:btoa(String.fromCharCode(...new Uint8Array(await blob.arrayBuffer())))}
            }""")
        assert 'zip' in result,(n,result)
        with zipfile.ZipFile(io.BytesIO(base64.b64decode(result['zip']))) as z:
            assert z.testzip() is None and items[i]['name'] in z.read('交付说明.txt').decode()
    for i,raw,expected in [
        (57,'日期,类别,收入,支出\n2026-03-01,"摊位,一",0.1,0\n2026-03-02,B,0.2,0',['收入 0.30']),
        (67,'2026-06-01,0.1\n2026-06-02,0.2\n2026-06-03,-0.03\n2026-02-30,10',['0.27 元','第 4 行待核']),
        (73,'A,1,3\nA,2,2\nB,2,2.00\nB,2,2\nC,1,1.098',['冲突','合计 4.00','第 5 行待核']),
        (95,'南京,园林,2027-02-01,',['今日截止','缺有效原链']),
        (99,'T01,页面错误\nT01,发票\n,发票',['冲突','待补编号']),
        (100,'A,样稿已确认\nA,样稿已确认\nB,退回\nB,报价中',['创建制作待办','冲突'])]:
        t.goto((folder(i)/'index.html').as_uri())
        if i==95:
            for k,v in [('area','南京'),('term','园林'),('date','2027-02-01')]:t.fill('#'+k,v)
        t.fill('textarea',raw)
        t.locator('button').first.click()
        report=t.text_content('pre')
        assert all(s in report for s in expected),report
        if i==100: assert report.count('创建制作待办')==1
    t.goto((folder(22)/'edit.html').as_uri())
    t.eval_on_selector('article p:last-child','p=>p.remove()')
    with t.expect_download() as ev:t.click('#clean')
    clean=ev.value.path().read_text(encoding='utf8')
    assert '蓝釉' in clean and all(s not in clean for s in ['<button','<script','contenteditable','022'])
    from PIL import Image
    for side in ['front','back']:
        Image.new('RGBA',(150,80),(35,75,10,0)).save(d/f'NEW-8-{side}.png')
    export(d,800)
    with Image.open(d/'processed/NEW-8-back.jpg') as img:
        assert img.size==(800,800) and min(img.getpixel((400,400)))>250
    for j in range(1,3):
        shutil.copyfile(root/'runs/087/out0.jpg',d/f'{j:02}.jpg')
    with wave.open(str(d/'voice.wav'),'wb') as w:
        w.setparams((1,2,16000,0,'NONE','NONE'))
        w.writeframes(bytes(64000))
    srt='1\n00:00:00,000 --> 00:00:01,000\n清晨\n\n2\n00:00:01,000 --> 00:00:02,000\n出发'
    (d/'captions.srt').write_text(srt,encoding='utf8')
    build(d,d/'film.mp4',False)
    t.goto((d/'film.mp4').as_uri())
    t.wait_for_function("document.querySelector('video').videoWidth===1920")
    assert t.eval_on_selector('video','v=>Math.abs(v.duration-2)<0.1')
    (d/'captions.srt').write_text(srt.replace('01,000 -->','01,100 -->'),encoding='utf8')
    try:build(d,d/'bad.mp4',False)
    except ValueError:pass
    else:raise AssertionError('未拒绝时间断档')
    assert not (d/'bad.mp4').exists()

t=start()
t.set_default_timeout(5000)
try:
    with tempfile.TemporaryDirectory() as temp:verify(Path(temp))
finally:end()
print('客户资料隔离、单项配置、导出校验、阅读版、数据工具、商品图和视频测试通过')
