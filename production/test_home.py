"""离线主页与发布清单回归。"""
import tempfile
from pathlib import Path
from base import start, end, root
from catalog import projects, files_for


def verify(t):
    errors = []
    t.on('pageerror', lambda e: errors.append(str(e)))
    t.goto((root/'index.html').as_uri()+'#022')
    assert t.locator('nav button').count() == len(projects)
    assert '商品标题' in t.text_content('h1')
    t.fill('#prompt','我的编辑')
    t.fill('#q','陶杯')
    assert t.locator('nav button').count() >= 2
    t.select_option('#formats','PDF')
    t.click('#clear')
    t.click('button[value="016"]')
    t.click('button[value="022"]')
    assert t.input_value('#prompt') == '我的编辑'
    t.click('#star')
    t.click('#done')
    t.select_option('#view',label='我的收藏')
    assert t.locator('nav button').count() == 1
    t.select_option('#view',label='已完成')
    assert t.locator('nav button').count() == 1
    t.click('#clear')
    t.select_option('#route',label='自动化服务')
    assert t.locator('nav button').count() == 3
    t.fill('#q','不存在的项目')
    assert not t.is_visible('#project')
    t.click('#clear')
    t.set_viewport_size({'width':375,'height':800})
    assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        folder=Path(d)
        (folder/'ok.txt').touch()
        x=dict(files=['ok.txt'],primary='ok.txt')
        files_for(folder,x)
        (folder/'多余文件.txt').touch()
        try:
            files_for(folder,x)
        except ValueError:
            pass
        else:
            raise AssertionError('未拦截清单外文件')
    t=start()
    try:
        t.set_default_timeout(5000)
        verify(t)
    finally:
        end()
    print('首页和文件清单回归通过')
