import sys; sys.path.insert(0,'.')
from anim_lib import *
import random
FONT={'C':["###","#..","#..","#..","###"],'L':["#..","#..","#..","#..","###"],'A':[".#.","#.#","###","#.#","#.#"],
'U':["#.#","#.#","#.#","#.#","###"],'D':["##.","#.#","#.#","#.#","##."],'E':["###","#..","##.","#..","###"],
'H':["#.#","#.#","###","#.#","#.#"],'T':["###",".#.",".#.",".#.",".#."],'G':["###","#..","#.#","#.#","###"],
'P':["##.","#.#","##.","#..","#.."],'M':["#.#","###","###","#.#","#.#"],'I':["###",".#.",".#.",".#.","###"],
'N':["##.","#.#","#.#","#.#","#.#"],'R':["##.","#.#","##.","#.#","#.#"],'O':["###","#.#","#.#","#.#","###"],'K':["#.#","#.#","##.","#.#","#.#"]}
CW,CH=184,84; floor=68
random.seed(3); stars=[(random.randrange(CW),random.randrange(26)) for _ in range(40)]
def background(f):
    bg=Image.new('RGBA',(CW,CH)); px=bg.load(); top,bot=(40,36,82),(150,118,170)
    for y in range(CH):
        t=y/(CH-1); col=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3))+(255,)
        for x in range(CW): px[x,y]=col
    for i,(x,y) in enumerate(stars):
        if (i+f)%5: px[x,y]=(255,246,220,255)
    for j,(x,y) in enumerate([(10,6),(170,10),(92,4)]):
        big=(f+j*3)%8<4
        for dx,dy in([(0,0),(1,0),(-1,0),(0,1),(0,-1)] if big else [(0,0)]): px[x+dx,y+dy]=(255,240,190,255)
    for y in range(floor,CH):
        for x in range(CW): px[x,y]=(110,94,140,255) if y==floor else (70,58,96,255)
    return bg,px
BOB={'CLAUDE':lambda f:1 if f in(4,5,6,7) else 0,'CHATGPT':lambda f:1 if f in(0,1,2,3) else 0,
     'GEMINI':lambda f:1 if f%4 in(1,2) else 0,'GROK':lambda f:1 if f%2 else 0}
frames=[]
for f in range(8):
    bg,px=background(f)
    chars=[('CLAUDE',claude(f)),('CHATGPT',gpt(f)),('GEMINI',gem(f)),('GROK',grok(f))]
    x=(CW-(40*4+2*3))//2
    for name,s in chars:
        for dx in range(12,29): px[x+dx,floor+1]=(48,38,70,255)
        bg.alpha_composite(s,(x,floor-53+BOB[name](f)))
        tw=len(name)*4-1; tx=x+(40-tw)//2
        for i,ch in enumerate(name):
            for yy,row in enumerate(FONT[ch]):
                for xx,p in enumerate(row):
                    if p=='#': px[tx+i*4+xx,floor+7+yy]=(255,244,230,255)
        x+=42
    frames.append(bg.convert('RGB').resize((CW*4,CH*4),Image.NEAREST))
frames[0].save("anim_group.gif",save_all=True,append_images=frames[1:],duration=180,loop=0)
# contact sheet of frames for checking
sheet=Image.new('RGB',(CW*2*2,CH*2*4))
for i,fr in enumerate(frames): sheet.paste(fr.resize((CW*2,CH*2),Image.NEAREST),((i%2)*CW*2,(i//2)*CH*2))
sheet.save("anim_sheet.png"); print("ok")
