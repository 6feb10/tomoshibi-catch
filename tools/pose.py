import numpy as np
from PIL import Image, ImageDraw
W,H=40,56
def hx(s): return tuple(int(s[i:i+2],16) for i in (0,2,4))+(255,)
SH={'H':'h','P':'p','A':'a','A2':'a','B':'b2','S':'s','K':'k','Z':'z','R':'r'}
class C:
    def __init__(s): s.L=np.full((H,W),'',dtype=object)
    def _m(s,fn):
        im=Image.new('L',(W,H),0); fn(ImageDraw.Draw(im)); return np.array(im)>0
    def poly(s,pts,k): s.L[s._m(lambda d:d.polygon(pts,fill=1))]=k
    def ell(s,b,k): s.L[s._m(lambda d:d.ellipse(b,fill=1))]=k
    def rect(s,b,k): s.L[s._m(lambda d:d.rectangle(b,fill=1))]=k
    def line(s,pts,k): s.L[s._m(lambda d:d.line(pts,fill=1))]=k
    def px(s,x,y,k):
        if 0<=x<W and 0<=y<H: s.L[y,x]=k
    def grid(s,x,y,rows):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.': s.px(x+i,y+j,ch)
    def where(s,k): return s.L==k
    def mirror(s,pts): return [(W-x,y) for x,y in pts]
    def shade(s):
        L=s.L.copy(); N=L.copy()
        for y in range(H):
            for x in range(W):
                k=L[y,x]
                if k in SH:
                    r=L[y,x+1] if x+1<W else ''
                    d=L[y+1,x] if y+1<H else ''
                    u=L[y-1,x] if y>0 else ''
                    if r!=k or d!=k: N[y,x]=SH[k]
                    if k=='S' and u in('H','P','h','p'): N[y,x]='s'
        s.L=N
    def outline(s):
        L=s.L; N=L.copy()
        for y in range(H):
            for x in range(W):
                if L[y,x]=='':
                    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                        xx,yy=x+dx,y+dy
                        if 0<=xx<W and 0<=yy<H and L[yy,xx] not in('','O'):
                            N[y,x]='O'; break
        s.L=N
    def render(s,pal):
        im=Image.new('RGBA',(W,H),(0,0,0,0))
        for y in range(H):
            for x in range(W):
                k=s.L[y,x]
                if k: im.putpixel((x,y),hx(pal[k]))
        return im
BASE={'O':'2a1e2e','S':'ffdcbf','s':'eab593','C':'ff9a9a','M':'a8463f','m':'ff8c8c','W':'ffffff','E':'2a1e2e','G':'2a1e2e'}
def body(c,lower='skirt',legs='S',sleeve='A2'):
    c.rect((18,23,22,27),'S')
    c.poly([(13,27),(27,27),(28,38),(12,38)],'A')
    c.rect((15,44,18,50),legs); c.rect((22,44,25,50),legs)
    c.rect((14,50,18,53),'Z'); c.rect((22,50,26,53),'Z')
HANG=([(13,27),(10,29),(8,37),(11,37),(13,31)],(8,36,11,39))
def arms(c,left=HANG,right=None,k='A2'):
    if right is None: right=([(W-x,y) for x,y in HANG[0]],(29,36,32,39))
    for poly,hand in (left,right):
        c.poly(poly,k)
        if hand: c.ell(hand,'S')
def face(c): c.ell((10,5,30,25),'S')
EYE=["OOOO","EWEE","eeee","elle"]
CLOSED=["....","....","OOOO","...."]
def eyes(c,rows=EYE,y=15,blink=False):
    if blink: rows=CLOSED
    c.grid(13,y,rows); c.grid(24,y,rows)
def blush(c): c.grid(13,20,["CC"]); c.grid(26,20,["CC"])

def claude(f=0):
    c=C()
    c.ell((7,2,33,29),'H')
    body(c)
    c.poly([(12,38),(28,38),(30,45),(10,45)],'B')
    face(c)
    c.poly([(9,7),(13,3),(27,3),(31,7),(31,16),(29,12),(27,12),(24,14),(22,11),(19,13),(16,11),(13,14),(11,12),(9,16)],'H')
    c.poly([(8,11),(12,12),(12,23),(10,27),(8,27)],'H'); c.poly(c.mirror([(8,11),(12,12),(12,23),(10,27),(8,27)]),'H')
    la=[(13,27),(10,30),(11,35),(17,35),(17,33),(13,32)]
    arms(c,(la,(15,32,18,35)),([(W-x,y) for x,y in la],(22,32,25,35)))
    c.shade(); c.outline()
    for x,y in [(14,5),(15,5),(16,5),(13,6),(14,6),(17,4),(18,4),(15,4)]: c.px(x,y,'L')
    c.grid(25,6,[".Y.","YWY",".Y."])
    c.grid(18,27,["BB.BB","BBBBB",".B.B."])
    c.line([(20,35),(20,37)],'a')
    glow=[(17,29),(23,29),(16,31),(24,31),(20,28)] if f%2==0 else [(18,28),(22,28),(16,30),(24,30),(15,32),(25,32)]
    for x,y in glow: c.px(x,y,'g')
    c.grid(18,30,["..Y..",".YYY.","YYWYY",".YYY.","..Y.."] if f%4<2 else ["..g..",".YWY.","gWWWg",".YWY.","..g.."])
    for x in (15,20,25): c.line([(x,40),(x,44)],'b2')
    eyes(c,blink=(f==6)); blush(c); c.grid(19,22,["M.M"]) ; c.grid(19,22,[".M."]); c.L[22,19]='';c.L[22,21]=''
    c.L[22,19]='S';c.L[22,21]='S'; c.grid(19,21,["...."]); c.grid(18,21,["M...M"]); c.grid(19,22,["MMM"])
    return c.render({**BASE,'H':'7a4630','h':'5a3222','L':'b37a52','A':'f3ede0','A2':'ece4d3','a':'cfc2aa','B':'d97757','b2':'b5583c',
                     'Z':'5a3222','z':'3d2216','Y':'ffd27a','g':'fff1c4','E':'5a2a18','e':'c8643c','l':'f0a066'})
def gpt(f=0):
    c=C()
    c.ell((8,2,32,22),'H')
    body(c,legs='K')
    c.poly([(12,38),(28,38),(28,44),(12,44)],'K')
    face(c)
    c.poly([(9,7),(13,3),(27,3),(31,7),(31,12),(28,9),(25,8),(22,9),(19,12),(15,14),(12,15),(9,18)],'H')
    c.rect((9,9,11,19),'H'); c.rect((29,9,31,17),'H')
    arms(c,([(13,27),(9,28),(7,24),(8,19),(11,19),(10,24),(13,26)],(8,15,11,19)),
           ([(27,27),(31,29),(32,33),(28,37),(26,36),(29,32),(27,31)],(25,34,28,37)))
    c.shade(); c.outline()
    for x,y in [(22,4),(23,4),(24,4),(21,5),(22,5),(25,5)]: c.px(x,y,'L')
    c.poly([(17,27),(23,27),(20,33)],'W'); c.line([(16,27),(19,33)],'a'); c.line([(24,27),(21,33)],'a')
    c.grid(19,27,["BBB",".B.",".B.",".B.",".B.","BBB",".B."])
    c.line([(20,38),(20,43)],'k')
    eyes(c,blink=(f==2))
    for gx in (12,23):
        c.line([(gx,14),(gx+5,14)],'G'); c.line([(gx,20),(gx+5,20)],'G')
        c.line([(gx,14),(gx,20)],'G'); c.line([(gx+5,14),(gx+5,20)],'G')
    c.line([(18,16),(22,16)],'G'); c.px(13,15,'W2')
    if f in(4,5):
        for gx in (13,24):
            d=f-4
            c.px(gx+1+d,15,'W2'); c.px(gx+d,16,'W2'); c.px(gx+2+d,17,'W2') if d else None

    blush(c); c.grid(18,22,["M...M",".MMM."])
    return c.render({**BASE,'H':'24262b','h':'15161a','L':'5a6274','A':'3a3f47','A2':'343840','a':'262a30','B':'10a37f','b2':'0b7a5f',
                     'K':'2e3238','k':'1e2126','Z':'15161a','z':'0b0c0e','E':'1d3a32','e':'3b7a68','l':'6fb39c','W2':'ffffff'})
def gem(f=0):
    c=C()
    tail=[(9,9),(6,10),(3,16),(2,24),(3,32),(5,39),(4,45),(8,42),(8,34),(7,26),(8,18),(10,12)]
    c.poly(tail,'H'); c.poly(c.mirror(tail),'H')
    c.ell((7,2,33,30),'H')
    body(c)
    c.poly([(12,37),(28,37),(31,45),(9,45)],'A')
    face(c)
    c.poly([(9,7),(13,3),(27,3),(31,7),(31,15),(28,13),(26,15),(23,12),(20,14),(17,12),(14,15),(12,13),(9,15)],'H')
    # gradient blue->purple
    for y in range(H):
        for x in range(W):
            if c.L[y,x]=='H' and (y>=22 or (y>=18 and (x+y)%2==0)): c.L[y,x]='P'
    A=([(26,28),(29,26),(36,10),(33,9),(27,24)],(32,4,37,9)); Bp=([(26,28),(29,26),(33,9),(30,8),(27,24)],(29,3,34,8))
    arms(c,HANG,A if f%4<2 else Bp)
    c.shade(); c.outline()
    for x,y in [(14,5),(15,5),(16,5),(13,6),(14,6),(16,4),(17,4)]: c.px(x,y,'L')
    for x,y in [(4,20),(4,21),(3,26),(36,20),(36,21),(37,26)]: c.px(x,y,'L')
    c.grid(7,9,["BB"]); c.grid(31,9,["BB"])
    marks=[(38,4),(39,5),(39,6),(38,10),(39,9),(39,8)] if f%4<2 else [(28,2),(27,3),(27,4),(36,2),(37,3),(37,4)]
    for x,y in marks: c.px(x,y,'g')
    c.grid(4,4,["..Y..","..Y..","YYWYY","..Y..","..Y.."])
    c.poly([(15,27),(25,27),(23,30),(20,32),(17,30)],'B')
    for y in (34,): c.grid(19,y,[".Y.","YWY",".Y."])
    c.line([(9,44),(31,44)],'B'); c.line([(10,45),(30,45)],'b2')
    eyes(c,blink=(f==7)); blush(c); c.grid(18,22,["MMMMM",".Mmm."])
    return c.render({**BASE,'H':'4f7cff','h':'3a5ed6','P':'9b6bff','p':'7a4fe0','L':'b8d0ff','A':'1e2a5a','A2':'22306a','a':'141d42',
                     'B':'6ea0ff','b2':'4a78d8','Z':'141d42','z':'0b1130','Y':'fff3a8','g':'e8ecff','E':'2a2a78','e':'6a7cff','l':'b4bcff'})
def grok(f=0):
    c=C()
    c.ell((11,22,29,31),'A')
    spikes=[(7,22),(5,14),(2,10),(8,9),(5,3),(12,5),(13,0),(18,4),(21,0),(24,4),(29,1),(29,6),(36,5),(32,11),(37,15),(33,18),(33,24)]
    c.poly(spikes,'H')
    body(c,legs='K')
    c.poly([(12,38),(28,38),(28,44),(12,44)],'K')
    face(c)
    c.poly([(9,4),(31,4),(32,14),(29,12),(28,17),(25,12),(22,16),(20,11),(17,16),(15,12),(12,17),(10,12),(8,15)],'H')
    arms(c,([(13,27),(10,29),(10,34),(14,36),(15,34),(13,32)],None),
           ([(27,27),(31,27),(34,20),(32,18),(29,23),(27,25)],(31,15,35,19)))
    o=0 if f%4<2 else 1
    c.poly([(31,15),(29,9-o),(31,8-o),(33,15)],'S'); c.poly([(34,15),(36,8-o),(38,9-o),(36,15)],'S')
    c.shade(); c.outline()
    for x,y in [(13,6),(14,6),(15,5),(16,5),(22,3),(23,3),(23,4)]: c.px(x,y,'L')
    c.line([(18,28),(18,33)],'R'); c.line([(22,28),(22,33)],'R'); c.px(18,34,'Y'); c.px(22,34,'Y')
    c.line([(14,35),(26,35)],'a'); c.line([(14,35),(14,37)],'a'); c.line([(26,35),(26,37)],'a')
    c.line([(20,38),(20,43)],'k')
    for x in range(14,19): c.px(x,52,'k'); 
    for x in range(22,27): c.px(x,52,'k')
    c.grid(13,15,CLOSED if f==5 else ["....","OOOO","eWee","elle"])
    c.grid(24,15,["....","..OO","OO..","..OO"])
    c.grid(18,22,["MMMMM",".mmM.","..m.."] if f%4<2 else ["M...M",".MMM."])
    return c.render({**BASE,'H':'d9dde3','h':'a3a9b3','L':'ffffff','A':'2b2b33','A2':'303039','a':'1c1c22','R':'f2f2f2','Y':'c9c9cf',
                     'K':'3a3a42','k':'26262c','Z':'f2f2f2','z':'b9b9c0','E':'6a1020','e':'e0455a','l':'ff9aa6'})
FONT={'C':["###","#..","#..","#..","###"],'L':["#..","#..","#..","#..","###"],'A':[".#.","#.#","###","#.#","#.#"],
'U':["#.#","#.#","#.#","#.#","###"],'D':["##.","#.#","#.#","#.#","##."],'E':["###","#..","##.","#..","###"],
'H':["#.#","#.#","###","#.#","#.#"],'T':["###",".#.",".#.",".#.",".#."],'G':["###","#..","#.#","#.#","###"],
'P':["##.","#.#","##.","#..","#.."],'M':["#.#","###","###","#.#","#.#"],'I':["###",".#.",".#.",".#.","###"],
'N':["##.","#.#","#.#","#.#","#.#"],'R':["##.","#.#","##.","#.#","#.#"],'O':["###","#.#","#.#","#.#","###"],'K':["#.#","#.#","##.","#.#","#.#"]}
FR=0
chars=[('CLAUDE',claude(FR)),('CHATGPT',gpt(FR)),('GEMINI',gem(FR)),('GROK',grok(FR))]
CW,CH=184,84
bg=Image.new('RGBA',(CW,CH)); top,bot=(40,36,82),(150,118,170)
px=bg.load()
for y in range(CH):
    t=y/(CH-1); col=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3))+(255,)
    for x in range(CW): px[x,y]=col
import random; random.seed(3)
for _ in range(40): px[random.randrange(CW),random.randrange(26)]=(255,246,220,255)
for x,y in [(10,6),(170,10),(92,4)]:
    for dx,dy in[(0,0),(1,0),(-1,0),(0,1),(0,-1)]: px[x+dx,y+dy]=(255,240,190,255)
floor=68
for y in range(floor,CH):
    for x in range(CW): px[x,y]=(110,94,140,255) if y==floor else (70,58,96,255)
x=(CW-(40*4+2*3))//2
for name,s in chars:
    for dx in range(12,29): px[x+dx,floor+1]=(48,38,70,255)
    bg.alpha_composite(s,(x,floor-53))
    s.save(f"pose_{name.lower()}.png")
    tw=len(name)*4-1; tx=x+(40-tw)//2
    for i,ch in enumerate(name):
        for yy,row in enumerate(FONT[ch]):
            for xx,p in enumerate(row):
                if p=='#': px[tx+i*4+xx,floor+7+yy]=(255,244,230,255)
    x+=42
bg.save("pose_group_1x.png"); bg.resize((CW*6,CH*6),Image.NEAREST).save("pose_group_6x.png"); print('ok')
