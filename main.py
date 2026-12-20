import os, zlib, struct, math
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x,y,w,h,c):
    for j in range(max(0,y),min(H,y+h)):
        for i in range(max(0,x),min(W,x+w)): setp(i,j,c)
def ell(cx,cy,rx,ry,c):
    for j in range(cy-ry,cy+ry+1):
        for i in range(cx-rx,cx+rx+1):
            if ((i-cx)/rx)**2+((j-cy)/ry)**2<=1: setp(i,j,c)
def circ(cx,cy,r,c): ell(cx,cy,r,r,c)
def line(x1,y1,x2,y2,w,c):
    n=max(abs(x2-x1),abs(y2-y1),1)
    for k in range(n+1):
        circ(int(x1+(x2-x1)*k/n),int(y1+(y2-y1)*k/n),w,c)
def tri(a,b,d,c):
    minx,maxx=min(a[0],b[0],d[0]),max(a[0],b[0],d[0]); miny,maxy=min(a[1],b[1],d[1]),max(a[1],b[1],d[1])
    def s(p,q,r): return (p[0]-r[0])*(q[1]-r[1])-(q[0]-r[0])*(p[1]-r[1])
    for j in range(miny,maxy+1):
        for i in range(minx,maxx+1):
            p=(i,j); d1,d2,d3=s(p,a,b),s(p,b,d),s(p,d,a)
            if not ((d1<0 or d2<0 or d3<0) and (d1>0 or d2>0 or d3>0)): setp(i,j,c)
def heart(cx,cy,s,c):
    circ(cx-s//2,cy-s//3,s//2,c); circ(cx+s//2,cy-s//3,s//2,c); tri((cx-s,cy),(cx+s,cy),(cx,cy+s),c)

# bright kitchen
rect(0,0,W,H,(255,226,160))
for y in range(0,620,78): rect(0,y,W,4,(255,205,120))
for x in range(0,W,128): rect(x,0,4,620,(255,205,120))
rect(0,820,W,204,(196,120,70))
for x in range(-100,W,170): line(x,1024,x+220,820,5,(170,95,55))
# window with moon + curtains (night heist, bright inside)
rect(58,58,300,330,(70,90,160)); rect(58,58,300,18,(255,255,255)); rect(58,370,300,18,(255,255,255))
rect(58,58,18,330,(255,255,255)); rect(340,58,18,330,(255,255,255)); rect(199,58,14,330,(255,255,255))
circ(285,135,42,(255,240,170)); circ(268,125,38,(70,90,160))
for cx,cy in [(110,120),(150,220),(300,290),(105,315)]: circ(cx,cy,7,(255,255,220))
tri((58,58),(150,58),(58,300),(235,80,90)); tri((358,58),(266,58),(358,300),(235,80,90))
# shelves + jars
rect(620,150,360,18,(150,90,50))
for i,(x,c) in enumerate([(650,(240,90,90)),(750,(90,190,120)),(850,(90,150,240))]):
    rect(x,70,72,80,c); rect(x-6,58,84,18,(120,70,40)); circ(x+36,105,18,(255,235,190))
# counter right
rect(500,600,524,42,(255,248,230)); rect(520,642,484,300,(90,170,180))
for x in (560,710,860): rect(x,680,120,220,(70,150,165)); circ(x+100,790,10,(255,220,90))
# snack mountain on counter
for cx,cy,r,c in [(880,560,58,(245,180,80)),(800,575,48,(230,120,80)),(950,575,45,(250,210,100))]:
    circ(cx,cy,r,c)
    for dx,dy in [(-20,-10),(15,5),(0,25),(-5,-30)]: circ(cx+dx,cy+dy,8,(110,60,30))
# cookie jar tipped, cookies spilling
ell(660,545,78,62,(190,225,245)); ell(660,545,62,46,(245,200,130))
for cx,cy in [(590,600),(640,615),(720,605),(770,620)]: circ(cx,cy,26,(225,160,85)); circ(cx-8,cy-5,5,(100,55,25)); circ(cx+9,cy+8,5,(100,55,25))
# cheese wedge + sausage string the raccoon is stealing
tri((900,470),(1010,520),(900,545),(255,205,60)); circ(945,515,14,(230,170,40)); circ(975,530,9,(230,170,40))
# BIG DOG standing, boosting raccoon: body
DOG=(245,185,95); DARK=(190,125,60); CREAM=(255,240,210)
# tail wagging hard (motion arcs)
for r in (70,105,140):
    for a in range(-50,65,4):
        t=math.radians(a); circ(int(215+r*math.cos(t)),int(700-r*math.sin(t)),7,(255,120,120))
line(300,760,185,650,34,DOG); circ(180,645,36,DARK)
# legs/feet
line(360,850,330,970,42,DOG); line(500,850,545,970,42,DOG)
ell(320,982,72,30,CREAM); ell(560,982,72,30,CREAM)
# torso leaning toward counter
ell(430,720,165,205,DOG); ell(470,760,105,150,CREAM)
# guard collar + star badge (no letters)
for a in range(200,345,3):
    t=math.radians(a); circ(int(430+118*math.cos(t)),int(545+72*math.sin(t)),17,(220,50,60))
# star badge
cx,cy=430,640
for k in range(10):
    a=-math.pi/2+k*math.pi/5; r=42 if k%2==0 else 18
    x,y=int(cx+r*math.cos(a)),int(cy+r*math.sin(a))
    if k: line(pxx,pyy,x,y,9,(255,205,40))
    pxx,pyy=x,y
circ(cx,cy,16,(255,205,40))
# head: dopey proud, eyes shut happy, huge grin, tongue out
circ(415,415,150,DOG)
ell(300,330,52,105,DARK); ell(535,320,52,100,DARK)  # floppy ears
ell(470,470,105,72,CREAM)  # muzzle
ell(545,440,38,28,(60,40,40))  # nose
# closed happy eyes (arcs)
for ex in (355,465):
    for a in range(180,361,4):
        t=math.radians(a); circ(int(ex+34*math.cos(t)),int(400+26*math.sin(t)),8,(60,40,30))
circ(320,455,30,(255,150,140)); circ(520,395,24,(255,150,140))  # blush
# grin + tongue
for a in range(15,150,3):
    t=math.radians(a); circ(int(470+78*math.cos(t)),int(465+58*math.sin(t)),8,(90,45,35))
ell(505,545,34,58,(250,120,150)); line(505,505,505,585,5,(220,85,120))
# front paws UP boosting raccoon toward counter (the gag)
line(520,680,690,520,40,DOG); line(545,740,725,575,40,DOG)
circ(700,512,42,CREAM); circ(735,568,42,CREAM)
for dx in (-22,0,22): circ(700+dx,482,13,CREAM); circ(735+dx,538,13,CREAM)
# RACCOON standing on paws, cheeks stuffed, clutching cheese+cookie, thumbs-up-ish paw
RAC=(150,155,170); RD=(70,75,95)
line(760,470,860,400,26,RAC)  # striped tail up
for k in range(4): circ(785+k*24,452-k*17,17,RD if k%2 else RAC)
ell(735,430,78,95,RAC); ell(750,455,50,65,(225,228,235))
line(700,500,690,545,20,RD); line(775,500,800,540,20,RD)  # feet on dog paws
circ(730,320,72,RAC)
tri((672,275),(690,215),(715,268),RAC); tri((745,262),(785,210),(792,275),RAC)
tri((682,262),(692,232),(705,262),(255,180,190)); tri((758,255),(780,228),(784,262),(255,180,190))
# bandit mask
ell(730,322,66,34,RD)
circ(705,318,17,(255,255,255)); circ(758,318,17,(255,255,255))
circ(708,320,8,(20,20,30)); circ(761,320,8,(20,20,30))
circ(713,314,3,(255,255,255)); circ(766,314,3,(255,255,255))
# stuffed cheeks + smug grin + cookie in mouth
circ(678,365,34,(200,205,215)); circ(785,365,34,(200,205,215))
circ(732,372,30,(225,160,85)); circ(722,362,5,(100,55,25)); circ(743,380,5,(100,55,25))
ell(732,352,16,12,(50,45,60))
# one arm grabbing sausage string, other waving thanks
line(790,420,905,470,22,RAC); circ(912,472,24,RD)
for i in range(4):
    x=920+i*24; ell(x,500+i*8,17,26,(200,80,80))
line(675,415,600,345,22,RAC); circ(595,338,25,RD)
# hearts: dog adores the thief
heart(600,250,34,(250,90,130)); heart(665,180,24,(250,130,165)); heart(545,165,20,(250,160,185))
# crumbs + flying snacks
for cx,cy in [(620,640),(840,640),(960,650),(580,300),(880,330)]:
    circ(cx,cy,9,(200,130,60))
# revision: bulging loot sack + paw-print trail from window to counter
ell(935,880,78,95,(150,105,70)); ell(935,800,34,24,(120,80,50)); line(905,815,965,815,8,(90,60,35))
for cx,cy in [(905,855),(950,900),(925,940)]: circ(cx,cy,16,(225,160,85))
for cx,cy in [(180,900),(260,865),(150,800),(330,820)]:
    ell(cx,cy,20,15,(150,85,50))
    for dx in (-22,0,22): circ(cx+dx,cy-20,8,(150,85,50))
# dog's empty bowl, ignored: duty abandoned
tri((95,955),(235,955),(205,1010),(220,60,70)); tri((95,955),(235,955),(125,1010),(190,45,60)); ell(165,955,70,14,(255,180,180))
def png(path):
    raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
    os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'wb').write(data); print(path,len(data))
out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
png(os.path.join(out,'entry.png'))
try: png('entry.png')
except Exception: pass
