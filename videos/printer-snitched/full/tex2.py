from PIL import Image, ImageDraw, ImageFont, ImageFilter; import numpy as np
O='/tmp/claude-0/s/858827397796/scratchpad/b3/out/'; F=lambda n,s: ImageFont.truetype(f'/usr/share/fonts/truetype/liberation/Liberation{n}.ttf',s)
# evidence card
im=Image.new('RGB',(1200,800),(236,234,226)); d=ImageDraw.Draw(im); d.rectangle((0,0,1200,130),fill=(24,40,78)); d.text((600,66),'FINGERPRINTS',font=F('Sans-Bold',88),fill=(240,242,248),anchor='mm')
for i in range(5): d.rectangle((50+i*224,190,250+i*224,440),outline=(70,76,92),width=6)
d.text((600,600),'NONE FOUND',font=F('Sans-Bold',150),fill=(196,24,20),anchor='mm'); d.rectangle((60,500,1140,700),outline=(196,24,20),width=12); im.save(O+'card.png')
# three other printed pages, and a plain blue printer screen
for k in range(3):
    im=Image.new('RGB',(1488,2105),(246,246,243)); d=ImageDraw.Draw(im); r=np.random.default_rng(k); y=200
    if k==0:
        d.text((120,y),'Invoice',font=F('Sans-Bold',120),fill=(16,20,34)); y+=260
        for i in range(9): d.rectangle((120,y,120+int(r.integers(300,700)),y+34),fill=(70,76,90)); d.rectangle((1100,y,1330,y+34),fill=(70,76,90)); y+=120
    elif k==1:
        d.text((120,y),'Dear all,',font=F('Serif-Bold',110),fill=(16,20,34)); y+=240
        for i in range(15): d.rectangle((120,y,int(r.integers(900,1360)),y+30),fill=(80,84,96)); y+=92
    else:
        d.text((120,y),'Report',font=F('Sans-Bold',120),fill=(16,20,34)); y+=260
        for i,h in enumerate((420,640,300,760,560)): d.rectangle((160+i*240,1500-h,330+i*240,1500),fill=((40,92,170),(200,84,40))[i%2])
        d.line((120,1500,1370,1500),fill=(20,24,34),width=8)
    im.save(O+f'pg{k}.png')
im=Image.new('RGB',(512,300),(8,22,46)); d=ImageDraw.Draw(im); d.text((256,110),'Printing',font=F('Sans-Bold',84),fill=(190,220,255),anchor='mm'); d.rounded_rectangle((56,190,456,226),18,fill=(30,60,110)); d.rounded_rectangle((56,190,330,226),18,fill=(110,190,255)); im.save(O+'screenb.png')
# the printer 'talking': three yellow dots
for i in range(4):
    im=Image.new('RGB',(512,300),(8,14,26)); d=ImageDraw.Draw(im)
    for j in range(3): on=j<i; x=136+j*120; R=44 if on else 26; d.ellipse((x-R,150-R,x+R,150+R),fill=(255,206,20) if on else (92,74,16))
    im.save(O+f'scr{i}.png')
# the same city by day
a=np.asarray(Image.open(O+'city.png').convert('RGB')).astype('f')/255; h,w=a.shape[:2]; lum=a.max(2); rng=np.random.default_rng(3); C=np.zeros((1200,2400,3),'f'); g=np.linspace(0,1,1200)[:,None,None]; C[:]=np.array([.36,.56,.86])*(1-g)+np.array([.80,.87,.93])*g
for dim,hh,cc in ((.35,820,(.62,.71,.82)),(1,560,(.42,.50,.61))):
    x=-30
    while x<2400:
        ww=int(rng.integers(90,210)); H=int(hh*rng.uniform(.55,1.25)); y0=max(0,1200-H); x0=max(0,x); s=rng.uniform(.88,1.08); C[y0:,x0:x+ww]=np.array(cc)*s; st=int(rng.integers(15,22)); rng.random()
        for yy in range(y0+14,1190,st): C[yy:yy+8,x0+8:max(x0+8,min(2395,x+ww-8))]*=.80
        x+=ww+int(rng.integers(0,26))
im=Image.fromarray((np.clip(C,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(2)); im.save(O+'cityday.png')

random=__import__('random'); random.seed(4); G=[[random.random()<.36 for x in range(8)] for y in range(6)]; im=Image.new('L',(1488,2105),0); d=ImageDraw.Draw(im); s=78
for by in range(0,2105,s*7):
    for bx in range(0,1488,s*9):
        for j,r in enumerate(G):
            for i,v in enumerate(r):
                if v or (j==0 and i%2==0): x,y=bx+i*s+34,by+j*s+34; d.ellipse((x-15,y-15,x+15,y+15),fill=255)
im.save(O+'dots2.png')
