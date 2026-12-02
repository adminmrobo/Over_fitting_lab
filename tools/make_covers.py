#!/usr/bin/env python3
"""make_covers.py — 임시 픽셀아트 표지(400×225 격자를 4배 확대) + 정식 캐릭터 그림 합성. 생성 도구로 받은 고해상도 표지로 바꿀 때까지 쓴다.
python3 tools/make_covers.py   →  assets/img/cover_*.webp·png, og_*.webp, thumb_*.webp
생성 도구로 받은 고해상도 표지가 생기면 같은 이름으로 바꿔 넣으면 된다(docs/IMG_PROMPTS.md)."""
from PIL import Image, ImageDraw, ImageFont
import math, random, os
W,H,S=400,225,4
OUT='assets/img'
CH='assets/chars'
SKY=(170,214,255);SKY2=(205,232,255);GRASS=(108,190,92);GRASS2=(94,172,80);DIRT=(196,150,98)
FONT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',9) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf') else ImageFont.load_default()
INK=(31,26,46);WHITE=(255,255,255);PURPLE=(123,79,214);RED=(224,83,61);BLUE=(61,123,217);GREEN=(34,164,93);AMBER=(217,138,28);PINK=(217,86,143)
def base(kind='field'):
    im=Image.new('RGB',(W,H),SKY);d=ImageDraw.Draw(im);d.fontmode='1'
    for y in range(0,70):
        c=tuple(int(SKY[i]+(SKY2[i]-SKY[i])*y/70) for i in range(3));d.line([(0,y),(W,y)],fill=c)
    if kind=='room':
        d.rectangle([0,0,W,150],fill=(236,232,246));d.rectangle([0,150,W,H],fill=(206,190,166))
        for x in range(0,W,20):d.line([(x,150),(x,H)],fill=(190,172,148))
        return im,d
    # 구름
    r=random.Random(3)
    for _ in range(5):
        cx,cy=r.randint(10,390),r.randint(8,45)
        for dx,dy,rr in [(0,0,8),(9,2,7),(-9,3,6),(4,-4,6)]:d.ellipse([cx+dx-rr,cy+dy-rr//2,cx+dx+rr,cy+dy+rr//2],fill=WHITE)
    d.rectangle([0,70,W,H],fill=GRASS)
    for y in range(72,H,6):
        for x in range((y//6)%2*6,W,12):d.rectangle([x,y,x+5,y+2],fill=GRASS2)
    # 울타리
    for x in range(0,W,10):d.rectangle([x,62,x+3,74],fill=(150,98,56));
    d.rectangle([0,64,W,66],fill=(178,118,66));d.rectangle([0,70,W,72],fill=(178,118,66))
    return im,d
def board(d,x0,y0,x1,y1,title=''):
    d.rectangle([x0-3,y0-3,x1+3,y1+3],fill=(120,84,52));d.rectangle([x0,y0,x1,y1],fill=(250,250,252),outline=INK)
    if title:
        d.text((x0+4,y0+1),title,fill=INK,font=FONT)
def axes(d,x0,y0,x1,y1):
    d.line([(x0,y1),(x1,y1)],fill=INK);d.line([(x0,y0),(x0,y1)],fill=INK)
def dots(d,pts,c=BLUE,r=2):
    for x,y in pts:d.rectangle([x-r,y-r,x+r,y+r],fill=c,outline=INK)
def star(d,x,y,c=GREEN):
    pts=[]
    for i in range(10):
        rr=6 if i%2==0 else 3;a=-math.pi/2+i*math.pi/5;pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    d.polygon(pts,fill=c,outline=INK)
def scatter_line(d,x0,y0,x1,y1,seed=1,res=True,curve=None):
    r=random.Random(seed);axes(d,x0+6,y0+12,x1-4,y1-6);pts=[]
    for i in range(14):
        t=i/13;x=x0+12+t*(x1-x0-24);base=(curve(t) if curve else t)
        y=y1-12-base*(y1-y0-30)+r.uniform(-8,8);pts.append((x,y))
    if curve:
        prev=None
        for i in range(41):
            t=i/40;x=x0+12+t*(x1-x0-24);y=y1-12-curve(t)*(y1-y0-30)
            if prev:d.line([prev,(x,y)],fill=PURPLE,width=2)
            prev=(x,y)
    else:d.line([(x0+12,y1-12),(x1-12,y1-12-(y1-y0-30))],fill=PURPLE,width=2)
    if res:
        for x,y in pts:
            t=(x-x0-12)/(x1-x0-24);ly=y1-12-(curve(t) if curve else t)*(y1-y0-30);d.line([(x,y),(x,ly)],fill=RED)
    dots(d,pts)
def char(name,size):
    im=Image.open(f'{CH}/{name}.webp').convert('RGBA');px=im.load();w,h=im.size
    from collections import deque
    bgc=px[0,0][:3]
    seen=set();q=deque([(x,y) for x in range(w) for y in (0,h-1)]+[(x,y) for y in range(h) for x in (0,w-1)])
    while q:
        x,y=q.popleft()
        if (x,y) in seen or not(0<=x<w and 0<=y<h):continue
        seen.add((x,y));r,g,b,a=px[x,y]
        if abs(r-bgc[0])+abs(g-bgc[1])+abs(b-bgc[2])<36 and a>0:
            px[x,y]=(0,0,0,0);q.extend([(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
    return im.resize((size,size),Image.LANCZOS)
def finish(im,name,chars):
    big=im.resize((W*S,H*S),Image.NEAREST).convert('RGBA')
    for nm,x,y,sz in chars:
        c=char(nm,sz);sh=Image.new('RGBA',c.size,(0,0,0,0));big.alpha_composite(c,(x,y))
    big=big.convert('RGB')
    big.save(f'{OUT}/cover_{name}.webp','WEBP',quality=82,method=6)
    big.resize((800,450),Image.LANCZOS).save(f'{OUT}/cover_{name}.png',optimize=True)
    big.resize((1200,675),Image.LANCZOS).crop((0,22,1200,652)).save(f'{OUT}/og_{name}.webp','WEBP',quality=80)
    big.crop((0,180,1600,880)).resize((960,420),Image.LANCZOS).save(f'{OUT}/thumb_{name}.webp','WEBP',quality=80)
    print(name,os.path.getsize(f'{OUT}/cover_{name}.webp')//1024,'KB')

EVAL=[('robo_firm',560,610,200),('x1_think',770,640,170),('x2_think',940,640,170),('x3_think',1110,640,170)]
def desk(d):
    d.rectangle([130,150,300,162],fill=(150,110,70),outline=INK);d.rectangle([136,162,142,190],fill=(120,84,52));d.rectangle([288,162,294,190],fill=(120,84,52))
def curve_board(d,x0,y0,x1,y1,title,wig=0.0,seed=3):
    board(d,x0,y0,x1,y1,title);axes(d,x0+8,y0+12,x1-6,y1-6);r=random.Random(seed);pts=[]
    f=lambda t:0.25+1.6*t-1.7*t*t
    for i in range(16):
        t=i/15;x=x0+12+t*(x1-x0-24);y=y1-12-(f(t)*0.8+0.05)*(y1-y0-30)+r.uniform(-7,7);pts.append((x,y))
    prev=None
    for i in range(81):
        t=i/80;x=x0+12+t*(x1-x0-24);y=y1-12-(f(t)*0.8+0.05)*(y1-y0-30)+wig*9*math.sin(23*t)*(1+3*abs(t-0.5))
        if prev:d.line([prev,(x,y)],fill=PURPLE,width=2)
        prev=(x,y)
    dots(d,pts)
def cover(name):
    im,d=base('room')
    if name=='index':
        board(d,110,8,290,92,'TRAIN vs VALIDATION');axes(d,118,20,282,86)
        prev=None;prev2=None
        for i in range(41):
            t=i/40;x=120+t*160;e1=0.85*math.exp(-3*t)+0.05;e2=0.85*math.exp(-3*t)+0.15+1.6*max(0,t-0.4)**2
            y1=84-e1*60;y2=84-e2*60
            if prev:d.line([prev,(x,y1)],fill=BLUE,width=2);d.line([prev2,(x,y2)],fill=RED,width=2)
            prev=(x,y1);prev2=(x,y2)
        d.rectangle([20,100,380,112],fill=(196,150,98),outline=INK)
        chars=[('sia_spark',90,170,200),('moa_spark',290,170,200),('haru_spark',1110,170,200)]+EVAL+[('doc_smile',30,560,220),('fly_point',1330,560,220)]
    elif name=='part1':
        curve_board(d,100,8,300,112,'degree 12: train MSE 2.615',wig=1.0)
        chars=[('sia_spark',30,330,240),('doc_think',1340,280,210),('fly_think',1340,560,210)]+EVAL
    elif name=='part2':
        board(d,96,8,304,96,'60 settings x test score')
        for j in range(5):
            for i in range(12):d.rectangle([104+i*16,22+j*13,116+i*16,31+j*13],fill=[(220,230,250),(250,235,210),(235,250,235)][(i+j)%3],outline=INK)
        d.rectangle([310,100,370,140],fill=(250,240,210),outline=INK);d.polygon([(310,100),(340,122),(370,100)],fill=(240,220,180),outline=INK)
        d.rectangle([336,118,344,126],fill=RED,outline=INK)
        chars=[('moa_spark',40,330,240),('doc_smile',1340,280,210),('fly_smile',1340,560,210)]+EVAL
    elif name=='part3':
        board(d,96,8,304,112,'5-fold cross-validation')
        for k in range(5):
            for i in range(5):d.rectangle([110+i*36,22+k*17,140+i*36,34+k*17],fill=(255,240,180) if i==k else (210,225,250),outline=INK)
        for (x,y) in [(320,120),(345,132)]:
            d.rectangle([x,y,x+16,y+16],fill=WHITE,outline=INK);d.rectangle([x+6,y+6,x+9,y+9],fill=INK)
        chars=[('haru_spark',40,330,240),('doc_smile',1340,280,210),('fly_point',1340,560,210)]+EVAL
    elif name=='practice':
        for i,(t,c) in enumerate([('SCHOOL',BLUE),('BAKERY',AMBER),('WALK',GREEN)]):
            x0=40+i*112;d.rectangle([x0,16,x0+100,96],fill=(30,30,50),outline=INK);d.rectangle([x0+4,20,x0+96,92],fill=(18,40,60))
            d.text((x0+8,22),t,fill=c,font=FONT)
            for k in range(8):d.point((x0+12+k*10,80-k*6-(k%2)*5),fill=WHITE)
            d.line([(x0+10,82),(x0+90,36)],fill=c)
        d.rectangle([120,120,280,150],fill=(90,90,110),outline=INK)
        for k in range(6):d.ellipse([130+k*24,128,142+k*24,140],fill=[RED,GREEN,BLUE,AMBER,PINK,WHITE][k],outline=INK)
        chars=[('doc_smile',520,560,210),('fly_point',760,560,210),('sia_smile',40,600,180),('moa_smile',220,620,170),('haru_smile',1010,620,170),('robo_firm',1200,560,200),('x1_smile',1390,640,150)]
    finish(im,name,chars)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    for n in ['index','part1','part2','part3','practice']:cover(n)
