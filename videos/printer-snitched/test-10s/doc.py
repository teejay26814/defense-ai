from PIL import Image, ImageDraw, ImageFont; import glob, os, sys
sys.path.insert(0,'/tmp/claude-0/s/858827397796/scratchpad/b3/src'); from plan import *
O='/tmp/claude-0/s/858827397796/scratchpad/b3/out/'; os.makedirs(O+'doc',exist_ok=True); L=lambda n,s: ImageFont.truetype(f'/usr/share/fonts/truetype/liberation/Liberation{n}.ttf',s)
def page(cur=False,name=0,sig=0,typed=999):
    im=Image.new('RGB',(1500,900),(34,40,54)); d=ImageDraw.Draw(im); d.rectangle((0,0,1500,56),fill=(22,26,36)); [d.ellipse((24+i*34,18,44+i*34,38),fill=c) for i,c in enumerate(((236,95,87),(245,190,79),(98,196,85)))]; d.text((750,28),'Untitled letter',font=L('Sans-Regular',26),fill=(170,178,196),anchor='mm')
    d.rectangle((170,96,1330,900),fill=(236,239,244)); f=L('Sans-Bold',50); g=L('Sans-Regular',46); ink=(24,28,40); d.text((250,150),'To:',font=f,fill=(110,118,136)); d.text((420,150),'The Director',font=f,fill=ink); d.text((250,236),'From:',font=f,fill=(110,118,136))
    if name: d.rounded_rectangle((406,222,1010,302),10,outline=(226,60,50),width=int(7*name) or 1)
    if cur: d.rectangle((426,234,432,292),fill=ink)
    d.line((250,336,1250,336),fill=(196,202,214),width=3); T=['Mr Cole is stealing from this','company. Check the March invoices.','All of them.']; n=typed; y=372
    for t in T: d.text((250,y),t[:max(0,n)],font=g,fill=ink); n-=len(t); y+=72
    d.text((250,664),'Signed:',font=f,fill=(110,118,136)); d.line((470,722,1130,722),fill=(90,98,116),width=5)
    if sig: d.rounded_rectangle((440,626,1160,752),10,outline=(226,60,50),width=int(7*sig) or 1)
    return im
page(typed=48).save(O+'doc.png')
e=lambda x: max(0,min(1,x))
for q in range(SHOTS['S3'][0],SHOTS['S3'][1]+1): page((q//8)%2==0,e((q-SHOTS['S3'][0]-3)/4),e((q-QS)/4)).save(O+f'doc/d{q:04d}.png')
