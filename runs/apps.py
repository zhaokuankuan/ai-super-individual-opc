"""操作离线 HTML 附件，保留交互结果。"""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from PIL import Image
from playwright.sync_api import sync_playwright

out = Path(__file__).resolve().parent
files = out.parent/'lab/files'
checks = {
    '067': ['异常', '2026-06-01', '2026-06-08', '12 元', '8 元'],
    '094': ['→'], '095': ['待查', '过期', '保留'],
    '096': ['待审图文', '待审视频'], '097': ['到店自取', '转人工'],
    '098': ['周一', '未找到依据', '已失效'],
    '099': ['建议技术组', '建议财务组', '待补'], '100': ['制作终稿', '等待确认范围']
}


def run(page, n, tmp):
    dest = out/n
    dest.mkdir(exist_ok=True)
    src = files/f'{n}.html'
    if n == '085':
        with ZipFile(files/'085.zip') as z:
            for name in ('popup.html','count.js'):
                z.extract(name,tmp)
        src = tmp/'popup.html'
    page.goto(src.as_uri())
    page.set_default_timeout(5000)
    button = page.locator('button').first
    if n in checks:
        button.click()
        result = page.locator('pre').text_content()
        assert all(token in result for token in checks[n]), result
        if n=='094':
            assert len(result.splitlines())==2
        with page.expect_download() as event:
            page.click('#save')
        event.value.save_as(dest/'app.txt')
        assert (dest/'app.txt').read_text(encoding='utf8') == result
    elif n == '043':
        assert page.locator('section figure').count()==6
        for section in page.locator('section').all():
            section.scroll_into_view_if_needed()
            assert section.inner_text().strip()
    elif n == '081':
        for b in page.locator('section button').all():
            b.click()
            assert page.is_visible('dialog figure')
            page.keyboard.press('Escape')
            assert not page.is_visible('dialog')
        button.click()
    elif n in ['082','083']:
        page.fill('textarea', '想了解周六下午四人的烘焙课，可选时段和费用是多少？' if n=='082' else '小鱼、小林，愿你们的每一天都有新故事。')
        button.click()
        assert page.eval_on_selector('textarea','t=>t.selectionStart===0 && t.selectionEnd===t.value.length')
    elif n=='085':
        for s in ['A B','A\nB','', 'A B']:
            page.fill('textarea',s)
            assert page.text_content('p') == f'含空白 {len(s)}　去空白 {len(s.strip().replace(" ","").replace(chr(10),""))}'
    elif n=='087':
        sizes = [(2400,1600),(600,400),(800,1600)]
        paths=[]
        for i,size in enumerate(sizes):
            path=tmp/f'test{i}.jpg'
            Image.new('RGB',size,['teal','gold','coral'][i]).save(path)
            paths.append(path)
        page.set_input_files('input',paths)
        for i,size in enumerate([(1200,800),(600,400),(600,1200)]):
            path=dest/f'out{i}.jpg'
            with page.expect_download() as event:
                page.locator('a').nth(i).click()
            event.value.save_as(path)
            with Image.open(path) as img:
                assert img.size == size
    elif n=='089':
        page.fill('textarea','门店周报整理｜汇总三家门店报表，跟进缺项。\n活动报名整理｜汇总报名表，标记缺项并跟进。')
        assert '活动报名整理' in page.text_content('article')
        page.pdf(path=dest/'resume.pdf',format='A4')
    elif n=='090':
        for left in [2,1,0]:
            button.click()
            assert f'剩余 {left}' in page.text_content('pre')
        page.reload()
        button.click()
        assert '额度已用完' in page.text_content('pre')
    page.screenshot(path=dest/'app.jpg',full_page=True,quality=85)
    print(n,'OK',flush=True)


with TemporaryDirectory() as tmp, sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome')
    for n in sorted([*checks,'043','081','082','083','085','087','089','090']):
        page=browser.new_page(viewport={'width':1080,'height':640})
        run(page,n,Path(tmp))
        page.close()
    browser.close()
