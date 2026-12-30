"""离线发行包冒烟检查。在临时目录验证首页各项目链接和台账。"""
import hashlib
import tempfile
import zipfile
from pathlib import Path
from base import root, start, end
from catalog import projects


def verify(t,path):
    with tempfile.TemporaryDirectory() as temp, zipfile.ZipFile(path) as z:
        folder=Path(temp)
        # 只展开运行首页和台账所需的部分，其余链接和包内路径逐项比对。
        names=set(z.namelist())
        for name in names:
            if name=='index.html' or name.startswith(('web/','business/','delivery/previews/')):
                z.extract(name,folder)
        t.goto((folder/'index.html').as_uri()+'#073')
        assert t.locator('nav button').count()==len(projects)
        assert t.evaluate("document.querySelector('img').naturalWidth>0")
        links=t.evaluate("""()=>projects.flatMap(x=>{
          show(x)
          return Array.from(document.links,a=>a.getAttribute('href').split('#')[0])
        })""")
        assert not set(links)-names,set(links)-names
        assert ('delivery/packages/073.zip' in links)==(path.stem=='opc-full')
        assert ('runs/index.html' in links)==(path.stem!='opc-learn')
        t.goto((folder/'business/index.html').as_uri()+'#073')
        assert t.input_value('#project')=='073'
        t.goto('about:blank')


if __name__=='__main__':
    t=start()
    try:
        for line in (root/'dist/SHA256SUMS').read_text().splitlines():
            digest,name=line.split()
            p=root/'dist'/name
            with p.open('rb') as f:
                assert hashlib.file_digest(f,'sha256').hexdigest()==digest
            verify(t,p)
            print(name,'首页链接、预览、台账与摘要通过')
    finally:
        end()
