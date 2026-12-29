"""从仓库根目录执行 python runs/replay.py [起始编号] [结束编号]。"""
from pathlib import Path
import json
import sys
import fitz
from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent
LAB = OUT.parent / 'lab'


def replay(browser, item):
    n = item['n']
    target = OUT / n
    target.mkdir(exist_ok=True)
    page = browser.new_page(viewport={'width': 1320, 'height': 850})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('requestfailed', lambda r: errors.append(r.url))
    page.goto((LAB / 'index.html').as_uri() + '#' + n)
    assert page.locator('select').input_value() == n
    assert item['brief'] in page.locator('#page').text_content()
    title, *lines = item['parts']
    expected = '\n'.join(item['parts'])
    for step in range(1, 5):
        assert page.locator('nav .on').inner_text().startswith(f'0{step}')
        if step == 2:
            page.fill('input', title)
            page.fill('textarea', '\n'.join(lines))
            page.eval_on_selector('textarea', 't=>t.style.height=t.scrollHeight+4+"px"')
        if step == 3:
            assert page.locator('#proof h1,#proof h2,#proof p').all_text_contents() == item['parts']
            page.pdf(path=target/'proof.pdf', format='A4', print_background=True,
                     margin={'top':'12mm','bottom':'12mm','left':'8mm','right':'8mm'})
            with fitz.open(target/'proof.pdf') as pdf:
                assert len(pdf) == 1 and pdf[0].get_text().strip()
        if step == 4:
            with page.expect_download() as download:
                page.click('#save')
            assert download.value.suggested_filename == n + '-样稿.txt'
            path = target/'result.txt'
            download.value.save_as(path)
            assert path.read_bytes() == expected.encode()
        page.evaluate("""async () => {
          await document.fonts.ready
          for (const tile of document.querySelectorAll('.tile')) {
            const img = new Image()
            img.src = getComputedStyle(tile).backgroundImage.slice(5,-2)
            await img.decode()
          }
        }""")
        page.screenshot(path=target/f'{step}.jpg', full_page=True, quality=84)
        if step < 4:
            page.click('#next')
    assert not errors, errors
    page.close()
    print(n, 'OK', flush=True)


if __name__ == '__main__':
    start, end = (list(map(int, sys.argv[1:])) + [100])[:2] if len(sys.argv)>1 else (1,100)
    items = json.loads((LAB/'data.js').read_text(encoding='utf8').split('=',1)[1])
    assert [r['n'] for r in items] == [f'{i:03}' for i in range(1,101)]
    with sync_playwright() as pw:
        chrome = pw.chromium.launch(channel='chrome')
        for item in items[start-1:end]:
            replay(chrome, item)
        chrome.close()
