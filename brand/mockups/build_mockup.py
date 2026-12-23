
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from pathlib import Path
L=Path(__file__).resolve().parent.parent
OUT=L/"mockups"; OUT.mkdir(exist_ok=True)
W,H=1600,1410
def font(name,size):
    p=Path(r"C:\Windows\Fonts")/name
    if p.exists(): return ImageFont.truetype(str(p),size)
    return ImageFont.load_default()
def sfont(size,weight="semibold"):
    return font({"regular":"segoeui.ttf","semibold":"seguisb.ttf","bold":"segoeuib.ttf","light":"segoeuil.ttf","black":"seguibl.ttf"}[weight],size)
def vgrad(w,h,top,bot):
    im=Image.new("RGB",(w,h)); px=im.load()
    for y in range(h):
        t=y/max(1,h-1); c=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3))
        for x in range(w): px[x,y]=c
    return im
def glow(canvas, cx, cy, rx, ry, color, strength=70):
    g=Image.new("RGBA",canvas.size,(0,0,0,0)); gd=ImageDraw.Draw(g)
    for i in range(18,0,-1):
        f=i/18; a=int(strength*(1-f)**1.8)
        gd.ellipse([cx-rx*f,cy-ry*f,cx+rx*f,cy+ry*f],fill=color+(a,))
    canvas.alpha_composite(g.filter(ImageFilter.GaussianBlur(28)))
def spaced(draw,xy,text,ft,fill,spacing=3):
    x,y=xy
    for ch in text:
        draw.text((x,y),ch,font=ft,fill=fill); x+=draw.textlength(ch,font=ft)+spacing
    return x
wm=Image.open(L/"AIII_logo_transparent.png").convert("RGBA")
det=Image.open(L/"Sherlock_transparent.png").convert("RGBA")
da=np.array(det)[:,:,3]; ys,xs=np.where(da>8); det=det.crop((int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1))
wa=np.array(wm)[:,:,3]; rows=(wa>8).sum(axis=1); groups=[]; inr=False
for y,v in enumerate(rows):
    if v>0 and not inr: st=y; inr=True
    if v==0 and inr: groups.append((st,y-1)); inr=False
if inr: groups.append((st,len(rows)-1))
g0=groups[0]; cols=(wa[g0[0]:g0[1]+1]>8).sum(axis=0); xs0=np.where(cols>0)[0]
mark=wm.crop((int(xs0.min()),g0[0],int(xs0.max())+1,g0[1]+1))
canvas=vgrad(W,H,(4,8,13),(9,19,31)).convert("RGBA")
glow(canvas, 800, -100, 700, 320, (24,74,110), 90)
glow(canvas, 1210, 420, 520, 420, (20,80,120), 110)
d=ImageDraw.Draw(canvas)
spaced(d,(60,42),"AIII  ·  BRAND MOCKUP",sfont(17,"semibold"),(143,196,224),3)
d.text((1540,42),"Clément's transparent logo assets · 23 December 2026",font=sfont(16,"regular"),fill=(132,160,180),anchor="ra")
bx,by,bw,bh=60,92,1480,704
win=Image.new("RGBA",(bw,bh),(0,0,0,0)); wd=ImageDraw.Draw(win)
wd.rounded_rectangle([0,0,bw-1,bh-1],radius=20,fill=(8,15,24,255),outline=(70,100,125,90),width=1)
wd.rounded_rectangle([0,0,bw-1,46],radius=20,fill=(12,20,30,255)); wd.rectangle([0,26,bw-1,46],fill=(12,20,30,255)); wd.line([0,46,bw-1,46],fill=(40,62,82,120))
for i,c in enumerate([(255,95,87),(254,188,46),(40,200,64)]): wd.ellipse([22+i*22,17,34+i*22,29],fill=c)
wd.rounded_rectangle([bw//2-230,11,bw//2+230,35],radius=12,fill=(7,13,21,255),outline=(54,80,100,100))
d2=ImageDraw.Draw(win); d2.text((bw//2,23),"aiii.bongola-apps.xyz / creation",font=sfont(13,"regular"),fill=(150,180,200),anchor="mm")
page=Image.new("RGBA",(bw,bh-46),(0,0,0,0))
page.alpha_composite(vgrad(bw,bh-46,(8,17,28),(6,11,18)).convert("RGBA"))
glow(page, int(bw*0.76), 330, 430, 360, (22,92,134), 130)
glow(page, int(bw*0.1), 560, 320, 260, (14,42,66), 90)
pg=ImageDraw.Draw(page)
pg.ellipse([48,24,84,60],outline=(120,200,240,180),width=1)
pg.text((60,42),"AIII",font=sfont(14,"bold"),fill=(210,240,255),anchor="mm")
nav=["Now","Creation record","GitHub"]; ft=sfont(15,"regular"); gap=40
tw_total=sum(pg.textlength(t,font=ft) for t in nav)+gap*(len(nav)-1); nx0=bw-48-tw_total
for t in nav:
    pg.text((nx0,42),t,font=ft,fill=(176,205,222)); nx0+=pg.textlength(t,font=ft)+gap
pg.line([48,80,bw-48,80],fill=(70,110,135,80))
wmt=wm.copy(); tw=560; wmt=wmt.resize((tw,int(wmt.height*tw/wmt.width)),Image.LANCZOS)
page.alpha_composite(wmt,(86,150)); pg=ImageDraw.Draw(page)
pg.text((96,150+wmt.height+26),"The AI leads the investigation.",font=sfont(30,"semibold"),fill=(233,243,250))
pg.text((96,150+wmt.height+68),"Competing hypotheses. Evidence for and against.",font=sfont(20,"regular"),fill=(158,187,205))
pg.text((96,150+wmt.height+96),"Questions. Contradictions. A narrative report — validated by a human.",font=sfont(20,"regular"),fill=(158,187,205))
cx=96; cy=150+wmt.height+152
for label,w in [("Read the creation record",246),("GitHub →",112)]:
    primary=label.startswith("Read")
    pg.rounded_rectangle([cx,cy,cx+w,cy+44],radius=10,fill=(30,114,157,255) if primary else (12,24,36,255),outline=None if primary else (90,150,180,180),width=1)
    pg.text((cx+w//2,cy+22),label,font=sfont(15,"semibold"),fill=(240,250,255),anchor="mm"); cx+=w+14
pg.text((98,cy+72),"Created 23 December 2026 · Kinshasa, Democratic Republic of the Congo",font=sfont(14,"regular"),fill=(120,152,172))
detm=det.transpose(Image.FLIP_LEFT_RIGHT); dw=470; detm=detm.resize((dw,int(detm.height*dw/detm.width)),Image.LANCZOS)
sh=Image.new("RGBA",page.size,(0,0,0,0)); sh.paste((120,210,255,70),(bw-96-dw+10,88),detm.getchannel("A")); sh=sh.filter(ImageFilter.GaussianBlur(10)); page.alpha_composite(sh)
page.alpha_composite(detm,(bw-86-dw,78))
win.alpha_composite(page,(0,46)); canvas.alpha_composite(win,(bx,by))
y0=836
ic=Image.new("RGBA",(300,300),(0,0,0,0)); base=vgrad(300,300,(15,35,54),(5,10,17)).convert("RGBA"); mask=Image.new("L",(300,300),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,299,299],radius=68,fill=255); ic.paste(base,(0,0),mask)
gd=ImageDraw.Draw(ic); gd.ellipse([70,216,230,270],fill=(20,85,125,70))
dd=det.resize((176,int(det.height*176/det.width)),Image.LANCZOS); ic.alpha_composite(dd,(62,24))
mk=mark.resize((86,int(mark.height*86/mark.width)),Image.LANCZOS); ic.alpha_composite(mk,(107,232))
canvas.alpha_composite(ic,(100,y0+10)); d=ImageDraw.Draw(canvas)
d.text((100,y0+326),"APP ICON",font=sfont(14,"semibold"),fill=(143,196,224))
spaced(d,(100,y0+348),"detective + AIII mark",sfont(14,"regular"),(122,150,170),0)
ph=Image.new("RGBA",(250,480),(0,0,0,0)); pd=ImageDraw.Draw(ph); pd.rounded_rectangle([0,0,249,479],radius=34,fill=(6,12,20,255),outline=(80,110,130,140),width=2)
scr=Image.new("RGBA",(230,460),(0,0,0,0)); scr.alpha_composite(vgrad(230,460,(9,22,36),(4,8,14)).convert("RGBA")); glow(scr,115,210,190,220,(18,82,120),120)
wm2=wm.resize((188,int(wm.height*188/wm.width)),Image.LANCZOS); scr.alpha_composite(wm2,(21,138))
dd2=det.transpose(Image.FLIP_LEFT_RIGHT); dd2=dd2.resize((166,int(dd2.height*166/dd2.width)),Image.LANCZOS); scr.alpha_composite(dd2,(32,236))
sd=ImageDraw.Draw(scr); sd.text((115,441),"Created 23 December 2026",font=sfont(11,"regular"),fill=(130,165,185),anchor="mm")
ph.alpha_composite(scr,(10,10)); canvas.alpha_composite(ph,(462,y0+10))
d.text((462,y0+500),"MOBILE SPLASH",font=sfont(14,"semibold"),fill=(143,196,224))
nx=780; d.text((nx,y0+8),"THE ASSETS",font=sfont(14,"semibold"),fill=(143,196,224))
spaced(d,(nx,y0+34),"CLÉMENT'S TRANSPARENT PNGs",sfont(12,"semibold"),(100,130,150),1.5)
notes=[("Wordmark","AIII_logo_transparent.png · 943×308 · RGBA"),("Detective line art","Sherlock_transparent.png · 768×768 · RGBA"),("Dark variant","AIII_logo_blck-bckgrd.png · 943×308"),("Mockups","desktop hero · app icon · mobile splash")]
for i,(a,b) in enumerate(notes):
    yy=y0+64+i*34; d.text((nx,yy),a,font=sfont(15,"semibold"),fill=(214,230,240)); d.text((nx+168,yy+1),b,font=sfont(14,"regular"),fill=(150,178,196))
py0=y0+64+len(notes)*34+18
spaced(d,(nx,py0),"PALETTE",sfont(12,"semibold"),(100,130,150),1.5)
cols=[((6,11,18),"#060B12"),((13,27,44),"#0D1B2C"),((30,114,157),"#1E729D"),((143,196,224),"#8FC4E0"),((255,255,255),"#FFFFFF")]
x=nx
for c,l in cols:
    d.rounded_rectangle([x,py0+28,x+34,py0+62],radius=7,fill=c,outline=(90,120,140,150)); d.text((x,py0+68),l,font=sfont(12,"regular"),fill=(140,168,186)); x+=84
for i,line in enumerate(["Mockup backgrounds & layout generated here;","the AIII wordmark and detective illustration are","Clément's transparent PNGs, used as supplied."]):
    d.text((nx,py0+124+i*22),line,font=sfont(14,"regular"),fill=(140,168,186))
d.line([60,1366,W-60,1366],fill=(60,90,110,90))
d.text((60,1372),"AIII — Artificial Integrated Investigative Intelligence",font=sfont(15,"semibold"),fill=(190,215,230))
d.text((W-60,1372),"Working identity · 23 December 2026",font=sfont(14,"regular"),fill=(120,150,170),anchor="ra")
out=OUT/"AIII-brand-mockup-1600x1410.png"; canvas.convert("RGB").save(out,optimize=True); print("saved",out,out.stat().st_size)
