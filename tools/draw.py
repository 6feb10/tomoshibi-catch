from PIL import Image
def hx(s): return tuple(int(s[i:i+2],16) for i in (0,2,4))+(255,)
COMMON={'O':'1f1a2b','S':'ffd9b8','s':'e8b48f','C':'ff9e9e','M':'b5524a','W':'ffffff','E':'2a1e2e','G':'1f1a2b'}
CLAUDE_BODY=[
".....OAAABBAAAO.....",
"....OAAAABBAAAAO....",
"...OAaAAABBAAAaAO...",
"...OSaAAAAAAAAaSO...",
"...OOaAAAAAAAAaOO...",
"....OBBBBBBBBBBO....",
"....OBBbBBBBbBBO....",
".....OSSO..OSSO.....",
".....OSSO..OSSO.....",
"....ObbbO..ObbbO....",
"....OOOOO..OOOOO....",
]
claude=[
"......OOOOOOOO......",
"....OOHHHHHHHHOO....",
"...OHHLLHHHHHHHHO...",
"..OHHLLHHHHHHHHHHO..",
"..OHHHHHHHHHHHHBHO..",
".OHHHHHHHHHHHHBBBHO.",
".OHHHHHHHHHHHHHBHHO.",
".OHHHhHHHHhHHHHhHHO.",
".OHHSSShSSSSShSSSHO.",
".OHHSEESSSSSSEESHHO.",
".OHhSWeSSSSSSWeShHO.",
".OHhSeeSSSSSSeeShHO.",
".OHHCSSSSMMSSSSCHHO.",
".OHHhSSSSSSSSSShHHO.",
"..OHHOSSSSSSSSOHHO..",
"..OHHHOOssssOOHHHO..",
]+CLAUDE_BODY
gpt=[
"......OOOOOOOO......",
"....OOHHHHHHHHOO....",
"...OHHHHHHLLHHHHO...",
"..OHHHHHHHLLHHHHHO..",
"..OHHHHHHHHHHHHHHO..",
".OHHHHHHHHHHHHHHHHO.",
".OHHHHHHHHHHHHHHHHO.",
".OHHHHHHHHHHhSSSHHO.",
".OHHhHHHhSSSSSSSHHO.",
".OHHGGGGSSSSGGGGHHO.",
".OHhGWeGGGGGGWeGhHO.",
".OHhGeeGSSSSGeeGhHO.",
".OHSCSSSSMMSSSSCSHO.",
".OOSSSSSSSSSSSSSSOO.",
"..OOSSSSSSSSSSSSOO..",
"....OOOOssssOOOO....",
".....OAAWBBWAAO.....",
"....OAAAWBBWAAAO....",
"...OAaAAWBBWAAaAO...",
"...OSaAAABBAAAaSO...",
"...OOaAAAABAAAaOO...",
"....OAAAAAAAAAAO....",
"....OKKKKKKKKKKO....",
".....OKKO..OKKO.....",
".....OKKO..OKKO.....",
"....ObbbO..ObbbO....",
"....OOOOO..OOOOO....",
]
gem_base=[
"......OOOOOOOO......",
"....OOHHHHHHHHOO....",
"...OHHHLLHHHHHHHO...",
"..OHHHLLHHHHHHHHHO..",
"..OHHHHHHHHHHHH*HO..",
".OHHHHHHHHHHHH***HO.",
".OHHHHHHHHHHHHH*HHO.",
".OHHPHHHHHHHHHHPHHO.",
".OHPSSSPSSSSPSSSPHO.",
".OHPSEESSSSSSEESPHO.",
".OPPSWeSSSSSSWeSPPO.",
".OPPSeeSSSSSSeeSPPO.",
".OPPCSSSSMMSSSSCPPO.",
".OPPPSSSSSSSSSSPPPO.",
".OPPPOSSSSSSSSOPPPO.",
".OPPPPOOssssOOPPPPO.",
".....OAAABBAAAO.....",
"....OAAAABBAAAAO....",
"...OAaAAABBAAAaAO...",
"...OSaAAAAAAAAaSO...",
"...OOaAAAAAAAAaOO...",
"...OAAAAAAAAAAAAO...",
"..OBBBBBBBBBBBBBBO..",
".....OSSO..OSSO.....",
".....OSSO..OSSO.....",
"....ObbbO..ObbbO....",
"....OOOOO..OOOOO....",
]
tails={5:"..B",6:".OB",7:"OHO",8:"OHO",9:"OHO",10:"OPO",11:"OPO",12:"OPO",13:"OPO",14:"OPO",15:"OPO",16:"OPO",17:"OPO",18:".O."}
gem=[]
for i,r in enumerate(gem_base):
    if i in tails: L=tails[i]; gem.append(L+r[1:19]+L[::-1])
    else: gem.append("  ".replace(" ",".")+r+"..")
grok=[
"...O....O.....O.....",
"...OHO.OHO..OOHO....",
"..OHHHOHHHOOHHHHOO..",
"..OHHHHHHHHHHHHHHHO.",
".OHHLHHHHHLHHHHHHHO.",
".OHHHHHHHHHHHHHHHHO.",
"OHHHHHHHHHHHHHHHHHHO",
".OHHhHHhHHHhHHhHHHO.",
".OHHhSSSHSSSHSSSHHO.",
".OHSSOOSSSSSSOOSSHO.",
".OHhSeeSSSSSSeeShHO.",
".OHhSSSSSSSSSSSShHO.",
".OHHSSSSSSMMMSSSHHO.",
".OHHhSSSSSSSWSShHHO.",
"..OHHOSSSSSSSSOHHO..",
"..OHHHOOssssOOHHHO..",
"...OAAAAOssOAAAAO...",
"...OAAAABAABAAAAO...",
"...OAaAABAABAAaAO...",
"...OSaAABAABAAaSO...",
"...OOaAAAAAAAAaOO...",
"....OAaaaaaaaaAO....",
"....OKKKKKKKKKKO....",
".....OKKO..OKKO.....",
".....OKKO..OKKO.....",
"....ObbbO..ObbbO....",
"....OOOOO..OOOOO....",
]
PAL={
 'claude':dict(H='7a4630',h='5a3222',L='a8653f',A='f3ede0',a='d6cbb5',B='d97757',b='5a3222',e='c8643c'),
 'gpt':dict(H='24262b',h='15161a',L='4a5160',A='3a3f47',a='2a2e34',B='10a37f',K='2a2e34',b='15161a',e='3b6b5e'),
 'gem':{'H':'4f7cff','P':'9b6bff','L':'a9c4ff','*':'fff3a8','B':'6ea0ff','A':'1e2a5a','a':'141d42','b':'141d42','e':'6a7cff'},
 'grok':dict(H='d9dde3',h='a3a9b3',L='ffffff',A='2b2b33',a='1f1f25',B='f2f2f2',K='3a3a42',b='f2f2f2',e='e0455a'),
}
def sprite(rows,pal):
    w=max(len(r) for r in rows)
    for i,r in enumerate(rows): assert len(r)==w,(i,len(r),r)
    im=Image.new("RGBA",(w,len(rows)),(0,0,0,0))
    c={**COMMON,**pal}
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch!='.': im.putpixel((x,y),hx(c[ch]))
    return im
chars=[('CLAUDE',sprite(claude,PAL['claude'])),('CHATGPT',sprite(gpt,PAL['gpt'])),
       ('GEMINI',sprite(gem,PAL['gem'])),('GROK',sprite(grok,PAL['grok']))]
FONT={'C':["###","#..","#..","#..","###"],'L':["#..","#..","#..","#..","###"],'A':[".#.","#.#","###","#.#","#.#"],
'U':["#.#","#.#","#.#","#.#","###"],'D':["##.","#.#","#.#","#.#","##."],'E':["###","#..","##.","#..","###"],
'H':["#.#","#.#","###","#.#","#.#"],'T':["###",".#.",".#.",".#.",".#."],'G':["###","#..","#.#","#.#","###"],
'P':["##.","#.#","##.","#..","#.."],'M':["#.#","###","###","#.#","#.#"],'I':["###",".#.",".#.",".#.","###"],
'N':["##.","#.#","#.#","#.#","#.#"],'R':["##.","#.#","##.","#.#","#.#"],'O':["###","#.#","#.#","#.#","###"],'K':["#.#","#.#","##.","#.#","#.#"]}
W,H=136,60
bg=Image.new("RGBA",(W,H))
top,bot=(44,40,86),(150,120,170)
for y in range(H):
    t=y/(H-1); col=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3))+(255,)
    for x in range(W): bg.putpixel((x,y),col)
import random; random.seed(7)
for _ in range(26):
    x,y=random.randrange(W),random.randrange(18)
    bg.putpixel((x,y),(255,246,220,255))
for x,y in [(12,5),(118,8)]:
    for dx,dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]: bg.putpixel((x+dx,y+dy),(255,240,190,255))
floor=44
for y in range(floor,H):
    for x in range(W): bg.putpixel((x,y),(70,58,96,255) if y>floor else (110,94,140,255))
gap=10; total=sum(s.width for _,s in chars)+gap*3; x=(W-total)//2
for name,s in chars:
    sy=floor-s.height+2
    for dx in range(3,s.width-3):  # shadow
        bg.putpixel((x+dx,floor+1),(50,40,72,255))
    bg.alpha_composite(s,(x,sy))
    tw=len(name)*4-1; tx=x+(s.width-tw)//2
    for i,chh in enumerate(name):
        for yy,row in enumerate(FONT[chh]):
            for xx,p in enumerate(row):
                if p=='#': bg.putpixel((tx+i*4+xx,floor+6+yy),(255,244,230,255))
    x+=s.width+gap
bg.save("group_1x.png"); bg.resize((W*8,H*8),Image.NEAREST).save("group_8x.png")
print("ok")
