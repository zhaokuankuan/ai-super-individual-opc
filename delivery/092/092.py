"""用法：python 092.py 练习目录。只复制，不改原件。"""
import sys,shutil
from pathlib import Path
root=Path(sys.argv[1]).resolve(strict=True)
target=root/'output'
rows=[]
for f in sorted(root.iterdir()):
 if f.is_symlink() or not f.is_file():continue
 kind={'.jpg':'图片','.jpeg':'图片','.png':'图片','.pdf':'文档'}.get(f.suffix.lower(),'待确认')
 rows.append((f,kind))
for f,kind in rows: print(f.name,'→',kind)
if sys.argv[2:]!=['--copy']: raise SystemExit(0)
target.mkdir()
for f,kind in rows:
 (target/kind).mkdir(exist_ok=True)
 shutil.copyfile(f,target/kind/f.name)
(target/'清单.txt').write_text('\n'.join(f'{f.name} → {kind}' for f,kind in rows),encoding='utf8')
