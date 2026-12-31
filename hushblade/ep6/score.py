# played by sound.py. Music first, then effects placed on the pictures.
ttl=LN["word"]["end"]+.28; ch=w("ate",6)+.04; ro1=LN["ask"]["end"]-.02; ro2=LN["again"]["end"]-.02; gulp=w("conf",8)+.03; hitm=w("run",0)+.24; nv=w("nova",0)+.46; sd=w("dust",8)-.07; ld=w("back",2)+.03; fin=w("tell",4)+.38
def growl(n=1.4,f=38): t=tt(n); return np.tanh(3*np.sin(2*np.pi*np.cumsum(f+7*np.sin(2*np.pi*5*t)+4*np.sin(2*np.pi*17*t))/SR))*np.hanning(len(t))*.6+bp(nz(n),60,400)[:len(t)]*np.hanning(len(t))*.6
def roar(n=.7,f=70): t=tt(n); e=np.minimum(1,t/.04)*np.minimum(1,(n-t)/.2); return (np.tanh(4*np.sin(2*np.pi*np.cumsum(f*(1.25-.5*t/n)+9*np.sin(2*np.pi*23*t))/SR))*.7+bp(nz(n),200,1800)*1.1)*e
def bounce(a,b,lv=1):
    M=[74,None,77,81,None,79,77,None,74,None,72,74,77,None,74,None]; q=a; i=0
    while q<b-.05:
        m=M[i%16]
        if m: put(mus,q,pluck(m,.35),.26*lv,np.sin(i)*.4,.25)
        if i%4==0: put(mus,q,bass(38 if (i//8)%2==0 else 45,.2),.3*lv)
        if i%4==2: put(mus,q,hat(),.12*lv,.3)
        q+=B/2; i+=1
def box_(t0,ms,step,lv=.16):
    for i,m in enumerate(ms): put(mus,t0+i*step,pluck(m,.95),lv,np.sin(i*2)*.5,.85)
THEME=[74,77,81,86,84,81,79,81]
# ---- music
drive(0,ch,1.1); bounce(w("ate",7),w("word",0)-.05,.9); drive(w("word",0),w("word",6)-.1,1.0); put(mus,w("word",6),pad([38,45,50],1.1,700),.4,0,.5)
bounce(w("pick",0),w("prob",0)-.05,1.1); drive(w("prob",0),w("prob",2)-.05,.9); put(mus,w("prob",2),pad([46,53,58,62],1.9),.45,0,.5); box_(w("prob",2),[82,81,77,74,70],.32)
bounce(w("ask",0),ro1,1.0); bounce(w("again",0),ro2,1.05); drive(w("conf",0),gulp,.95); drive(w("run",0)-.05,w("pip",0)+.4,1.15)
bounce(w("pip",3),w("hi",0)-.05,.8); put(mus,w("hi",0),pad([38,45,50,57],2.0,700),.34,0,.6); box_(w("hi",1),[86,81,79],.4,.12)
put(mus,w("stops",3),pad([46,53,57,62],2.2,900),.42,0,.6); box_(w("stops",4),[81,77,74,72],.36,.13)
put(mus,w("eyes",0)-.05,pad([50,57,62,65],2.6),.5,0,.6); put(mus,w("eyes",4),choir([62,65,69,74],1.6),.2,0,.9); box_(w("eyes",0),THEME[:6],.4)
put(mus,w("small",0)-.05,pad([46,53,58,62],2.3),.42,0,.5); box_(w("small",0),[86,84,81,79,77,74],.36,.17)
put(mus,w("made",0),pad([48,55,60,64],2.2),.42,0,.5); box_(w("made",0),[79,81,84,88,86],.4,.17); put(mus,w("made",9),pad([50,57,62,65],1.5),.45,0,.5); box_(w("made",9),[86,81,77],.38,.17)
put(mus,w("secret",0),pad([37,44,49,56],1.6,900),.5,0,.6); put(mus,w("secret",5),pad([38,45,50,57],2.6,1000),.5,0,.6); put(mus,w("secret",5),choir([57,62,65,69],2.4),.18,0,.9)
put(mus,nv,pad([50,57,62,66,69],1.6,2400),.8,0,.7); put(mus,nv,choir([62,66,69,74,78],1.8),.4,0,1.0)
put(mus,w("dust",0),pad([50,57,62,66],3.0),.45,0,.6); put(mus,w("dust",0),choir([62,66,69,74],2.8),.16,0,.9); box_(w("dust",0),[74,78,81,86,85,81,78,74],.36,.17)
bounce(ld+.3,w("free",0)-.1,.9)
put(mus,w("free",0),pad([50,57,62,66],2.9),.45,0,.6); box_(w("free",0),[74,78,81,86,85,86,90],.38,.18)
put(mus,w("glow",0),pad([37,44,49],1.7,600),.6,0,.6); put(fx,w("glow",0),riser(w("big",0)-w("glow",0)),.7)
drive(w("big",0)-.05,w("big",9),1.05); bounce(w("big",9),w("vote",0)-.05,.9); drive(w("vote",0)-.05,fin-.12,1.1,.95); put(mus,w("vote",5),choir([50,57,62,65],1.5),.13,0,.8); put(mus,w("vote",10),choir([48,55,60,64],1.5),.13,0,.8)
if TOT-fin>.2: put(mus,fin,pad([26,38,45],TOT-fin-.02,900),.6,0,.6)
# ---- the hook
put(fx,0,boom(1.8,32),1.2,0,.4); put(fx,0,crunch(1.1,70),1.0); put(fx,.05,roar(.8,62),.8,0,.4)
put(fx,w("ate",4),growl(.8,40),.6); put(fx,ch,taiko(120),1.1); put(fx,ch,crunch(.5,45),1.2); put(fx,ch,boom(1.2,42),1.0,0,.3)
for i in range(3): put(fx,ch+.2+i*.24,crunch(.14,12),.7,(-1)**i*.3)
put(fx,w("word",0)+.05,shimmer(.9,86),.35,0,.7); put(fx,w("word",3),growl(.9,36),.6,0,.4); put(fx,w("word",6)+.25,(lambda t:np.sin(2*np.pi*np.cumsum(420-160*t/.3)/SR)*np.sin(np.pi*t/.3))(tt(.3)),.22,0,.3)
put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.15,taiko(80),.5,0,.3)
# ---- A or B
put(fx,w("pick",0),bellt(1318,.9),.4,.4,.4); put(fx,w("pick",4),bellt(1046,.9),.4,-.4,.4); put(fx,w("pick",4)+.05,whoosh(.4,250,3600),1.0); put(fx,w("pick",4)+.22,boom(.9,42),.7,0,.3); put(fx,w("pick",7)+.18,taiko(110),.7); put(fx,w("pick",7)+.18,bellt(1318,1.0),.5,.4,.5)
put(fx,w("prob",0),growl(.9,40),.6,0,.4); put(fx,w("prob",3),bellt(784,1.0),.25,-.4,.7); put(fx,w("prob",7),shimmer(.8,82),.3,0,.8)
# ---- roars
put(fx,w("ask",0),bp(nz(.3),900,3000)*np.hanning(int(.3*SR)),.2)
for q,f in((ro1,66),(ro2,58)): put(fx,q,roar(.62,f),1.25,0,.5); put(fx,q,boom(1.0,36),1.0,0,.4)
put(fx,w("again",0)-.04,(lambda t:np.sin(2*np.pi*np.cumsum(500+400*t/.2)/SR)*np.sin(np.pi*t/.2))(tt(.2)),.2,0,.3)
# ---- the Confessor is eaten
put(fx,w("conf",0)+.1,shimmer(.7,90),.35,.3,.6); put(fx,w("conf",3),growl(.8,44),.45,0,.4); put(fx,w("conf",6),whoosh(gulp-w("conf",6)+.1,3000,250),1.0); put(fx,gulp,taiko(150)[:int(.2*SR)],1.2); put(fx,gulp,boom(1.3,36),1.1,0,.3)
put(fx,gulp+.1,(lambda t:np.sin(2*np.pi*np.cumsum(300*np.exp(-t*6)+70)/SR)*np.sin(np.pi*t/.35))(tt(.35)),.7)
# ---- the sword does nothing, run
put(fx,w("run",0),whoosh(.35,250,3600),1.1,-.3); put(fx,hitm,clang(500,1.4),.8,0,.5); put(fx,hitm,boom(1.2,40),1.0,0,.3); put(fx,w("run",3),growl(1.0,46),.9,0,.4)
for i in range(7): put(fx,w("run",6)-.05+i*.13,taiko(120),.35,(-1)**i*.4,.1)
put(fx,w("run",6),roar(.6,60),.5,0,.4)
# ---- Pip asks
put(fx,w("pip",0),bp(nz(.4),1500,6000)*np.exp(-tt(.4)/.12),.5,.3)
for i in range(3): put(fx,w("pip",3)+i*.3,pluck(86,.3),.25,0,.3)
put(fx,w("pip",6),growl(1.0,38),.5,0,.4); put(fx,w("hi",0)-.03,pluck(88,.4),.3,0,.4); put(fx,w("hi",2),growl(.9,34)*np.linspace(1,.1,int(.9*SR)),.4,0,.5)
put(fx,w("stops",0)+.2,pluck(62,.3),.3,0,.4); put(fx,w("stops",0)+.38,pluck(67,.4),.35,0,.5); put(fx,w("stops",6)+.05,bellt(1568,1.4),.14,.3,.8)
# ---- it is me
put(fx,w("eyes",0),shimmer(1.3,81),.5,0,.8); put(fx,w("eyes",4)+.05,whoosh(.35,3000,500),.6); put(fx,w("eyes",4)+.38,clang(700,1.6),.55,0,.8); put(fx,w("eyes",4)+.38,boom(1.0,44),.5,0,.4); put(fx,w("eyes",7)+.15,bellt(1174,1.2),.2,-.2,.7)
for i in range(4): put(fx,w("small",0)+i*.16,pluck(50-i,.35),.3,(-1)**i*.5,.4)
put(fx,w("made",0),whoosh(.9,300,2500),.7); put(fx,w("made",5)-.02,taiko(160)[:int(.2*SR)],.7,.2,.3); put(fx,w("made",5)+.1,pluck(57,.5),.35,.3,.4); put(fx,w("made",12)+.05,bellt(988,1.3),.25,0,.7)
for q in np.arange(w("secret",0),w("secret",5)-.1,1/1.9): put(fx,q,beat2(),.9,0,.2)
put(fx,w("secret",3),hum(.9,52),.7); put(fx,w("secret",7),boom(1.5,34),.9,0,.6); put(fx,w("secret",7),clang(330,1.4),.35,0,.8)
# ---- say it
for i in range(3): put(fx,w("say",0)+i*.3,taiko(90),.2,(-1)**i*.2,.4)
put(fx,w("nova",0)+.04,riser(.42),.4); put(fx,nv,boom(2.0,30),1.3,0,.5); put(fx,nv,bellt(587,3.0),.7,0,1.0); put(fx,nv,bellt(1174,2.4),.35,.3,1.0); put(fx,nv+.05,shimmer(1.4,86),.6,-.2,.8)
put(fx,w("dust",0),bp(nz(1.7),2500,9000)*np.hanning(int(1.7*SR)),.4,0,.5); put(fx,w("dust",0),crunch(1.5,60),.7)
put(fx,sd,crunch(.8,50),.8); put(fx,sd,bp(nz(1.0),2500,9000)*np.exp(-tt(1.0)/.35),.4,0,.4)
put(fx,w("back",0),(lambda t:np.sin(2*np.pi*np.cumsum(1300-900*t/.6)/SR)*np.sin(np.pi*t/.6))(tt(.6)),.22,0,.3); put(fx,ld,boom(1.6,34),1.2,0,.4); put(fx,ld,crunch(.7,40),.9); put(fx,w("back",4)+.15,pluck(86,.4),.3,.3,.4); put(fx,w("back",4)+.27,pluck(90,.5),.3,.3,.5)
put(fx,w("free",0),bp(nz(.9),500,1800)*np.hanning(int(.9*SR)),.22,0,.6); put(fx,w("free",7),shimmer(1.2,86),.5,0,.8)
# ---- her friend
put(fx,w("glow",4),beat2(),1.0,0,.2); put(fx,w("glow",4)+.3,beat2(),1.0,0,.2)
put(fx,w("big",0)-.05,boom(1.9,30),1.2,0,.4); put(fx,w("big",0)-.05,clang(420,2.2),.7,0,.8); put(fx,w("big",0)-.05,whoosh(.7,150,3500),.9); put(fx,w("big",0),hum(1.4,48),.8)
put(fx,w("big",6)-.05,boom(1.7,30),1.1,0,.6); put(fx,w("big",6),bellt(196,1.8),.6,0,.9); put(fx,w("big",6),crunch(.7,40),.7)
put(fx,w("vote",3),hum(.7,52),.6); put(fx,w("vote",5)-.04,taiko(90),.7,0,.4); put(fx,w("vote",8)+.0,boom(1.2,34),.9,0,.5); put(fx,w("vote",8),growl(.7,38),.8,0,.4); put(fx,w("vote",10)-.04,taiko(110),.7,0,.4); put(fx,w("vote",10)+.1,bellt(1174,1.2),.3,-.3,.7); put(fx,w("vote",12),clang(500,1.4),.4,0,.7)
put(fx,w("tell",0),riser(fin-w("tell",0)),.75); put(fx,w("tell",4),whoosh(.5,200,4200),1.3); put(fx,w("tell",4),hum(.6,56),.8)
put(fx,fin,boom(1.9,28),1.4,0,.5); put(fx,fin,clang(300,1.6),.8,0,.8); put(fx,fin,crunch(1.0,70),1.0)
