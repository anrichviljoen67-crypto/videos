"""Music and effects, all synthesised. Reads ep1/timing.json + narration.wav, writes ep1/audio/mix.wav"""
import json, numpy as np, soundfile as sf, pyloudnorm as pyln
from pathlib import Path
from scipy.signal import butter, sosfilt, fftconvolve, sosfiltfilt
P=Path(__file__).parent/"ep1"; SR=48000; T=json.load(open(P/"timing.json")); TOT=T["total"]; N=int(TOT*SR); rng=np.random.default_rng(7)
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
t0=w("forgot",0); ttl=LN["forgot"]["end"]+.02+.22
drive(0,6.5,.9); drive(6.55,10.1,.6,.45); drive(10.2,14.0,1.0); put(mus,14.0,pad([50,57,62,65],2.6),.35,0,.4)
drive(w("swings",1),27.2,1.05); drive(28.02,31.0,1.05); 
put(mus,31.0,pad([38,50,57,60],3.2),.42,0,.3); put(mus,34.0,pad([38,50,56,62],3.6),.42,0,.3)
for q in np.arange(31.1,37.6,B*2): put(mus,q,kick(),.42); put(mus,q+B,hat(),.08,.4)
drive(37.7,40.0,.85,.8); put(mus,40.0,choir([62,65,69,74],1.6),.16,0,.8); put(mus,41.6,pad([50,57,62,65],3.0),.4,0,.4)
for q in np.arange(41.7,44.4,B): put(mus,q,taiko(68),.36,0,.2)
# after the bells stop: almost nothing, then a music box
put(mus,46.9,pad([38,45,51],6.0,700),.42,0,.6); put(mus,52.6,pad([38,44,50],5.0,800),.42,0,.6); put(mus,57.4,pad([37,44,49,52],3.6,900),.45,0,.6)
for i,m in enumerate([86,81,77,80,86,84,77,75,74,81,77,80]): put(mus,47.2+i*.83,pluck(m,.9),.13,np.sin(i*2)*.6,.9)
drive(62.66,TOT-.05,.95,.9); put(mus,62.6,choir([50,57,62,65],2.2),.13,0,.8); put(mus,65.3,choir([48,55,60,64],3.0),.13,0,.8)
# ---------- effects, on the pictures
def hit(t,g=1,f=620,big=0): put(fx,t,clang(f),.5*g,rng.uniform(-.3,.3),.35); put(fx,t,boom(1.0,45),.55*g); 
put(fx,-.05,whoosh(.35),.7,-.3); hit(.20,1); put(fx,.2,crunch(),.4)
put(fx,w("nine",2),whoosh(.7,200,1400),.5,.2); put(fx,w("nine",7)-.05,whoosh(.7,150,1800),.95,-.4); put(fx,w("nine",10),boom(1.8),.95,0,.3); put(fx,w("nine",10),crunch(1.1,40),.5); put(fx,w("nine",10),clang(300,1.6),.4,.2,.5)
put(fx,w("steel",2),hum(.9,65),.35); put(fx,w("steel",3),whoosh(.4,1500,6000),.35,.4); hit(w("steel",7),1,700)
for i in range(5): put(fx,w("secret",4)+i*.13,bp(nz(.16),1500,6000)*np.hanning(int(.16*SR)),.3,(-1)**i*.7,.6)
put(fx,w("secret",5),hum(.8,50),.4)
put(fx,w("small",1)+.12,shimmer(.8,91),.55,.2,.3); put(fx,w("small",3)+.02,(lambda t:np.sin(2*np.pi*(330+60*np.sin(2*np.pi*17*t)*np.exp(-t/.2))*t)*np.exp(-t/.18))(tt(.6)),.32,0,.2)
for i in range(4): put(fx,w("cake",1)+i*.22,crunch(.16,7),.42,(-1)**i*.2)
put(fx,w("cake",5),(lambda t:np.sin(2*np.pi*np.cumsum(420-150*t/.6)/SR)*np.sin(np.pi*t/.6))(tt(.6)),.13,0,.5)
put(fx,w("dark",1),hum(.7,46),.55); put(fx,w("dark",2)+.05,whoosh(.35),.7); put(fx,w("dark",2)+.33,boom(1.6),1,0,.3); put(fx,w("dark",2)+.33,crunch(1.1,46),.7); put(fx,w("dark",2)+.33,clang(480),.35)
put(fx,w("mine",1),hum(.6,55),.5); put(fx,w("mine",3)-.1,riser(1.0),.35); put(fx,w("mine",3)+.05,whoosh(1.4,120,1500),.7,0,.4); put(fx,w("mine",6),bellt(110,3),.5,0,.5)
put(fx,ttl-.22,whoosh(.3,900,7000),.9,-.4); put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.1,shimmer(.9,86),.3,0,.8)
put(fx,17.75,whoosh(2.8,250,2600),.95,0,.1); put(fx,19.4,riser(1.05),.4); land=w("name",1)+.04; put(fx,land,boom(2.0,34),1.2,0,.35); put(fx,land,crunch(1.3,60),.8)
put(fx,w("name",6)+.02,shimmer(1,93),.5,.1,.6); put(fx,w("name",8),crunch(.6),.55); put(fx,w("name",8)+.05,clang(260,1.6),.45,0,.5); put(fx,w("name",8),hum(.8,60),.4)
put(fx,w("swings",1),whoosh(.4,300,1500),.5); put(fx,w("swings",2)+.08,whoosh(.3,500,5000),1.1,.3); put(fx,w("bell",1)-.05,whoosh(.65,150,1500),1,-.4); put(fx,w("bell",3)+.05,whoosh(.35,600,6000),1.2,.4)
cut=w("bell",5)-.08; put(fx,cut,clang(420,2.2),.65,0,.6); put(fx,cut,boom(1.2),.8); put(fx,cut+.4,lp(nz(1.6),500)*np.linspace(0,1,int(1.6*SR)),.35); put(fx,cut+1.3,boom(2.2,32),1.1,.2,.4); put(fx,cut+1.3,crunch(1.6,80),.75,.2,.3); put(fx,cut+1.35,bellt(165,2.2),.5,.3,.5)
for i in range(4): put(fx,w("fast",1)+.08+i*.17,whoosh(.17,500,4500),.6,(-1)**i*.6)
f4=w("fast",4)-.04
for i,(h,f) in enumerate(((.08,640),(.30,760),(.52,560))): hit(f4+h,.85,f)
for i in range(3): put(fx,w("fast",6)+i*.3,bp(nz(.28),250,1600)*np.hanning(int(.28*SR)),.55)
put(fx,w("oneway",1),hum(1.0,48),.35); 
for i in range(4): put(fx,w("oneway",5)+.1+i*.25,crunch(.15,6),.45,(-1)**i*.4,.3)
put(fx,w("aloud",0)-.05,whoosh(.35),.8,-.4); put(fx,w("aloud",0)+.13,boom(1),.7); put(fx,w("aloud",0)+.13,crunch(.7),.5); put(fx,w("aloud",3),whoosh(.9,900,3500),.22,-.5,.8)
put(fx,w("medal",2)+.35,shimmer(.8,88),.4,.2,.5); 
for i in range(8): put(fx,w("medal",7)+i*.07,hat(),.25*rng.random()+.1,.3)
put(fx,w("giant",1)+.1,whoosh(.3),.7); put(fx,w("giant",4)+.22,boom(1.8,30),1.1,0,.4); put(fx,w("giant",6),boom(1.2,42),.9,0,.5); put(fx,w("giant",6),clang(240,2),.35,0,.8)
for i in range(4): put(fx,w("giant",6)+.12+i*.16,taiko(90),.35,(-1)**i*.3)
for i in range(3): put(fx,w("dust",1)+i*.15,crunch(.18,9),.6,(-1)**i*.4)
d5=w("dust",5)-.02; put(fx,d5,clang(980,2),.6,0,.8); put(fx,d5,boom(1.4),.8); put(fx,d5,bp(nz(1.3),3500,12000)*np.exp(-tt(1.3)/.35),.28,0,.5); put(fx,d5+.05,shimmer(1,90),.4,0,.8)
for i in range(6): put(fx,w("eight",1)+i*.14,taiko(130)[:int(.12*SR)],.22,(-1)**i*.6)
for i in range(4): put(fx,w("eight",5)+i*.15,bp(nz(.3),1500,6000)*np.hanning(int(.3*SR)),.24,(-1)**i*.7,.7)
stop=w("bells",6); 
for i in range(4):
    a=bellt(196 if i%2 else 233,3); q=w("bells",0)+i*.36; a=a[:max(0,int((stop-q)*SR))]; 
    if len(a): a[-min(400,len(a)):]*=np.linspace(1,0,min(400,len(a))); put(fx,q,a,.5,(-1)**i*.5)
put(fx,stop,hat(),.5); put(fx,stop+.1,bp(nz(14.5),250,700)*.5*(1+.5*np.sin(2*np.pi*.3*tt(14.5))),.10)
for i in range(3): put(fx,w("comes",1)+i*.6,taiko(80),.3,-.5+i*.4,.9)
put(fx,w("comes",6)+.22,boom(1.6,36),1,0,.6); put(fx,w("comes",6)+.22,crunch(.8),.5)
put(fx,w("conf",1),choir([74,75,81],1.8),.10,0,1); put(fx,w("conf",1)+.1,bellt(523,2),.2,.3,.9); put(fx,w("conf",6),shimmer(1,95),.2,.4,.9)
for q in np.arange(w("conf",9)-.05,w("nosword",1)+.1,1/1.9): put(fx,q,beat2(),1.0,0,.2)
put(fx,w("nosword",1),whoosh(.8,300,1500),.35,0,.5)
for i in range(5): put(fx,w("nosword",5)+.12+i*.07,clang(700+i*90,.7),.2,(-1)**i*.6,.3)
for q in np.arange(w("ear",1),w("ear",8),1/1.9): put(fx,q,beat2(),.8,0,.2)
put(fx,w("ear",1),hum(2.0,58),.28); put(fx,w("ear",11)-.05,riser(.4),.4); put(fx,w("ear",12)+.1,choir([73,74,80,86],1.2),.18,0,1); put(fx,w("ear",12)+.1,boom(1.4,40),.8,0,.5)
g0=w("dunno",4)+.42; put(fx,g0,riser(w("grows",2)+.12-g0),.8); put(fx,g0,hum(1.0,50),.7); gr=w("grows",2)+.12; put(fx,gr,boom(2.4,30),1.3,0,.5); put(fx,gr,clang(180,2.6),.6,0,.8); put(fx,gr,crunch(1.4,60),.6); put(fx,gr,whoosh(1.2,150,2200),.9)
put(fx,w("vote",5)-.05,taiko(90),.7,0,.4); put(fx,w("vote",9),taiko(110),.7,0,.4); put(fx,w("before",1)-.1,boom(1.0),.6,0,.4); put(fx,w("before",3),clang(520,1.2),.35,0,.6)
put(fx,TOT-.5,riser(.48),.45)
# rain bed (stops when the bells stop, returns with the sword)
rb=bp(nz(TOT)[:N],1200,9000); e=np.ones(N); t=np.arange(N)/SR; e[(t>stop)&(t<gr)]=0; e[(t>ttl-.3)&(t<land)]=.2; e=np.convolve(e,np.ones(2400)/2400,"same"); put(fx,0,rb*e,.035)
# reverb
d=2.2; ir=np.stack([lp(nz(d),6000)*np.exp(-tt(d)/.5) for _ in range(2)],1); ir/=np.sqrt((ir**2).sum(0)); W=np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in range(2)],1)
# voice
v,_=sf.read(P/"audio/narration.wav"); v=np.pad(v,(0,max(0,N-len(v))))[:N]; v=sosfilt(butter(2,75,"high",fs=SR,output="sos"),v); q=LN["queen"]; a,b=int(q["start"]*SR)-500,int(q["end"]*SR)+2000; seg=np.zeros(N); seg[a:b]=v[a:b]; vr=np.stack([fftconvolve(seg,ir[:,c])[:N] for c in range(2)],1)*.55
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
    x*=10**((-14-mt.integrated_loudness(x))/20); pk=maximum_filter1d(np.abs(x).max(1),481); g=np.minimum(1,.84/np.maximum(pk,1e-6)); g=uniform_filter1d(g,481); x=x*g[:,None]
x=np.clip(x,-.87,.87)
print("loudness %.1f LUFS, peak %.2f dBFS"%(mt.integrated_loudness(x),20*np.log10(np.abs(x).max())))
sf.write(P/"audio/mix.wav",x,SR,subtype="PCM_24")
