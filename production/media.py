from base import *
import imageio_ffmpeg, wave
ff=imageio_ffmpeg.get_ffmpeg_exe()
scripts={
21:'4 随身带一把伞|5 三折收起，扣好束带|4 放回包里，腾出双手|2 收纳长 24 厘米',
26:'2 相册翻到这页|3 那一年，我们站得很近|1 动态演绎',
27:'6 小禾，愿你一路有风|6 愿你抬头有云|5 新一岁，慢慢走|3 生日快乐，朋友们敬上',
28:'8 相识那天，雨把两个人留在了同一个屋檐下。|10 后来我们一起旅行，学着把脚步放得一样慢。|9 再后来，有人问，下一程也一起走吗？|3 我们愿意。',
29:'3 这是我的新家。|5 好像少了一间。|4 院子倒挺大。',
30:'6 数字人演示。今天看这把木柄伞。|8 握住伞柄，沿着木纹看一圈。用完晾干，再把伞面收好。|6 雨天出门，记得在门口把它带上。',
31:'8 桌上三根线，先分清各自连接的设备。|12 把理线夹放在手边，留出伸手能拉到的长度，再把三根线逐一按入槽位。|10 取出中间一根，再放回去。看一看，两边的线有没有跟着跑。',
32:'15 第一站，设计。画面一直铺到纸边，裁切时就要多留一点。设计师怎样检查出血线？|15 第二站，打样。把样张并排放在同一束光下。哪一种颜色，最值得单独再看一遍？|15 第三站，装订。翻开跨页图，看看中缝有没有藏住重要细节。装订师怎样检查书脊？',
33:'4 走进街角面包店。|6 听，盐面包出炉了。|6 掰开看看里面的气孔。|4 到店路线请先向店主确认。',
35:'4 把纸对折。|4 沿折痕缝合。',
36:'3 土豆戴着厨师帽进门。|3 主厨问，先削个皮？|3 土豆喊，我是来做饭的！|3 门牌上写着，蔬菜试吃。',
37:'7 午夜十二点，店里的钟全停了。|7 只有门外的黄铜信箱，叮当响了一声。|8 修钟人摘下围巾。邮戳上的日期，竟然是明天。|8 他掏出怀表，把分针往回拨了一格。|8 窗外的街灯，一盏接一盏熄灭了。|7 那封还没拆开的信，在桌上敲了三下。',
38:'10 守桥人只有一盏灯。灯亮，迷路的人就能找到岸。灯灭，桥便消失。|10 桥下传来呼救。他点亮灯，放进拴着绳子的木盆，顺水推了出去。|12 落水人攀着盆沿上了岸。最后一滴灯油烧尽，桥沉入雾里。守桥人拉回木盆，划水回家。',
39:'10 这是一个虚构的故事。我在桥头卖茶。每天清晨，石狮子脚边都有两行湿漉漉的爪印。|10 起先我以为是野猫。直到有一夜雨水漫上了桥面，我听见一声很重的叹息。|10 我提灯追出去，桥头只剩一块空石座。路那头，有个迷路的孩子正在哭。|10 泥地上，一串脚印绕过了水沟，一直通向高坡。孩子踩着脚印，走到了灯光下。|10 天快亮时，雨停了。石狮又坐在老地方。我打来一盆清水，替它擦掉脚边的泥。|10 第二天我开门，茶摊前又多了两行爪印。这一次，它们在我的茶碗旁停了很久。',
41:'5 球没变大，影子怎么长大了？|8 固定手电和白墙。把球放在中间，描出影子的边界。|8 手电和墙都别动。把球移近手电，再描一次。|9 比较两圈最宽的地方。光从一点向外散开，球越靠近光源，影子越大。',
42:'6 小刺猬找不到枕头了。它翻了翻树叶。|6 月亮轻轻，风也轻轻。|7 它走到草丛边，用鼻尖碰了碰露珠。|7 月亮轻轻，风也轻轻。|8 它低头一看，软软的枕头，一直抱在怀里。|10 月亮轻轻，风也轻轻。小刺猬，睡着了。'}
codes={27:['b8','a9','a6','b9'],28:['b10','b8','a7','a7'],33:['b15']*4,26:['e2']*3,35:['b14']*2}
def timestamp(s):
    return f'00:{s//60:02}:{s%60:02},000'
def media(i,tmp):
    rows=[(int(r.split(' ',1)[0]),r.split(' ',1)[1]) for r in scripts[i].split('|')]
    tall=i in (21,29,33,36)
    w,h=(720,1280) if tall else (1280,720)
    size=720
    lines=[]; subs=[]; elapsed=0; chunks=[]
    for j,(seconds,words) in enumerate(rows):
        code=codes[i][j] if i in codes else items[i]['art']
        src=tmp/f'{i}-{j}.png'
        visual=tile(code,'width:720px;flex:none;')
        if i==35:
            visual=f'<div style="width:720px;height:720px;background:#ead8bb;padding:140px 50px"><svg viewBox="0 0 620 440"><path d="M40 40H580V400H40Z" fill="ivory"/><path d="M310 40V400" stroke="#b66539" stroke-dasharray="15 8" stroke-width="8"/><text x="310" y="242" text-anchor="middle" font-size="34" fill="#183e36">{"Fold the paper" if j==0 else "Sew along the fold"}</text></svg></div>'
        if i==41:
            x=[260,390,220,220][j]
            radius=42*560/(x-80)
            visual=f'<svg width="720" height="720" style="flex:none;background:#112e38"><path d="M80 360L640 45V675Z" fill="#ffd38b"/><path d="M80 360L640 {360-radius}V{360+radius}Z" fill="#614638"/><circle cx="{x}" cy="360" r="42" fill="#da6740"/><path d="M640 50V670" stroke="white" stroke-width="12"/><path d="M640 {360-radius}V{360+radius}" stroke="#1f1e29" stroke-width="15"/></svg>'
        title=items[i]['parts'][0]
        body=f'<main style="display:flex;flex-direction:{"column" if tall else "row"}">{visual}<section style="padding:54px;flex:1"><div style="font-size:22px;color:#ad5326">{"动态演绎 · " if i==26 else ""}{title}　/　{j+1:02}</div><div style="font-size:42px;line-height:1.55;margin-top:46px">{words}</div></section></main><div style="height:10px;background:#b35d34;position:absolute;bottom:0;width:{100*(j+1)/len(rows)}%"></div>'
        draw(src,w,h,body)
        lines.extend([f"file '{src.name}'",f'duration {seconds}'])
        subs.append(f'{j+1}\n{timestamp(elapsed)} --> {timestamp(elapsed+seconds)}\n{words}')
        elapsed+=seconds
        with wave.open(str(tmp/f'{i}-{j}.wav')) as wav:
            raw=wav.readframes(wav.getnframes())
            assert wav.getnchannels()==1 and wav.getsampwidth()==2
            rate=wav.getframerate()
        count=rate*seconds*2
        if len(raw)>count:
            raw=subprocess.check_output([ff,'-loglevel','error','-i',str(tmp/f'{i}-{j}.wav'),'-af',f'atempo={len(raw)/count*1.08}','-f','s16le','-'])
        assert len(raw)<=count
        chunks.append(raw.ljust(count,b'\0'))
    audio=tmp/'voice.wav'
    with wave.open(str(audio),'wb') as wav:
        wav.setparams((1,2,rate,0,'NONE','NONE'))
        wav.writeframes(b''.join(chunks))
    if i in [35,39,42]:
        shutil.copyfile(audio,folder(i)/'voice.wav')
    write(i,'captions.srt','\n\n'.join(subs))
    (tmp/'files.txt').write_text('\n'.join(lines+[lines[-2]]))
    target=folder(i)/'story.mp4'
    subprocess.run([ff,'-loglevel','error','-y','-f','concat','-i',str(tmp/'files.txt'),'-i',str(audio),'-vf','fps=12,format=yuv420p','-c:v','libx264','-preset','veryfast','-threads','4','-c:a','aac','-movflags','+faststart','-t',str(elapsed),str(target)],check=True)
    subprocess.run([ff,'-v','error','-xerror','-i',str(target),'-f','null','-'],check=True)
    print(i,elapsed,flush=True)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        tmp=Path(d)
        jobs=[dict(file=str(tmp/f'{i}-{j}.wav'),words=r.split(' ',1)[1]) for i,s in scripts.items() for j,r in enumerate(s.split('|'))]
        (tmp/'jobs.json').write_text(json.dumps(jobs))
        subprocess.run(['powershell','-NoProfile','-Command',"""Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.SelectVoice('Microsoft Huihui Desktop'); $s.Rate=1; foreach($j in (Get-Content jobs.json -Raw | ConvertFrom-Json)){$s.SetOutputToWaveFile($j.file);$s.Speak($j.words);$s.SetOutputToNull()};$s.Dispose()"""],cwd=d,check=True)
        start()
        for i in scripts: media(i,tmp)
        end()