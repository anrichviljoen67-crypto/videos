"""Music and effects, all synthesised. python sound.py [episode]  Reads epN/timing.json, narration.wav and score.py, writes epN/audio/mix.wav"""
import sys, json, numpy as np, soundfile as sf, pyloudnorm as pyln
from pathlib import Path
from scipy.signal import butter, sosfilt, fftconvolve, sosfiltfilt
P=Path(__file__).parent/("ep"+(sys.argv[1] if len(sys.argv)>1 else "1")); SR=48000; T=json.load(open(P/"timing.json")); TOT=T["total"]; N=int(TOT*SR); rng=np.random.default_rng(7)
LN={l["id"]:l for l in T["lines"]}; w=lambda i,k=0: LN[i]["words"][k]["s"]
mus=np.zeros((N,2)); fx=np.zeros((N,2)); wet=np.zeros((N,2))
def put(b,t,a,g=1,pan=0,rv=0):
    i=int(t*SR); 
    if i<0: a=a[-i:]; i=0
    a=a[:max(0,N-i)]; s=np.stack([a*np.cos((pan+1)*np.pi/4),a*np.sin((pan+1)*np.pi/4)],1)*g*1.2; b[i:i+len(a)]+=s
    if rv: wet[i:i+len(a)]+=s*rv
tt=lambda d: np.arange(int(d*SR))/SR
nz=lambda d: rng.standard_normal(int(d*SR))
def bp(x,lo,hi): return sosfilt(butter(2,[lo,min(hi,23000)],"band",fs=SR,output="sos"),x)
def lp(x,f): return sosfilt(butter(2,f,"low",fs=SR,output="sos"),x)
env=lambda t,a,d: np.minimum(1,t/a)*np.exp(-t/d)
hz=lambda m: 440*2**((m-69)/12)
def kick(d=.5,f=48): t=tt(d); return np.sin(2*np.pi*(f*t+30*.03*(1-np.exp(-t/.03))*3))*np.exp(-t/.16)
def taiko(f=70): t=tt(.7); return (np.sin(2*np.pi*(f*t+4*(1-np.exp(-t/.04))))*np.exp(-t/.2)+.35*lp(nz(.7),900)*np.exp(-t/.05))
def hat(): t=tt(.07); return bp(nz(.07),7000,14000)*np.exp(-t/.015)
def snare(): t=tt(.25); return bp(nz(.25),900,7000)*np.exp(-t/.06)+.5*np.sin(2*np.pi*190*t)*np.exp(-t/.05)
def pluck(m,d=.5): t=tt(d); f=hz(m); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+k*4))/k for k in range(1,7))*np.minimum(1,t/.003)
def bass(m,d=.22): t=tt(d); f=hz(m); x=np.tanh(2.2*sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9))); return lp(x,700)*np.minimum(1,t/.005)*np.minimum(1,(d-t)/.03)
def pad(ms,d,br=1400): 
    t=tt(d); x=sum(sum(np.sin(2*np.pi*hz(m)*(1+dt)*k*t+rng.random()*6)/k**1.3 for k in range(1,7)) for m in ms for dt in(-.003,0,.0035)); e=np.minimum(1,t/min(.6,d/3))*np.minimum(1,(d-t)/min(.7,d/3)); return lp(x,br)*e/len(ms)/2
def choir(ms,d):
    t=tt(d); x=sum(sum(np.sin(2*np.pi*hz(m)*k*t+1.2*np.sin(2*np.pi*5*t+m))/k for k in range(1,12)) for m in ms); x=bp(x,500,1100)+.6*bp(x,2300,3000)+.4*lp(x,400); return x*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.4)/len(ms)
def boom(d=1.6,f=38): t=tt(d); return np.tanh(1.6*np.sin(2*np.pi*(f*t+8*(1-np.exp(-t/.08))))*np.exp(-t/.45))+.4*lp(nz(d),400)*np.exp(-t/.18)
def clang(f=620,d=1.3): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t+r)*np.exp(-t/(q)) for r,a,q in((1,.6,.4),(1.51,.7,.5),(2.34,.8,.35),(3.17,.6,.25),(4.43,.5,.18),(6.1,.4,.1)))*.4+.7*bp(nz(d),3000,12000)*np.exp(-t/.018)
def whoosh(d=.35,lo=400,hi=3200):
    t=tt(d); x=nz(d); e=np.sin(np.pi*np.clip(t/d,0,1))**2; k=(t/d); a=bp(x,lo,lo*2.5); b=bp(x,hi*.5,hi*1.6); return (a*(1-k)+b*k)*e*1.6
def crunch(d=.9,n=26): 
    x=np.zeros(int(d*SR)); 
    for i in range(n):
        s=int(rng.random()**1.8*d*.8*SR); q=.03+.08*rng.random(); g=bp(nz(q),200+rng.random()*900,2500+rng.random()*3000)*np.exp(-tt(q)/.02); x[s:s+len(g)]+=g[:len(x)-s]*(.4+rng.random())
    return x*.7
def bellt(f=220,d=3): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((.5,.5,2),(1,.8,1.4),(1.19,.6,1.1),(1.5,.4,.9),(2,.7,.7),(2.74,.4,.4),(4.07,.25,.2)))*.4
def riser(d): t=tt(d); k=t/d; return (bp(nz(d),600,9000)*k**2.5*.5+np.sin(2*np.pi*np.cumsum(90+700*k**2)/SR)*k**2*.35)
def hum(d,f=55): t=tt(d); return np.tanh(2*(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.01*t)+.4*np.sin(2*np.pi*f*3.02*t+np.sin(2*np.pi*6*t))))*np.sin(np.pi*np.clip(t/d,0,1))**.7*.5
def shimmer(d=1.0,m=86): return sum(np.pad(pluck(m+q,.6),(int(i*.045*SR),0))[:int(d*SR)] if int(i*.045*SR)+int(.6*SR)>=int(d*SR) else np.pad(pluck(m+q,.6),(int(i*.045*SR),int(d*SR)-int(i*.045*SR)-int(.6*SR))) for i,q in enumerate((0,3,7,12,15,19)))*.3
def beat2(): t=tt(.6); a=np.sin(2*np.pi*52*t)*np.exp(-t/.07); b=np.roll(a,int(.15*SR)); b[:int(.15*SR)]=0; return a+.7*b
# ---------- music: D minor, 144 bpm
B=60/144; ROOT=[38,38,34,36]; CH=[[62,65,69],[62,65,69],[58,62,65],[60,64,67]]
def drive(a,b,lv=1,drums=1,arp=1):
    t=a; i=0
    while t<b-.05:
        bar=(i//16)%4; r=ROOT[bar]; s=i%16
        if s%2==0 or s in(3,11): put(mus,t,bass(r-(0 if s%8 else 0),.16),.30*lv)
        if drums:
            if s in(0,6,10): put(mus,t,taiko(68),.75*lv*drums,0,.15)
            if s in(4,12): put(mus,t,snare(),.42*lv*drums,.1,.12); 
            if s in(3,14,15): put(mus,t,taiko(105),.38*lv*drums,(-1)**i*.4,.15)
            if s%2==0: put(mus,t,hat(),.13*lv*drums,(-1)**(i//2)*.3)
        if arp and s%2==0: c=CH[bar]; put(mus,t,pluck(c[(i//2)%3]+(12 if (i//2)%4==3 else 0),.4),.16*lv*arp,np.sin(i)*.5,.35)
        if s==0 and lv>.6: put(mus,t,choir([r+24,r+31],min(16*B/4,b-t)),.10*lv,0,.5)
        t+=B/4; i+=1
def hit(t,g=1,f=620,big=0): put(fx,t,clang(f),.5*g,rng.uniform(-.3,.3),.35); put(fx,t,boom(1.0,45),.55*g); 
exec(compile(open(P/"score.py").read(),str(P/"score.py"),"exec"))
# reverb
d=2.2; ir=np.stack([lp(nz(d),6000)*np.exp(-tt(d)/.5) for _ in range(2)],1); ir/=np.sqrt((ir**2).sum(0)); W=np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in range(2)],1)
# voice
v,_=sf.read(P/"audio/narration.wav"); v=np.pad(v,(0,max(0,N-len(v))))[:N]; v=sosfilt(butter(2,75,"high",fs=SR,output="sos"),v); seg=np.zeros(N)
for q in T["lines"]:
    if q["voice"]!="af_heart": a,b=int(q["start"]*SR)-500,int(q["end"]*SR)+2000; seg[a:b]=v[a:b]
vr=np.stack([fftconvolve(seg,ir[:,c])[:N] for c in range(2)],1)*.55
V=np.stack([v,v],1)+vr
ev=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,"same")); act=np.clip(ev/.03,0,1); k=int(.09*SR); act=np.convolve(act,np.hanning(k)/np.hanning(k).sum(),"same")
bed=mus*.62*(1-.52*act)[:,None]+(fx*.62+W*.35)*(1-.38*act)[:,None]
rms=lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
m=act>.8; vl=rms(V[m]); bl=rms(bed[m]); need=vl-11; 
if bl>need: bed*=10**((need-bl)/20)
print("voice over music+fx while speaking: %.1f dB"%(vl-rms(bed[m])))
x=V+bed; x[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]
mt=pyln.Meter(SR)
from scipy.ndimage import maximum_filter1d, uniform_filter1d
for _ in range(4):
    x*=10**((-14-mt.integrated_loudness(x))/20); pk=maximum_filter1d(np.abs(x).max(1),481); g=np.minimum(1,.74/np.maximum(pk,1e-6)); g=uniform_filter1d(g,481); x=x*g[:,None]
x=np.clip(x,-.78,.78)   # leaves room for the peaks that AAC adds
print("loudness %.1f LUFS, peak %.2f dBFS"%(mt.integrated_loudness(x),20*np.log10(np.abs(x).max())))
sf.write(P/"audio/mix.wav",x,SR,subtype="PCM_24")
