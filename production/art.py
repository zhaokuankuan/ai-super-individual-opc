from base import *
t=start()
def png(i,code,w=720,h=720,name='image',css=''):
    s=max(w,h)
    draw(folder(i)/(name+'.png'),w,h,tile(code,f'width:{s}px;margin-left:{(w-s)/2}px;'+css))

def svg(i,name,w,h,body):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Microsoft YaHei,sans-serif">{body}</svg>'
    write(i,name+'.svg',s)
    t.set_viewport_size({'width':w,'height':h})
    t.set_content('<style>body{margin:0}</style>'+s)
    t.screenshot(path=folder(i)/(name+'.png'),omit_background=True)

png(1,'e1',295,413,'295x413')
for i in (2,3,5,6,7,11,16,19,20):
    png(i,items[i]['art'])
for j in range(2):
    draw(folder(4)/('rabbit.png' if not j else 'bear.png'),600,600,tile('a4',f'width:1200px;margin:-300px 0 0 {-600*j}px'))
cards=''.join(f'<section style="width:330px;text-align:center;font-size:26px"><div style="height:330px;background:#f2e4ca;display:grid;place-items:center">{tile("a8") if j==3 else "＋"}</div><p>0{j}　　月</p></section>' for j in range(1,4))
draw(folder(8)/'growth.png',1200,600,'<h1 style="text-align:center;margin:42px">第一次自己撑伞</h1><main style="display:flex;justify-content:space-evenly">'+cards+'</main>')
svg(9,'night',1080,2400,'''<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#071735"/><stop offset=".76" stop-color="#3368a1"/><stop offset="1" stop-color="#09223c"/></linearGradient></defs><path fill="url(#sky)" d="M0 0H1080V2400H0Z"/><circle cx="700" cy="1610" r="107" fill="#fdf2cb"/><path d="M0 1460L340 1720 513 1680 910 1830 1080 1530V1910H0" fill="#183959"/><path d="M0 1670L560 1880 1080 1740V1910H0" fill="#0c233b"/><path d="M0 1910H1080V2400H0Z" fill="#123452"/>'''+''.join(f'<ellipse cx="{700+j%5*8}" cy="{1930+13*j}" rx="{80-j*1.8}" ry="2.3" fill="#ffe6ad" opacity="{.8-j*.02}"/>' for j in range(34)))
for j,label in enumerate(['收到','稍等','完成','谢谢']):
    svg(10,f' {j+1}'.strip(),480,480,f'''<g stroke="#fff" stroke-width="18" stroke-linejoin="round"><path fill="#f9dfbd" d="M60 290Q10 250 66 190L180 56Q240 -2 300 56L414 190Q490 290 381 322H100Z"/><rect x="164" y="238" width="150" height="94" rx="16" fill="#324734"/></g><g fill="#422a22"><circle cx="167" cy="160" r="11"/><circle cx="313" cy="160" r="11"/><text x="240" y="214" font-size="60" text-anchor="middle">{['◡','○','▽','︶'][j]}</text><text x="240" y="442" font-size="88" font-weight="bold" text-anchor="middle" stroke="white" stroke-width="14" paint-order="stroke">{label}</text><text x="398" y="108" fill="#be5525" font-size="72">{['✓','…','★','♥'][j]}</text></g>''')
roll=''
for j in range(3):
    eyes='' if j==2 else '<circle cx="128" cy="140" r="9"/>'+('<circle cx="201" cy="140" r="9"/>' if j==0 else '')
    roll+=f'<g transform="translate({360*j+15} 25)" fill="#502d22"><path d="M128 178V260H101M205 178V260H235" stroke="#502d22" stroke-width="16" fill="none"/><path d="M25 182Q50 10 165 30Q280 10 305 182Q176 135 25 182" fill="#eda84a" stroke="#502d22" stroke-width="7"/><path d="M100 55L118 164M229 55L209 164" stroke="#502d22" stroke-width="6"/>{eyes}<path d="M80 186H250L296 158" stroke="#bb3b2f" stroke-width="29" fill="none"/><text x="155" y="335" font-size="32" text-anchor="middle">{"正侧背"[j]}面</text></g>'
svg(12,'views',1080,450,roll+'<text x="340" y="430" font-size="24">#EDA84A　#502D22　#BB3B2F</text>')
png(13,'a13',960,1200,'background')
draw(folder(13)/'poster.png',960,1200,tile('a13','width:960px;')+'<aside style="position:absolute;top:800px;background:#173e39;color:#fff9ec;padding:48px 68px;width:960px;height:400px;font-size:42px"><b style="font-size:86px">一块泥的下午</b><p>周六 14:00　·　小院陶艺体验日</p>报名请到店咨询</aside>')
write(13,'layout.txt','960 × 1200 px。标题左上 (68,848)，活动信息 (68,1000)，报名 (68,1104)。')
for mono in (True,False):
    svg(14,'mono' if mono else 'brand',800,440,f'<g fill="none" stroke="{"#111" if mono else "#20483b"}" stroke-width="23" stroke-linejoin="round"><path d="M100 218L240 98L400 219L530 55L700 218"/><path d="M100 250L293 263L400 310L516 263L700 250"/></g><text x="412" y="411" font-size="80" text-anchor="middle" letter-spacing="24">山屿书屋</text>')
png(15,'a15',name='wood')
png(15,'a15',name='cool',css='filter:grayscale(.8) sepia(.12) hue-rotate(160deg)')
for j,title in enumerate(['原色棉布 · 双提手','宽 35 cm × 高 40 cm','敞口设计 · 无拉链','上班带书，回家装菜']):
    draw(folder(17)/f'0{j+1}.png',800,1000,tile('b1',["","transform:scale(.8)","transform:scale(1.4);transform-origin:50% 24%",""][j])+f'<div style="position:relative;background:#143d37;color:#fff;padding:52px;font-size:42px;height:200px">0{j+1}　{title}</div>')
png(18,'b2',name='collection')
for j,(color,c) in enumerate([('#deb395','杏色'),('#bab1cb','薰衣草色'),('#df9599','玫瑰色')]):
    svg(18,f'S0{j+1}',640,640,f'<rect width="640" height="640" fill="#fff9ed"/><rect x="100" y="175" width="440" height="270" rx="20" fill="#eee1d0"/><rect x="100" y="155" width="440" height="270" rx="20" fill="{color}"/><text x="320" y="550" font-size="34" text-anchor="middle">S0{j+1}　{c} · 示意色</text>')
fruit='<circle cx="88" cy="105" r="68" fill="#f79232"/><path fill="#347348" d="M88 42Q93 0 156 9Q141 51 88 42"/><path fill="#fff4ce" d="M43 91Q49 60 79 58Q51 79 43 91"/>'
svg(24,'chest',180,180,fruit)
svg(24,'case',600,1200,''.join(f'<g transform="translate({x} {y})">{fruit}</g>' for x in (30,210,390) for y in range(260,1021,185)))
svg(25,'cup',1600,640,'<g fill="#174b36" text-anchor="middle"><text x="800" y="254" font-size="92">小林，毕业快乐</text><text x="800" y="372" font-size="60">下一站，向阳生长。</text><text id="date" x="800" y="492" font-size="44"></text></g><path d="M200 400Q40 260 150 135Q290 237 200 400M1400 400Q1560 260 1450 135Q1310 237 1400 400" fill="#6e9463"/>')
for j,(title,bottom) in enumerate([('先看桌面','整理前　杂物混放　→　整理后　分区收纳'),('竖起常用笔','笔筒　12 元'),('把文件立起来','文件架　18 元'),('给便签一个家','托盘　9 元'),('收住桌边的线','线夹　6 元'),('留一块空白','12 + 18 + 9 + 6 = 45 元，还剩 5 元')]):
    draw(folder(47)/f'{j+1}.png',900,1200,f'<div style="padding:56px;font-size:60px">0{j+1}　{title}</div>'+tile('b13' if j==4 else 'b16')+f'<div style="padding:30px;text-align:center;font-size:35px">{bottom}</div>')
end()