"""Trims long pauses in the deep take, then 7% quicker. Keeps the pauses that carry the story."""
import wave,numpy as np,subprocess
x=np.frombuffer(wave.open('v/charon.wav').readframes(-1),np.int16)/32768; n=240; e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); on=e>.007
idx=np.where(on)[0]; out=[]; pos=max(0,idx[0]-4); rep=[]
def lim(t):                       # longest pause allowed at this place, seconds
    for a,b,v in ((16.3,18.1,.95),(68.4,69.6,.85),(40,41.4,.75),(34.6,36.3,.7),(4,5,.32),(6.2,7.6,.38),(8.7,10.3,.6)):
        if a<=t<=b: return v
    return .5
for p,q in zip(idx[:-1],idx[1:]):
    g=(q-p)*.01
    if g>lim(p*.01+g/2)+.03:
        L=lim(p*.01+g/2); k=int(L*100/2); seg=x[pos*n:(p+k)*n].copy(); f=120; seg[-f:]*=np.linspace(1,0,f); seg[:f]*=np.linspace(0,1,f); out.append(seg); pos=q-k; rep.append((round(p*.01,1),round(g,2),L))
out.append(x[pos*n:(idx[-1]+30)*n]); y=np.concatenate(out); print(rep); print(len(x)/24000,len(y)/24000)
subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar','24000','-ac','1','-i','-','-af','aresample=48000,rubberband=tempo=1.07:pitch=1.0:formant=preserved,highpass=f=55,equalizer=f=110:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2,loudnorm=I=-16:TP=-2','-ar','48000','voice.wav'],input=(np.clip(y,-1,1)*32767).astype(np.int16).tobytes(),check=True)
