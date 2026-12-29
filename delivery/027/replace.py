"""python replace.py 图片目录 新文件.mp4。按每段字幕提供 01.jpg、02.jpg 等，保留配音。"""
import sys, subprocess, tempfile, re
from pathlib import Path
import imageio_ffmpeg
base=Path(__file__).resolve().parent
ff=imageio_ffmpeg.get_ffmpeg_exe()
target=Path(sys.argv[2]).resolve()
if target.exists():raise SystemExit('请使用新文件名')
def secs(s):
    h,m,s=map(int,s.split(':'))
    return 3600*h+60*m+s
ranges=re.findall(r'(\d\d:\d\d:\d\d),000 --> (\d\d:\d\d:\d\d),000',(base/'captions.srt').read_text(encoding='utf8'))
paths=[Path(sys.argv[1])/f'{j:02}.jpg' for j in range(1,len(ranges)+1)]
for p in paths:
    if not p.is_file():raise SystemExit(f'缺少图片 {p}')
with tempfile.TemporaryDirectory() as temp:
    files=[]
    for j,(p,(a,b)) in enumerate(zip(paths,ranges)):
        (Path(temp)/f'{j}.jpg').write_bytes(p.read_bytes())
        files.extend([f'file {j}.jpg',f'duration {secs(b)-secs(a)}'])
    listing=Path(temp)/'list.txt'
    listing.write_text('\n'.join(files+[files[-2]]))
    scale='scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=12,format=yuv420p'
    subprocess.run([ff,'-loglevel','error','-n','-f','concat','-i',str(listing),'-i',str(base/'story.mp4'),'-map','0:v','-map','1:a','-vf',scale,'-c:v','libx264','-c:a','copy','-t',str(secs(ranges[-1][1])),str(target)],check=True)
