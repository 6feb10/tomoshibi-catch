import sys,base64,io; sys.path.insert(0,'.')
import anim_lib as P
from PIL import Image
src=open('big.py').read().split('FONT=')[0]
src=src.replace('def blush(c): c.grid(11,20,["CC"]); c.grid(28,20,["CC"])','def blush(c): c.grid(13,20,["CC"]); c.grid(26,20,["CC"])')
N={}; exec(src,N)
names=[('claude',N['claude'],P.claude),('gpt',N['gpt'],P.gpt),('gem',N['gem'],P.gem),('grok',N['grok'],P.grok)]
sheet=Image.new('RGBA',(40*9,56*4),(0,0,0,0))
for r,(n,neu,pose) in enumerate(names):
    sheet.paste(neu(),(0,r*56))
    for f in range(8): sheet.paste(pose(f),((f+1)*40,r*56))
sheet.save('sheet.png')
b=io.BytesIO(); sheet.save(b,'PNG',optimize=True)
open('sheet.b64','w').write(base64.b64encode(b.getvalue()).decode()); print(len(b.getvalue()))
sheet.resize((360*3,224*3),Image.NEAREST).save('sheet_3x.png')
