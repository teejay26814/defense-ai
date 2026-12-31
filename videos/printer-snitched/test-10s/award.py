from PIL import Image, ImageDraw, ImageFont
F=lambda n,s: ImageFont.truetype(f'/usr/share/fonts/truetype/liberation/Liberation{n}.ttf',s); im=Image.new('RGB',(1080,720),(150,138,112)); d=ImageDraw.Draw(im); d.rectangle((36,36,1044,684),outline=(84,56,14),width=12); d.rectangle((60,60,1020,660),outline=(84,56,14),width=4)
for t,y,f,c in (('INTEGRITY',190,F('Serif-Bold',150),(8,10,24)),('AWARD',335,F('Serif-Bold',150),(8,10,24)),('Mr Cole',480,F('Serif-BoldItalic',92),(70,8,10))): d.text((540,y),t,font=f,fill=c,anchor='mm')
d.ellipse((490,545,590,645),fill=(190,142,48)); d.ellipse((508,563,572,627),outline=(240,214,140),width=6); im.save('/tmp/claude-0/s/858827397796/scratchpad/b3/out/award.png')
