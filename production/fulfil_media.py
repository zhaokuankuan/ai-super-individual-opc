"""python fulfil_media.py 项目目录 成片.mp4。项目目录含 captions.srt、voice.wav 和按顺序编号的 JPG。"""
import argparse
import re
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path
import imageio_ffmpeg

def seconds(s):
    h, m, sec, ms = map(int, re.split('[:,]', s))
    if m>=60 or sec>=60:
        raise ValueError('字幕时间格式错误')
    return ((h*60+m)*60+sec)*1000+ms

def build(root, output, vertical):
    subs = (root/'captions.srt').read_text(encoding='utf-8-sig').strip()
    blocks = re.split(r'\n\s*\n',subs)
    end = 0
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        lines = []
        for j,block in enumerate(blocks,1):
            parts = block.splitlines()
            if len(parts)<3 or parts[0].strip()!=str(j) or not re.fullmatch(r'\d\d:\d\d:\d\d,\d{3} --> \d\d:\d\d:\d\d,\d{3}',parts[1]):
                raise ValueError(f'第 {j} 条字幕格式不符')
            a,b = map(seconds,parts[1].split(' --> '))
            if a!=end or b-a<100:
                raise ValueError(f'第 {j} 条字幕须连续且至少 0.1 秒')
            end=b
            shutil.copyfile(root/f'{j:02}.jpg',temp/f'{j}.jpg')
            lines.extend([f'file {j}.jpg', f'duration {(b-a)/1000:.3f}'])
        with wave.open(str(root/'voice.wav'),'rb') as audio:
            if abs(1000*audio.getnframes()/audio.getframerate()-end)>100:
                raise ValueError('PCM WAV 时长与字幕相差超过 0.1 秒，请重新对齐')
        (temp/'list.txt').write_text('\n'.join(lines+[lines[-2]]),encoding='ascii')
        (temp/'text.srt').write_text(subs+'\n',encoding='utf8')
        size = '1080:1920' if vertical else '1920:1080'
        vf = f'scale={size}:force_original_aspect_ratio=decrease,pad={size}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=25,format=yuv420p'
        ff=imageio_ffmpeg.get_ffmpeg_exe()
        subprocess.run([ff,'-v','error','-xerror','-f','concat','-i','list.txt','-i',str(root.resolve()/'voice.wav'),
            '-i','text.srt','-map','0:v:0','-map','1:a:0','-map','2:s:0','-vf',vf,'-c:v','libx264','-crf','18',
            '-c:a','aac','-b:a','192k','-c:s','mov_text','-disposition:s:0','default','-movflags','+faststart',
            '-t',str(end/1000),'final.mp4'],cwd=temp,check=True)
        subprocess.run([ff,'-v','error','-xerror','-i',str(temp/'final.mp4'),'-f','null','-'],check=True)
        with output.open('xb') as dest, (temp/'final.mp4').open('rb') as src:
            shutil.copyfileobj(src,dest)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--vertical',action='store_true')
    args=p.parse_args()
    if args.output.suffix.lower()!='.mp4' or args.output.exists():
        p.error('请使用尚不存在的 MP4 输出路径')
    build(args.root,args.output,args.vertical)
