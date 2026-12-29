"""先按原片修改下方三段秒数。python -m pip install imageio-ffmpeg；python render.py 原片.mp4 新片.mp4"""
import subprocess,sys,imageio_ffmpeg
segments=[(8,16),(50,72),(150,160)]
filters=[]
inputs=''
for j,(start,end) in enumerate(segments):
    filters.append(f'[0:v]trim={start}:{end},setpts=PTS-STARTPTS[v{j}]')
    filters.append(f'[0:a]atrim={start}:{end},asetpts=PTS-STARTPTS[a{j}]')
    inputs+=f'[v{j}][a{j}]'
filters.append(inputs+f'concat=n={len(segments)}:v=1:a=1[v][a]')
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-n','-i',sys.argv[1],'-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-c:a','aac',sys.argv[2]],check=True)
