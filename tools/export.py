"""Write ../assets/sprites.png: one row per character (40x56 each), column 0 = neutral, columns 1-8 = pose animation."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import anim_lib as P
from PIL import Image
src=open('big.py').read().split('FONT=')[0]
src=src.replace('def blush(c): c.grid(11,20,["CC"]); c.grid(28,20,["CC"])','def blush(c): c.grid(13,20,["CC"]); c.grid(26,20,["CC"])')
N={}; exec(src,N)
names=[('claude',N['claude'],P.claude),('gpt',N['gpt'],P.gpt),('gem',N['gem'],P.gem),('grok',N['grok'],P.grok),
       ('mochi',lambda:P.mochi(0,neutral=True),P.mochi),
       ('otaku',lambda:P.otaku(0,neutral=True),P.otaku)]   # story mode only (row 5)
sheet=Image.new('RGBA',(40*9,56*len(names)),(0,0,0,0))
for r,(n,neu,pose) in enumerate(names):
    sheet.paste(neu(),(0,r*56))
    for f in range(8): sheet.paste(pose(f),((f+1)*40,r*56))
sheet.save('../assets/sprites.png',optimize=True); print('wrote ../assets/sprites.png',sheet.size)
