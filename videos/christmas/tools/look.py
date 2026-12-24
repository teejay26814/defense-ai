import sys; from paint import *; from people import *
s,c=new(1700,900,False); c.set_source_rgb(.88,.84,.74); c.paint(); runner(c,200,500,1.3,.9,1,-.1); lean(c,480,500,1.3,1); crouch(c,650,700,1.6); crouch(c,1000,700,1.6,1,shut=1); crouch(c,1560,700,1.6,.3,-1,True); hand(c,1300,150,1.5)
robed(c,700,300,.9,hexc('7a4a3a'),hexc('c9a26a'),1,.4,.5,True); robed(c,1050,300,.9,hexc('3d5a80'),hexc('e6dcc6'),-1,.6,.5)
cv2.imwrite(sys.argv[1],arr(s)[...,:3])
