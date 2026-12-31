from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, glob, sys, random
O='/tmp/claude-0/s/858827397796/scratchpad/b3/out/'
def ft(p,s): return ImageFont.truetype(p,s)
MONO=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Mono-Regular' in f or 'DejaVuSansMono.ttf' in f][0]; SANS=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Sans-Bold.ttf' in f][0]
W,H=1488,2105; im=Image.new('RGB',(W,H),(246,246,243)); d=ImageDraw.Draw(im); f=ft(MONO.replace('SansMono.ttf','SansMono-Bold.ttf'),66); y=210
for l in ['To the Director,','','Mr Cole is stealing from','this company.','','Check the March invoices.','All of them.','','I cannot tell you','who I am.']: d.text((120,y),l,font=f,fill=(10,10,16)); y+=104
im.save(O+'letter.png')
# the code: a small grid of dots, repeated over the whole page
random.seed(4); G=[[random.random()<.34 for x in range(10)] for y in range(7)]; dots=Image.new('L',(W,H),0); d=ImageDraw.Draw(dots); s=46
for by in range(0,H,s*9):
    for bx in range(0,W,s*12):
        for j,r in enumerate(G):
            for i,v in enumerate(r):
                if v or j==0 and i%2==0: x,y=bx+i*s+20,by+j*s+20; d.ellipse((x-9,y-9,x+9,y+9),fill=255)
dots.save(O+'dots.png')
# printer screen
im=Image.new('RGB',(512,300),(6,26,20)); d=ImageDraw.Draw(im); d.text((36,40),'1 page printed',font=ft(SANS,44),fill=(120,255,190)); d.text((36,120),'21:47',font=ft(SANS,120),fill=(190,255,225)); im.save(O+'screen.png')
# the city outside: a wall of small lit windows
rng=np.random.default_rng(3); C=np.zeros((1200,2400,3),'f'); C[:]=(.004,.007,.018); X=0
C+=np.linspace(0,1,1200)[:,None,None]**2*np.array([.03,.03,.05])
for layer,(dim,hh) in enumerate(((.35,820),(1,560))):
    x=-30
    while x<2400:
        w=int(rng.integers(90,210)); h=int(hh*rng.uniform(.55,1.25)); y0=max(0,1200-h); x0=max(0,x); C[y0:,x0:x+w]=np.array([.008,.011,.022])*dim; p=rng.uniform(.18,.5); st=int(rng.integers(13,20))
        for yy in range(y0+14,1190,st):
            for xx in range(x0+8,min(2395,x+w-8),st):
                if rng.random()<p: c=[(1,.62,.25),(1,.78,.45),(.75,.88,1)][rng.choice(3,p=[.5,.35,.15])]; C[yy:yy+7,xx:xx+6]=np.array(c)*rng.uniform(.25,1)*dim
        x+=w+int(rng.integers(0,26))
Image.fromarray((np.clip(C,0,1)**(1/2.2)*255).astype('u1')).save(O+'city.png')
