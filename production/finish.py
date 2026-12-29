from base import *
import imageio_ffmpeg
t=start()
for j in range(2):
    draw(folder(4)/('rabbit.png' if not j else 'bear.png'),600,600,'<div style="background:#faedcf;padding:40px"><section style="width:520px;height:520px;overflow:hidden">'+tile('a4',f'width:1040px;margin:-244px 0 0 {-520*j}px')+'</section></div>')
write(8,'album.html',"""<!doctype html><meta charset=utf-8><title>成长三格</title><style>@page{size:A4 landscape;margin:10mm}body{background:#fff7e2;text-align:center;font:22px Microsoft Yahei;color:#294b3c}main{display:flex;gap:2%;justify-content:center}section{width:30%;padding:1%;background:#fff}img{width:100%;aspect-ratio:1;object-fit:contain}input{width:100%}@media print{button,input{display:none}}</style><h1 contenteditable>第一次自己撑伞</h1><main>"""+''.join(f'<section><input type=file accept="image/*" onchange="if(this.files.length)this.nextElementSibling.src=URL.createObjectURL(this.files[0])"><img><p contenteditable>0{j}　月份待填</p></section>' for j in range(1,4))+'</main><button onclick="print()">打印相册 / 保存 PDF</button>')
draw(folder(44)/'comic.png',1240,1480,'<main style="display:grid;grid-template-columns:560px 560px;gap:36px;padding:42px">'+''.join('<section style="background:white">'+f'<div style="width:560px;height:555px;overflow:hidden">'+tile('c8',f'width:{w}px;margin:{y}px 0 0 {x}px')+f'</div><p style="font:28px Microsoft Yahei;padding-left:22px">{s}</p></section>' for w,x,y,s in [(560,0,0,'站台上，雨越下越大。'),(990,-30,-110,'“往里站一点？”'),(1160,-550,-170,'她笑了笑，往伞下挪了半步。'),(560,0,0,'“明天也一起走吗？”')])+'</main>')
end()
with tempfile.TemporaryDirectory() as tmp:
    lines=(folder(45)/'copy.txt').read_text(encoding='utf8').split('\n\n')[1:6]
    import re
    src=Path(tmp)/'lines.json'
    src.write_text(json.dumps([re.sub('〔.*?〕','',s.split('　',1)[1]) for s in lines]))
    subprocess.run(['powershell','-NoProfile','-Command',"""Add-Type -AssemblyName System.Speech;$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;$s.SelectVoice('Microsoft Huihui Desktop');$s.SetOutputToWaveFile((Join-Path (Get-Location) 'story.wav'));$i=0;foreach($v in (Get-Content lines.json -Raw|ConvertFrom-Json)){$s.Rate=if($i%2){1}else{-1};$s.Speak($v);$i++};$s.Dispose()"""],cwd=tmp,check=True)
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-i',str(Path(tmp)/'story.wav'),str(folder(45)/'reading.mp3')],check=True)
