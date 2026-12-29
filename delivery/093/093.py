"""python 093.py 输入目录。文件名为任意编号-front.jpg 或 编号-back.png。"""
import argparse
from pathlib import Path
import re
import tempfile
from PIL import Image,ImageOps

def export(root,size):
    dest=root/'processed'
    if dest.exists():
        raise SystemExit('输出目录已存在，请改用新目录')
    records={}
    for p in sorted(root.iterdir()):
        if p.suffix.lower() not in {'.jpg','.jpeg','.png'}:
            continue
        m=re.fullmatch(r'(.+)-(front|back)',p.stem,re.I)
        if not m or p.is_symlink() or not p.is_file():
            raise SystemExit(f'文件名或类型需核对 {p.name}')
        sku,side=m.groups()
        key=(sku.casefold(),side.lower())
        if key in records:
            raise SystemExit('重复编号与视角 '+p.name)
        records[key]=p
    if not records:
        raise SystemExit('没有可处理的图片')
    missing=[f'{sku}-{side}' for sku in sorted({k[0] for k in records}) for side in ('front','back') if (sku,side) not in records]
    if missing:
        raise SystemExit('缺图 '+', '.join(missing))
    with tempfile.TemporaryDirectory(dir=root) as temp:
        out=Path(temp)/'result'
        out.mkdir()
        rows=[]
        for p in records.values():
            with Image.open(p) as im:
                pic=ImageOps.exif_transpose(im).convert('RGBA')
                bg=Image.new('RGB',pic.size,'white')
                bg.paste(pic,mask=pic.getchannel('A'))
                name=p.stem+'.jpg'
                ImageOps.pad(bg,(size,size),color='white').save(out/name,quality=95,subsampling=0)
                rows.append(f'{p.name}　{pic.width} × {pic.height} → {name}　{size} × {size}')
        (out/'清单.txt').write_text('\n'.join(rows),encoding='utf8')
        out.rename(dest)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--size',type=int, default=1200)
    args=parser.parse_args()
    if not 64<=args.size<=6000:
        parser.error('边长范围 64 至 6000')
    export(args.root,args.size)
