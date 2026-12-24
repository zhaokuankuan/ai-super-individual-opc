"""用法：python 093.py 练习目录。需 Pillow，图片命名为 SKU01-front.jpg 等。"""
from pathlib import Path
import sys
from PIL import Image,ImageOps
root=Path(sys.argv[1]).resolve(strict=True)
pairs=[f'SKU0{i}-{side}.jpg' for i in (1,2) for side in ('front','back')]
missing=[k for k in pairs if not (root/k).is_file() or (root/k).is_symlink()]
if missing:raise SystemExit('缺少样本 '+','.join(missing))
target=root/'processed'
target.mkdir()
for name in pairs:
 with Image.open(root/name) as im:
  pic=ImageOps.exif_transpose(im).convert('RGB')
  ImageOps.pad(pic,(1200,1200),color='white').save(target/name,quality=92)
(target/'清单.txt').write_text('\n'.join(pairs),encoding='utf8')
