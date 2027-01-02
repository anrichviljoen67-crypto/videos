# played by sound.py. Music first, then effects placed on the pictures.
ttl=LN["back"]["end"]+.24; cut=w("smash",5)+.27; land=w("floors",5)+.19; pf=w("dust",0)+.29; TT=w("touch",4)+.2; clk=w("see",12)+.37; hh=w("swing",4)+.39; blk=w("fight",2)+.15; stop=w("tell",4)-.02; nochain=w("offer",5)+.5
def ring(p,t0,g=1): put(fx,t0,clang(620,1.6),.6*g,p,.6); put(fx,t0,clang(1180,1.0),.3*g,-p,.6); put(fx,t0,boom(1.0,44),.6*g,0,.3); put(fx,t0,crunch(.2,10),.4*g)
def links(t0,n=6,g=.16,d=.07):
    for i in range(n): put(fx,t0+i*d,clang(1500+rng.random()*900,.22),g,rng.uniform(-.7,.7),.3)
def bounce(a,b,lv=1):
    M=[74,None,77,81,None,79,77,None,74,None,72,74,77,None,74,None]; q=a; i=0
    while q<b-.05:
        m=M[i%16]
        if m: put(mus,q,pluck(m,.35),.26*lv,np.sin(i)*.4,.25)
        if i%4==0: put(mus,q,bass(38 if (i//8)%2==0 else 45,.2),.3*lv)
        if i%4==2: put(mus,q,hat(),.12*lv,.3)
        q+=B/2; i+=1
drive(0,w("back",0)-.05,1.08)
bounce(w("ears",0),w("ears",5),1.0); drive(w("ears",5),w("jump",2)+.3,1.0)
bounce(w("floors",0)-.05,land-.05,1.15)
put(mus,w("what",0),pad([38,45,50],2.0,900),.4,0,.4); bounce(w("told",0),w("both",4),.95)
put(mus,w("both",4),pad([46,53,58,62],2.6),.4,0,.5)
for i,m in enumerate([74,77,81,79,77,74,72]): put(mus,w("both",7)+i*.3,pluck(m,.9),.16,np.sin(i*2)*.5,.8)
bounce(w("ab",0),pf-.05,1.0)
put(mus,w("dark",0)-.1,pad([38,44,50],2.2,700),.5,0,.6); put(mus,w("there",0),pad([38,45,51,57],2.9,900),.5,0,.6); put(mus,w("there",0),choir([62,65,69,74],2.8),.15,0,.9)
for i,m in enumerate([86,81,77,80,86]): put(mus,w("there",0)+i*.5,pluck(m,.9),.13,np.sin(i*2)*.6,.9)
put(mus,w("save",0),pad([50,57,62,66],1.4),.42,0,.4); put(mus,w("lock",0)-.05,pad([37,44,50],2.0,800),.5,0,.6)
drive(w("fight",0)-.08,w("touch",0)-.02,1.12); put(mus,w("touch",0),pad([46,53,58,62],1.4),.45,0,.5)
put(mus,TT,pad([50,57,62,65],5.6),.45,0,.6); put(mus,TT,choir([62,65,69,74],5.4),.16,0,.9)
for i,m in enumerate([74,77,81,86,84,81,79,77,81,74,72]): put(mus,w("see",2)+i*.36,pluck(m,.9),.17,np.sin(i*2)*.5,.8)
put(mus,w("me",0)-.05,pad([38,41,45],1.4,500),.4,0,.6)
put(mus,w("offer",0),pad([46,53,58,62],2.8),.42,0,.5)
for i,m in enumerate([81,77,74,77,81,86]): put(mus,w("offer",0)+i*.42,pluck(m,.9),.15,np.sin(i*2)*.6,.9)
drive(w("cost",0)-.05,w("vote",0)-.1,.75,.6); drive(w("vote",0)-.05,stop,.95,.9); put(mus,w("vote",5),choir([50,57,62,65],2.0),.13,0,.8); put(mus,w("vote",10),choir([48,55,60,64],2.2),.13,0,.8)
put(mus,stop,pad([37,44,50],TOT-stop-.05,800),.55,0,.6)
# ---- the hook
put(fx,0,boom(1.0,42),.8,0,.3); put(fx,0,whoosh(.4),.5); links(.0,9,.24); put(fx,.05,hum(.9,54),.5)
put(fx,w("crown",3)+.12,whoosh(.25,300,2500),.4); put(fx,w("crown",6)+.15,shimmer(1.0,91),.5,.2,.6); put(fx,w("crown",6)+.06,boom(1.1,40),.5,0,.3)
links(w("swing",0),7,.2); put(fx,w("swing",0)+.32,whoosh(.45,250,3200),1.0,.4); put(fx,w("swing",0)+.57,hum(.5,60),.5)
put(fx,hh-.2,whoosh(.3,300,4000),1.0,-.4); put(fx,hh,boom(1.4,38),1.1,0,.3); put(fx,hh,crunch(.7,40),.9); put(fx,hh,clang(420,1.4),.5,0,.5)
put(fx,w("back",0)-.1,taiko(90),.6,0,.3); put(fx,w("back",0)+.02,shimmer(.7,93),.35,.3,.6)
rw=whoosh(ttl-w("back",1),400,6000)[::-1].copy(); put(fx,w("back",1),rw,.8,.2)
for i in range(9): put(fx,w("back",1)+i*.07,clang(500+i*120,.1),.12,(-1)**i*.5)
put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.15,taiko(80),.5,0,.3)
# ---- the roof
put(fx,w("ears",1),hum(1.3,54),.6); put(fx,w("ears",1),shimmer(.8,86),.35,.3,.5)
for i in range(4): put(fx,w("ears",6)+i*.17,bellt(1800+i*140,.6),.13,(-1)**i*.6,.5)
put(fx,w("ears",6),choir([73,74],1.0),.11,-.4,1)
for i in range(3): put(fx,w("fast",0)+i*.3,boom(1.1,36),.95,-.5+i*.4,.4); put(fx,w("fast",0)+i*.3,crunch(.2,8),.4,-.5+i*.4)
put(fx,w("fast",3)-.05,whoosh(.6,200,5000),1.0)
put(fx,w("smash",0)+.1,whoosh(1.2,90,900),1.0,-.5); put(fx,w("smash",1),hum(1.2,50),.7); put(fx,w("smash",2),riser(cut-w("smash",2)),.6)
put(fx,cut-.2,whoosh(.4,200,5000),1.1); put(fx,cut,boom(2.0,30),1.3,0,.4); put(fx,cut,clang(420,2.4),.8,0,.8); put(fx,cut,crunch(1.6,90),1.1)
put(fx,w("smash",8),boom(1.4,34),.9,0,.4); put(fx,w("smash",8),crunch(1.1,60),.8)
put(fx,w("jump",0),whoosh(.35,300,2500),.5); put(fx,w("jump",2)-.03,whoosh(1.0,200,4000),.9)
# ---- nine floors
fl=[w("floors",i) for i in(0,1,3,4)]
for i,q in enumerate(fl): put(fx,q-.06,crunch(.35,18),.75,(-1)**i*.2); put(fx,q-.06,taiko(100-i*8),.6,0,.2); put(fx,q+.04,whoosh(.4,300+i*80,3000),.6)
for i in range(3): put(fx,fl[0]+.12+i*.06,clang(900+i*230,.5),.2,.5,.4)
put(fx,fl[1]+.15,bellt(587,.8),.2,0,.6)
for i in range(5): put(fx,fl[2]+.05+i*.07,(lambda t:np.sin(2*np.pi*np.cumsum(500+900*t/.07)/SR)*np.sin(np.pi*t/.07))(tt(.07)),.22,rng.uniform(-.3,.6),.2)
put(fx,fl[2]+.3,(lambda t:np.sign(np.sin(2*np.pi*np.cumsum(420-500*t)/SR))*np.exp(-t/.07)*.35)(tt(.22)),.6,.4,.2)
put(fx,land,boom(1.7,34),1.2,0,.4); put(fx,land,crunch(.9,45),1.0); put(fx,land+.12,taiko(120),.6,.3,.2)
# ---- A and B
put(fx,w("told",2)+.05,whoosh(.3,400,3000),.4); put(fx,w("both",0)-.1,whoosh(.3,400,3000),.4,.4)
for i in range(5): put(fx,w("both",0)+i*.17,taiko(130)[:int(.1*SR)],.3,.4)
put(fx,w("both",4)+.25,taiko(80),.5,0,.3); put(fx,w("both",7),hum(1.0,54),.5)
for i,q in enumerate((w("ab",0)+.2,w("ab",3)-.02)): put(fx,q,bellt((1046,1318)[i],.9),.45,-.4+i*.8,.4); put(fx,q,taiko(110),.4,-.3+i*.6)
put(fx,pf,crunch(.9,60),.85); put(fx,pf,boom(1.4,44),.8,0,.3); put(fx,pf+.05,bp(nz(1.1),2500,9000)*np.exp(-tt(1.1)/.35),.45,0,.4)
# ---- the prisoner
for i in range(3): links(w("dark",0)-.03+i*.45,5,.24,.05)
put(fx,w("dark",0),bp(nz(1.2),200,1000)*np.hanning(int(1.2*SR)),.4,0,.6)
for q in np.arange(w("dark",3),w("save",0)-.1,1/1.9): put(fx,q,beat2(),.9,0,.2)
put(fx,w("dark",3)+.3,hum(1.0,58),.5); put(fx,w("there",0),shimmer(1.0,88),.55,0,.6); put(fx,w("there",0)-.03,boom(1.2,38),.7,0,.4); links(w("there",2)-.04,8,.26); put(fx,w("there",4)+.1,whoosh(.5,200,2800),.7,.3); put(fx,w("there",4)+.4,hum(.9,60),.55)
put(fx,w("save",0),shimmer(.7,93),.4,0,.4); put(fx,w("save",4)+.38,(lambda t:np.sin(2*np.pi*np.cumsum(480-260*t/.35)/SR)*np.sin(np.pi*t/.35))(tt(.35)),.2,0,.4)
put(fx,w("lock",0)-.1,boom(1.3,36),.7,0,.5); put(fx,w("lock",4)+.45,whoosh(.4,300,3000),.5); put(fx,w("lock",6),taiko(80),.7,0,.4)
# ---- the fight
links(w("fight",0),6,.18); put(fx,w("fight",0)+.12,whoosh(.35,250,3600),1.0,.3)
ring(.1,blk,1.1); put(fx,w("fight",4)+.12,whoosh(.3,300,4000),.8); ring(-.2,w("fight",4)+.35,1.0)
for i in range(4): put(fx,w("fight",7)-.04+i*.15,clang(1300+i*90,.35),.25,(-1)**i*.4,.3); put(fx,w("fight",7)-.04+i*.15,bp(nz(.15),2500,9000)*np.hanning(int(.15*SR)),.3)
for q in(w("same",0)+.28,w("same",0)+.89): put(fx,q-.2,whoosh(.28,300,4000),.7); ring(.2,q,.85)
for q in(w("same",4)+.30,w("same",4)+.90): put(fx,q,taiko(210)[:int(.12*SR)],.6,0,.3); put(fx,q,crunch(.05,5),.4)
put(fx,w("touch",0),riser(TT-w("touch",0)),.75); put(fx,w("touch",0),hum(1.2,58),.6)
put(fx,TT,bellt(523,3.0),.6,0,.9); put(fx,TT,bellt(784,3.0),.5,0,.9); put(fx,TT,boom(2.0,32),1.1,0,.5); put(fx,TT,shimmer(2.0,86),.7,0,.8)
# ---- one second
put(fx,w("see",5)+.05,shimmer(.7,91),.4,-.4,.6); put(fx,w("see",5)+.18,shimmer(.7,95),.4,.4,.6); put(fx,w("see",7),boom(1.3,38),.5,0,.5)
put(fx,w("see",9),clang(1500,.6),.25,0,.6); put(fx,w("see",9)+.3,crunch(.15,6),.3)
put(fx,clk-.25,bp(nz(.25),800,3000)*np.linspace(.3,1,int(.25*SR)),.4); put(fx,clk,taiko(150)[:int(.12*SR)],1.0,0,.7); put(fx,clk,clang(300,1.4),.6,0,.9); put(fx,clk,boom(1.6,34),1.0,0,.6)
put(fx,w("me",0)+.32,taiko(90),.6,0,.4); put(fx,w("me",0)+.05,clang(700,.7),.25,-.3,.5)
# ---- the offer
links(nochain,8,.3,.045); put(fx,nochain,crunch(.3,12),.7,.3); put(fx,nochain,clang(900,1.0),.5,.3,.6)
put(fx,w("cost",0)+.2,crunch(1.0,30),.5); put(fx,w("cost",0),hum(.9,54),.5); put(fx,w("cost",4),bp(nz(1.0),2500,9000)*np.hanning(SR),.35,0,.4)
for i in range(3): put(fx,w("cost",7)+i*.4,boom(1.2,36),.95,-.4+i*.4,.5); put(fx,w("cost",7)+i*.4,crunch(.3,12),.45); put(fx,w("cost",7)+.1+i*.4,bellt(1700+i*160,.6),.13,(-1)**i*.6,.5)
# ---- the vote
for q in np.arange(w("vote",0),w("vote",5)-.1,1/2.3): put(fx,q,beat2(),1.0,0,.2)
put(fx,w("vote",5)-.04,taiko(90),.7,0,.4); put(fx,w("vote",5),shimmer(1.0,86),.4,0,.6); put(fx,w("vote",10)-.04,taiko(110),.7,0,.4); put(fx,w("vote",10)+.05,whoosh(.35,300,3500),.8); put(fx,w("vote",10)+.26,taiko(130),.6,0,.2)
for i in range(2): put(fx,w("tell",2)-.02+i*.26,bellt(233,1.0),.6,0,.5)
put(fx,w("tell",2)+.45,bellt(180,.3),.5); put(fx,stop+.3,boom(1.6,30),1.1,0,.5); put(fx,stop+.55,boom(1.8,32),1.2,0,.5); put(fx,stop,whoosh(.8,120,2600),.8); put(fx,stop,riser(max(.3,TOT-stop-.05)),.6)
# rain falls only on the roof, and hangs still while the Confessor is near
rb=bp(nz(TOT)[:N],1200,9000); e=np.zeros(N); t=np.arange(N)/SR
for a,b in((w("ears",0),w("ears",6)-.1),(w("smash",0),w("jump",2))): e[(t>a)&(t<b)]=1
e=np.convolve(e,np.ones(2400)/2400,"same"); put(fx,0,rb*e,.035)
