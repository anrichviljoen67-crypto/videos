# played by sound.py. Music first, then effects placed on the pictures.
ttl=LN["follow"]["end"]+.24; dust=w("loud",7)+.09; cap=w("poof",0)+.06; stop=w("bells",3); hh=w("hand",2)+.2; sn=w("two",7)+.05; drop=w("silent",4)+.38; gr=w("grow",0)+.1; G=w("grow",3)+.15; snapd=w("hear",0)+.12
def tick(n=.1): return bp(nz(n),2500,8000)*np.exp(-tt(n)/.02)
def quack(): t=tt(.22); return np.sign(np.sin(2*np.pi*np.cumsum(420-500*t)/SR))*np.exp(-t/.07)*.35
def coo(): t=tt(.6); return np.sin(2*np.pi*np.cumsum(420+50*np.sin(2*np.pi*3*t))/SR)*np.abs(np.sin(np.pi*t/.6))*(1+.4*np.sin(2*np.pi*26*t))*.5
def bounce(a,b,lv=1):   # Pip's tune: plucky, a bit silly, never worried
    M=[74,None,77,81,None,79,77,None,74,None,72,74,77,None,74,None]; q=a; i=0
    while q<b-.05:
        m=M[i%16]
        if m: put(mus,q,pluck(m,.35),.26*lv,np.sin(i)*.4,.25)
        if i%4==0: put(mus,q,bass(38 if (i//8)%2==0 else 45,.2),.3*lv)
        if i%4==2: put(mus,q,hat(),.12*lv,.3)
        q+=B/2; i+=1
drive(0,w("twenty",7)-.05,1.08)
bounce(w("nine",0),ttl-.3,1.1)
drive(w("rule",1)-.02,w("none",0)-.05,.85,.8); bounce(w("none",0),w("knows",0)-.05,1.1)
drive(w("knows",0),cap-.08,.75,.7); put(mus,w("pigeon",0),pad([38,50,56,62],1.6),.35,0,.4)
put(mus,stop,pad([38,45,51],5.2,700),.5,0,.6); put(mus,w("hand",0),pad([38,44,50],5.4,800),.45,0,.6)
for i,m in enumerate([86,81,77,80,86,84,77,75,74,81,77]): put(mus,stop+.3+i*.72,pluck(m,.9),.12,np.sin(i*2)*.6,.9)
for q in np.arange(w("half",0),w("before",0),B*2): put(mus,q,taiko(68),.36,0,.2)
put(mus,w("before",0)-.1,pad([50,57,62,65],3.4),.42,0,.5); put(mus,w("before",4),choir([62,65,69,74],3.0),.14,0,.9)
for i,m in enumerate([74,77,81,86,84,81,79,77,81,74]): put(mus,w("before",4)+i*.36,pluck(m,.9),.17,np.sin(i*2)*.5,.8)
put(mus,w("two",0),pad([46,53,58,62],2.6),.42,0,.5); drive(sn+.3,w("under",0)+.1,.6,.5)
put(mus,w("under",0),pad([38,45,53,57],3.4,900),.5,0,.7); put(mus,w("under",4),choir([62,65,69,72],2.6),.13,0,1)
for i,m in enumerate([86,81,77,74,72,69]): put(mus,w("under",2)+i*.45,pluck(m,.9),.14,np.sin(i*2)*.6,.9)
drive(w("name",0),w("silent",0)-.1,.6,.4,0); put(mus,w("silent",0),pad([38,44],3.2,500),.35,0,.5)
drive(G,snapd-.15,1.0); put(mus,G,choir([62,69,74,77],2.6),.15,0,.8)
put(mus,snapd,pad([37,44,50],2.0,800),.55,0,.6); drive(w("vote",0)-.05,TOT-.05,.95,.9); put(mus,w("vote",5),choir([50,57,62,65],2.2),.13,0,.8); put(mus,w("vote",9),choir([48,55,60,64],3.0),.13,0,.8)
# ---- the stampede
for i in range(16): put(fx,.0+i*.085,taiko(95+rng.integers(0,60))[:int(.13*SR)],.42,rng.uniform(-.7,.7))
put(fx,0,whoosh(.5),.6); put(fx,0,boom(1.0,42),.7,0,.3)
for i in range(7): put(fx,.1+i*.16,crunch(.12,5),.3,rng.uniform(-.8,.8)); put(fx,.05+i*.19,clang(500+rng.random()*600,.4),.13,rng.uniform(-.8,.8),.3)
put(fx,w("twenty",3)-.05,whoosh(.4,300,3000),.8,.4)
for i in range(4): put(fx,w("twenty",7)+i*.14,clang(780+i*160,.6),.22*(1-i*.2),(-1)**i*.6,.5)
for i in range(5): put(fx,w("nine",0)+i*.18,tick(.08),.35,(-1)**i*.2)
put(fx,w("nine",5)+.19,crunch(.35,18),1.0); put(fx,w("nine",5)+.19,taiko(150)[:int(.15*SR)],.4)
put(fx,w("follow",0)-.05,whoosh(.3,600,3000),.5,-.4); put(fx,w("follow",0)+.1,shimmer(.8,91),.4,.2,.5)
for i in range(5): put(fx,w("follow",2)+i*.15,taiko(130)[:int(.1*SR)],.32,(-1)**i*.3)
put(fx,w("follow",2),clang(260,.9),.2,-.4,.3)
put(fx,ttl-.22,whoosh(.3,900,7000),.9,-.4); put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.15,taiko(80),.5,0,.3)
# ---- the rules
for i in range(3): put(fx,w("rule",1)+.0+i*.16,whoosh(.25,500,5000),.6,(i-1)*.5); put(fx,w("rule",1)+.14+i*.16,clang(760-i*170,.9),.35,(i-1)*.5,.4)
put(fx,w("rule",6),hum(1.0,52),.55)
for i in range(5): put(fx,w("rule",6)+.1+i*.15,bp(nz(.16),1500,6000)*np.hanning(int(.16*SR)),.3,(-1)**i*.7,.6)
for i in range(3): put(fx,w("loud",0)+.05+i*.18,whoosh(.22,500,4000),.55,.3); 
put(fx,w("loud",5),riser(dust-w("loud",5)),.4)
for t0,g in((dust,1),(cap,1.2)): put(fx,t0,crunch(.9,60),.85*g); put(fx,t0,boom(1.4,44),.8*g,0,.3); put(fx,t0+.05,bp(nz(1.1),2500,9000)*np.exp(-tt(1.1)/.35),.4*g,0,.4); put(fx,t0,clang(420,1.2),.35*g,0,.5)
# ---- nothing to hide
for i in range(3): put(fx,w("none",0)+.05+i*.24,whoosh(.18,900,4000),.35,(-1)**i*.4)
put(fx,w("none",0)+.2,(lambda t:np.sin(2*np.pi*np.cumsum(500-280*t/.4)/SR)*np.sin(np.pi*t/.4))(tt(.4)),.18,0,.4)
put(fx,w("none",3),shimmer(.7,93),.35,.2,.4)
for i in range(4): put(fx,w("none",5)+i*.24,bellt(880*(1,1.12,1.33,1.5)[i],.5),.16,(-1)**i*.5,.4)
for i in range(3): put(fx,w("duck",0)+.15+i*.33,bp(nz(.24),600,2600)*np.linspace(0,1,int(.24*SR)),.4,.2)
put(fx,w("duck",4)+.4,quack(),.55,.4,.2); put(fx,w("duck",4)+.68,quack(),.45,.4,.2)
for i in range(3): put(fx,w("threat",0)+.15+i*.16,clang(560+i*130,.6),.25,(-1)**i*.5,.4)
for i in range(3): put(fx,w("threat",4)+.08+i*.26,taiko(170)[:int(.1*SR)],.45,(-1)**i*.4)
for i in range(5): put(fx,w("knows",0)+.1+i*.24,bellt(740+i*70,.4),.18,-.6+i*.3,.3); put(fx,w("knows",0)+.1+i*.24,crunch(.1,4),.3,-.6+i*.3)
put(fx,w("knows",4),hum(1.0,58),.4); put(fx,w("knows",4),bp(nz(1.0),1500,5000)*np.hanning(SR),.25,0,.9)
put(fx,w("pigeon",0)-.1,whoosh(.3,300,2500),.6,.3); put(fx,w("pigeon",0),boom(1.0,42),.6,0,.3)
for i in range(6): put(fx,w("pigeon",2)-.05+i*.065,bp(nz(.06),300,1800)*np.hanning(int(.06*SR)),.7,.5-.08*i)
put(fx,w("pigeon",2)+.42,coo(),.5,0,.3); put(fx,w("pigeon",2),beat2(),.8)
# ---- the bells stop
for i in range(2): put(fx,w("bells",0)-.02+i*.3,bellt(233,1.0),.5,0,.5)
put(fx,stop,bellt(180,.35),.5); put(fx,stop+.05,crunch(.2,6),.3)
for i in range(3): put(fx,w("bells",4)+i*.38,boom(1.4,34),.8,-.3+i*.3,.6)
put(fx,w("listen",0),bp(nz(1.4),500,1800)*np.hanning(int(1.4*SR)),.3,0,.6)
for i in range(4): put(fx,w("listen",0)+.1+i*.13,bellt(1800+i*140,.6),.11,(-1)**i*.6,.5)
put(fx,w("listen",5)+.1,choir([73,74],.9),.11,-.4,1)
put(fx,hh,taiko(120),.55,0,.3); put(fx,hh,shimmer(1.4,86),.55,0,.8); put(fx,w("hand",5),bp(nz(1.0),200,1200)*np.linspace(1,0,SR)**2,.5,0,.4)
for q in np.arange(w("hand",7)-.05,w("past",3)+.6,1/1.9): put(fx,q,beat2(),.95,0,.2)
for i in range(3): put(fx,w("past",0)-.03+i*.33,boom(1.0,36),.95,.7-.6*i,.4); put(fx,w("past",0)-.03+i*.33,crunch(.2,8),.3,.7-.6*i)
# ---- the friend
put(fx,w("half",4),hum(1.0,60),.5); put(fx,w("half",4)+.4,shimmer(.8,88),.3,0,.6)
for i in range(6): put(fx,w("before",4)-.05+i*.16,taiko(130)[:int(.12*SR)],.3,(-1)**i*.4,.4)
put(fx,w("right",2)+.02,bellt(1046,1.0),.4,.2,.5); put(fx,w("right",2)+.09,bellt(1568,1.2),.35,.2,.5)
put(fx,w("two",2),bp(nz(1.1),2500,8000)*np.hanning(int(1.1*SR)),.3,.4,.6); put(fx,w("two",5)-.05,riser(sn-w("two",5)),.6)
put(fx,sn,clang(420,2.4),.85,0,.8); put(fx,sn,boom(1.9,34),1.2,0,.4); put(fx,sn,crunch(1.1,60),.9); put(fx,sn,whoosh(.7,300,3000),.7,-.6); put(fx,sn+.02,whoosh(.7,300,3000),.7,.6)
put(fx,w("under",2),whoosh(.8,80,900),.7,0,.5); put(fx,w("under",3),boom(1.5,34),.7,0,.6)
for i in range(4): put(fx,w("under",4)+i*.12,clang(1300+i*170,.3),.11,(-1)**i*.6,.5)
for i in range(4): put(fx,w("under",7)+.05+i*.22,taiko(90)[:int(.15*SR)],.28,0,.8)
# ---- he says nothing
put(fx,w("name",0)-.08,whoosh(.25,300,2500),.6); put(fx,w("name",0)+.05,taiko(90),.5)
for q in np.arange(w("name",3),w("silent",0),1/1.9): put(fx,q,beat2(),.9,0,.2)
put(fx,drop,crunch(.3,10),.6,.2); put(fx,drop,taiko(110)[:int(.2*SR)],.6,.2,.3)
for q in np.arange(w("silent",8),gr,1/2.3): put(fx,q,beat2(),1.05,0,.2)
put(fx,gr,shimmer(1.0,86),.6,0,.6); put(fx,gr,riser(G-gr),.6); put(fx,G,boom(2.0,32),1.2,0,.4); put(fx,G,clang(560,2.2),.75,0,.7); put(fx,G,hum(1.3,56),.7); put(fx,G,whoosh(.7,200,4500),.9)
put(fx,w("got",1)-.05,whoosh(.5,150,1500),.6); put(fx,w("got",5),hum(.9,50),.45)
put(fx,snapd-.1,whoosh(.25,500,6000),.9); put(fx,snapd,boom(1.7,34),1.1,0,.6)
for i in range(6): put(fx,snapd+.03+i*.05,bellt(1500+i*180,.6),.18,(-1)**i*.6,.5)
put(fx,w("hear",3)-.03,choir([73,74,80],1.3),.18,0,1); put(fx,w("hear",3),boom(1.2,40),.8,0,.4)
# ---- the vote
put(fx,w("vote",0),hum(1.3,54),.5); put(fx,w("vote",5)-.04,taiko(90),.7,0,.4); put(fx,w("vote",9)-.04,taiko(110),.7,0,.4); put(fx,w("vote",11),clang(300,1.0),.3,.3,.6)
put(fx,w("tell",4)-.02,boom(1.9,32),1.0,0,.4); put(fx,w("tell",4)-.02,crunch(.8,30),.6); put(fx,w("tell",4),whoosh(1.2,120,2600),.9); put(fx,w("tell",4),riser(TOT-w("tell",4)-.05),.6)
# rain hangs still while the Confessor is near
rb=bp(nz(TOT)[:N],1200,9000); e=np.ones(N); t=np.arange(N)/SR
for a,b,g in((stop,w("half",0),.0),(w("before",4),w("right",2),.0),(w("two",0),w("under",0),.0),(w("under",4),w("name",0),.0),(snapd,w("vote",0),.0)): e[(t>a)&(t<b)]=g
e=np.convolve(e,np.ones(2400)/2400,"same"); put(fx,0,rb*e,.035)
