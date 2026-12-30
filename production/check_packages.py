from base import *
from catalog import projects, files_for, prompt
import hashlib, re,zipfile
expected={x['n']:x for x in projects}
lines=(out/'SHA256SUMS').read_text().splitlines()
assert len(lines)==len(expected)
assert {line.split()[1] for line in lines}=={'packages/'+n+'.zip' for n in expected}
assert {p.stem for p in (out/'packages').glob('*.zip')}==set(expected)
for doc in out.glob('**/README.md'):
    for ref in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
        assert (doc.parent/ref.split('#')[0]).exists(),ref
t=start()
t.goto((root/'index.html').as_uri())
t.click('a[href="delivery/index.html"]')
assert t.locator('article').count()==100
t.select_option('select','有声图文')
assert t.locator('article:visible').count()==16
t.fill('input','028')
assert t.locator('article:visible').count()==1
with t.expect_download() as e:t.click('article:visible a[download]')
assert e.value.path().read_bytes()==(out/'packages/028.zip').read_bytes()
t.set_viewport_size({'width':375,'height':800})
assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
with tempfile.TemporaryDirectory() as d:
    for line in lines:
        digest,path=line.split()
        p=out/path
        assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
        dest=Path(d)/p.stem
        with zipfile.ZipFile(p) as z:
            assert 'client.html' in z.namelist() and z.testzip() is None
            n=p.stem
            x=expected[n]
            contents={'files/'+item.relative_to(out/n).as_posix():item.read_bytes() for item in files_for(out/n,x)}
            contents['reference/prompt.txt']=prompt(x).encode()
            contents['reference/opc-'+n+'.zip']=(root/f'skills/opc-{n}.zip').read_bytes()
            contents['reference/preview.jpg']=(out/f'previews/{n}.jpg').read_bytes()
            assert z.comment==b'OPC-INTERNAL-V1'
            assert sorted(z.namelist())==sorted([*contents,'README.txt','client.html'])
            assert all(z.read(k)==v for k,v in contents.items()),n
            z.extractall(dest)
        t.goto((dest/'client.html').as_uri())
        assert t.input_value('#case')==p.stem and t.input_value('#scope')
        for file in (dest/'files').glob('**/*.html'):
            failed=[]
            page=t.context.browser.new_page()
            page.on('requestfailed',lambda r:failed.append(r.url))
            page.on('pageerror',lambda e:failed.append(str(e)))
            page.goto(file.as_uri())
            assert not failed,(file,failed)
            page.close()
end()
print('100 archive checks, standalone HTML load, navigation, filter, download and mobile layout passed')
