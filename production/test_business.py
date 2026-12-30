"""从报价到交付草稿的离线回归。"""
from base import start, end, root, json


def verify(t):
    errors=[]
    t.on('pageerror',lambda e:errors.append(str(e)))
    t.on('dialog',lambda d:d.accept())
    t.goto((root/'business/index.html').as_uri()+'#073')
    assert t.input_value('#project')=='073'
    for k,v in dict(order='QA-7',alias='TEST-ALIAS',hours='2',rate='50',tools='10',
                    reserve='25',received='90.10',spent='10.01',worked='1.5',note='INTERNAL').items():
        t.fill('#'+k,v)
    t.click('#apply')
    assert t.input_value('#price')=='135.00'
    t.click('#save')
    assert '5.09' in t.text_content('#summary')
    t.select_option('#stage','返修')
    t.fill('#version','v2')
    t.click('#save')
    assert t.locator('#history li').count()==2
    with t.expect_download() as ev:t.click('#draft')
    draft=ev.value.path()
    text=draft.read_text(encoding='utf8')
    assert all(word not in text for word in ['INTERNAL','TEST-ALIAS','spent','received','rate'])
    with t.expect_download() as ev:t.click('#backup')
    backup=ev.value.path()
    t.click('#new')
    t.fill('#order','QA-8')
    t.fill('#alias','OTHER')
    t.fill('#received','0.001')
    t.click('#save')
    assert t.locator('nav button').count()==1
    t.fill('#received','0.02')
    t.click('#save')
    assert '90.12' in t.text_content('#summary')
    t.select_option('#customer','OTHER')
    assert '90.12' not in t.text_content('#summary')
    t.set_input_files('#file',draft)
    t.wait_for_function("document.querySelector('#status').textContent.includes('导入失败')")
    t.set_input_files('#file',backup)
    t.wait_for_function("document.querySelector('#order').value==='QA-7'")
    assert t.locator('#history li').count()==2
    t.set_viewport_size({'width':375,'height':800})
    assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
    t.goto((root/'delivery/client.html').as_uri())
    t.set_input_files('#importDraft',draft)
    t.wait_for_function("document.querySelector('#order').value==='QA-7'")
    assert t.input_value('#case')=='073' and t.input_value('#version')=='v2'
    assert not errors,errors


if __name__=='__main__':
    t=start()
    try:
        t.set_default_timeout(5000)
        verify(t)
    finally:
        end()
    print('报价、订单、客户筛选、复盘、备份和交付草稿验证通过')
