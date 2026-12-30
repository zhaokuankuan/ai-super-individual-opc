"""生成三个独立发行包，仅纳入 Git 已跟踪的项目文件。"""
import hashlib
import posixpath
import re
import subprocess
import zipfile
from catalog import root

dist=root/'dist'
dist.mkdir(exist_ok=True)
paths=subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().strip('\0').split('\0')


def include(path,edition):
    if path.endswith('.internal.json') or path.startswith('dist/'):
        return False
    if edition=='full':
        return True
    if path.startswith(('production/','data/','delivery/packages/','.')) or path=='delivery/SHA256SUMS':
        return False
    if edition=='learn':
        return not path.startswith(('runs/','lab/','delivery/')) or path.startswith('delivery/previews/') or path=='delivery/client.html'
    return True


def content(name,edition,names):
    path=root/name
    if path.is_symlink() or not path.resolve().is_relative_to(root):
        raise ValueError(name)
    data=path.read_bytes()
    if edition=='full':
        return data
    if name=='index.html':
        s=data.decode().replace('<html ',f'<html data-edition="{edition}" ')
        if edition=='learn':
            s=re.sub(r'<a href="(?:delivery|runs)/index.html">[^<]+</a>','',s)
        return s.encode()
    if name=='delivery/index.html':
        return re.sub(r'<a href="packages/[^"]+" download>制作包</a> · ','',data.decode()).encode()
    if name.endswith('.md'):
        def link(m):
            ref=m[2].split('#')[0]
            if not ref or '://' in ref:
                return m[0]
            target=posixpath.normpath(posixpath.join(posixpath.dirname(name),ref))
            if target in names or any(n.startswith(target+'/') for n in names):
                return m[0]
            return m[1]+'（完整版）'
        return re.sub(r'!?\[([^\]]*)\]\(([^)]+)\)',link,data.decode()).encode()
    return data


sums=[]
for edition in ['learn','practice','full']:
    names={name for name in paths if include(name,edition)}
    target=dist/f'opc-{edition}.zip'
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
        z.comment=b'OPC-INTERNAL-V1'
        for name in sorted(names):
            z.writestr(zipfile.ZipInfo(name),content(name,edition,names),compress_type=zipfile.ZIP_DEFLATED,compresslevel=5)
    with zipfile.ZipFile(target) as z:
        required={'index.html','web/projects.js','web/home.js','business/index.html','delivery/client.html'}
        if z.testzip() or not required.issubset(z.namelist()):
            raise ValueError(edition)
    with target.open('rb') as stream:
        sums.append(hashlib.file_digest(stream,'sha256').hexdigest()+'  '+target.name)
    print(target.name,len(names),round(target.stat().st_size/1048576,2),'MiB')
(dist/'SHA256SUMS').write_text('\n'.join(sums)+'\n',encoding='utf8',newline='\n')
