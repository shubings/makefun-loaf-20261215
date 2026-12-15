"""Regenerate entry.png (needs Pillow; the grader only runs main.py, stdlib only)."""
from PIL import Image, ImageDraw, ImageFont
import math, random
S=2; W=1024*S
img=Image.new('RGB',(W,W),(246,214,170)); d=ImageDraw.Draw(img,'RGBA')
def sc(v): return v*S
def box(a): return [sc(x) for x in a]
# wall gradient
for y in range(1024):
    t=y/1024; c=(int(252-40*t),int(224-55*t),int(180-60*t)); d.line([(0,sc(y)),(W,sc(y))],fill=c,width=S)
# window left with morning light
d.rounded_rectangle(box([70,90,360,430]),radius=sc(28),fill=(255,240,200),outline=(150,95,55),width=sc(10))
d.rectangle(box([205,90,222,430]),fill=(150,95,55)); d.rectangle(box([70,250,360,267]),fill=(150,95,55))
d.ellipse(box([105,125,190,210]),fill=(255,205,90))
for (x,y) in [(270,150),(310,200),(250,330),(320,360)]: d.ellipse(box([x,y,x+38,y+24]),fill=(255,255,255,200))
# shelves right
for yy in (150,285):
    d.rounded_rectangle(box([690,yy+95,970,yy+112]),radius=sc(8),fill=(150,95,55))
for i,(x,c) in enumerate([(720,(210,90,70)),(790,(90,150,140)),(865,(235,180,80))]):
    d.rounded_rectangle(box([x,165,x+55,245]),radius=sc(12),fill=c); d.rectangle(box([x+8,150,x+47,168]),fill=(120,75,45))
for i,x in enumerate([725,800,875]):
    d.rounded_rectangle(box([x,310,x+52,380]),radius=sc(10),fill=[(245,235,210),(190,215,200),(250,205,190)][i],outline=(150,110,80),width=sc(3))
# hanging lamp
d.line([sc(512),0,sc(512),sc(70)],fill=(90,60,40),width=sc(6))
d.polygon([(sc(440),sc(140)),(sc(584),sc(140)),(sc(540),sc(70)),(sc(484),sc(70))],fill=(205,85,60))
d.ellipse(box([482,128,542,168]),fill=(255,220,130))
# counter
d.rectangle(box([0,800,1024,1024]),fill=(165,105,62))
d.rectangle(box([0,800,1024,832]),fill=(195,135,80))
for x in range(0,1024,128): d.line([sc(x),sc(832),sc(x-40),sc(1024)],fill=(140,88,50),width=sc(4))
# flour sack left on counter, tipped
d.rounded_rectangle(box([80,690,250,830]),radius=sc(30),fill=(238,225,195),outline=(170,140,100),width=sc(5))
d.polygon([(sc(110),sc(700)),(sc(220),sc(700)),(sc(195),sc(650)),(sc(135),sc(650))],fill=(250,246,235))
d.ellipse(box([60,805,300,850]),fill=(255,252,245))
# mixing bowl right
d.pieslice(box([760,665,980,875]),start=0,end=180,fill=(90,150,160))
d.ellipse(box([760,700,980,745]),fill=(215,240,240)); d.ellipse(box([790,708,950,738]),fill=(250,246,235))
# robot shadow
d.ellipse(box([330,855,700,905]),fill=(120,75,45,120))
# legs/feet
for x in (430,545):
    d.rounded_rectangle(box([x,760,x+55,855]),radius=sc(18),fill=(105,125,140))
    d.rounded_rectangle(box([x-18,840,x+78,878]),radius=sc(18),fill=(70,85,100))
# body
d.rounded_rectangle(box([365,520,660,790]),radius=sc(70),fill=(140,180,195),outline=(80,110,125),width=sc(6))
# apron flour-dusted
d.polygon([(sc(435),sc(545)),(sc(590),sc(545)),(sc(625),sc(780)),(sc(400),sc(780))],fill=(255,250,238))
d.line([sc(435),sc(545),sc(400),sc(780)],fill=(215,200,175),width=sc(4)); d.line([sc(590),sc(545),sc(625),sc(780)],fill=(215,200,175),width=sc(4))
d.rounded_rectangle(box([465,680,560,745]),radius=sc(14),outline=(205,185,155),width=sc(5))
# heart on apron
d.ellipse(box([488,600,520,632]),fill=(225,95,95)); d.ellipse(box([512,600,544,632]),fill=(225,95,95)); d.polygon([(sc(490),sc(622)),(sc(542),sc(622)),(sc(516),sc(660))],fill=(225,95,95))
# arms raised to board (behind board, draw before board but after body)
for (x1,y1,x2,y2) in [(385,575,300,355),(640,575,725,355)]:
    d.line([sc(x1),sc(y1),sc(x2),sc(y2)],fill=(105,145,165),width=sc(52))
    d.line([sc(x1),sc(y1),sc(x2),sc(y2)],fill=(150,190,205),width=sc(36))
# head
d.rounded_rectangle(box([375,300,650,540]),radius=sc(85),fill=(175,205,218),outline=(80,110,125),width=sc(6))
# ears / antenna
d.rounded_rectangle(box([345,395,380,475]),radius=sc(16),fill=(230,150,80)); d.rounded_rectangle(box([645,395,680,475]),radius=sc(16),fill=(230,150,80))
d.line([sc(512),sc(300),sc(512),sc(255)],fill=(80,110,125),width=sc(8)); d.ellipse(box([490,228,534,272]),fill=(255,205,90),outline=(190,140,50),width=sc(4))
# face screen
d.rounded_rectangle(box([410,340,615,505]),radius=sc(60),fill=(45,55,75))
# glowing eye (left, wide proud) + squinting eye (right arc)
d.ellipse(box([448,385,498,445]),fill=(255,225,140)); d.ellipse(box([462,400,484,430]),fill=(70,55,30)); d.ellipse(box([468,404,478,416]),fill=(255,255,255))
d.arc(box([525,390,585,440]),start=200,end=340,fill=(255,225,140),width=sc(10))
# proud open smile
d.pieslice(box([475,435,555,500]),start=15,end=165,fill=(255,180,150))
d.rectangle(box([475,435,555,462]),fill=(45,55,75))
# cheeks
d.ellipse(box([425,445,470,475]),fill=(255,150,140,170)); d.ellipse(box([560,445,605,475]),fill=(255,150,140,170))
# flour dust on head/face/apron (deterministic)
rng=random.Random(7)
for _ in range(90):
    x=rng.uniform(380,645); y=rng.uniform(305,535); r=rng.uniform(3,13)
    if 410<x<615 and 340<y<505 and rng.random()<0.55: continue
    d.ellipse(box([x-r,y-r*0.6,x+r,y+r*0.6]),fill=(255,253,248,rng.randint(120,230)))
for _ in range(70):
    x=rng.uniform(405,620); y=rng.uniform(550,775); r=rng.uniform(3,11)
    d.ellipse(box([x-r,y-r*0.6,x+r,y+r*0.6]),fill=(255,255,255,rng.randint(90,200)))
# chef hat tilted, floury
d.ellipse(box([420,235,520,315]),fill=(255,252,245)); d.ellipse(box([500,215,610,315]),fill=(255,252,245)); d.ellipse(box([455,200,565,300]),fill=(255,255,252))
d.rounded_rectangle(box([430,285,600,330]),radius=sc(16),fill=(245,240,230),outline=(210,200,180),width=sc(3))
# board held overhead, tilted
board=Image.new('RGBA',(W,W),(0,0,0,0)); bd=ImageDraw.Draw(board)
bd.rounded_rectangle(box([235,308,790,350]),radius=sc(18),fill=(185,130,75),outline=(130,85,45),width=sc(5))
for yy in (321,336): bd.line([sc(250),sc(yy),sc(775),sc(yy)],fill=(155,105,60),width=sc(3))
board=board.rotate(4,center=(sc(512),sc(330)),resample=Image.BICUBIC)
img.paste(board,(0,0),board); d=ImageDraw.Draw(img,'RGBA')
# hands gripping board ends
for x in (292,700):
    d.ellipse(box([x-34,310,x+34,378]),fill=(150,190,205),outline=(80,110,125),width=sc(5))
    for dx in (-18,0,18): d.line([sc(x+dx),sc(323),sc(x+dx),sc(356)],fill=(80,110,125),width=sc(4))
# lopsided loaf sagging to right, on board
loaf=Image.new('RGBA',(W,W),(0,0,0,0)); ld=ImageDraw.Draw(loaf)
# main dome leaning: big left, drooping right lobe
ld.ellipse(box([330,160,640,330]),fill=(222,160,85))
ld.ellipse(box([560,205,760,340]),fill=(210,145,72))
ld.ellipse(box([355,175,600,300]),fill=(238,180,105))
ld.ellipse(box([585,217,735,323]),fill=(228,162,88))
# scoring slashes
for (x,y) in [(420,210),(500,195),(585,225)]:
    ld.arc(box([x,y,x+85,y+45]),start=200,end=335,fill=(255,235,195),width=sc(11))
# drippy sag tip
ld.polygon([(sc(700),sc(295)),(sc(765),sc(310)),(sc(725),sc(365))],fill=(210,145,72))
loaf=loaf.rotate(4,center=(sc(512),sc(330)),resample=Image.BICUBIC)
img.paste(loaf,(0,0),loaf); d=ImageDraw.Draw(img,'RGBA')
# flour cloud puffs around loaf/board
for (x,y,r) in [(300,290,42),(350,255,30),(720,255,38),(770,310,28),(660,205,24),(380,205,22)]:
    d.ellipse(box([x-r,y-r*0.7,x+r,y+r*0.7]),fill=(255,253,248,190))
for _ in range(60):
    x=rng.uniform(260,790); y=rng.uniform(165,385); r=rng.uniform(2,7)
    d.ellipse(box([x-r,y-r,x+r,y+r]),fill=(255,255,255,rng.randint(120,235)))
# banner text
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sc(54))
except: font=ImageFont.load_default()
txt='LOAF ACHIEVED!'
tw=d.textlength(txt,font=font)
d.rounded_rectangle([ (W-tw)/2-sc(28), sc(905), (W+tw)/2+sc(28), sc(985)],radius=sc(24),fill=(255,250,238,235),outline=(150,95,55),width=sc(5))
d.text(((W-tw)/2,sc(918)),txt,font=font,fill=(140,80,40))
img=img.resize((1024,1024),Image.LANCZOS)
img.save('entry.png',optimize=True)
print('saved')
