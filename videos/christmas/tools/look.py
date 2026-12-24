import sys; from paint import *; from people import *
s,c=new(1700,1000,False); c.set_source_rgb(.72,.68,.6); c.paint(); Y=hexc('d59a35'); D=hexc('34435e')
crouch(c,120,420,1.3,.2,1,False,0,.5,0,0,(Y,D),True); crouch(c,430,420,1.3,.4,1,False,0,.5,0,0,(hexc('3a4152'),hexc('2c3140'))); lean(c,760,380,1.1,1,gown=hexc('a8413f'),long=True)
behind(c,950,480,1,hexc('f3ead6'),.8,True,(.25,-.8)); behind(c,1130,480,.85,Y,.8,False,(.8,-.2),True,D); openhand(c,1420,150,1.4,hexc('f3ead6'))
serpent(c,[(1250,420),(1330,360),(1400,430),(1480,470),(1560,400),(1530,300),(1440,260)],46,hexc('5d6b35'),hexc('333d22'),1)
c.translate(-200,-520); shroud(c); c.translate(560,0); shroud(c,0,True)
cv2.imwrite(sys.argv[1],arr(s)[...,:3])
