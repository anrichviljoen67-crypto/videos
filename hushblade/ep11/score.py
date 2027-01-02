# played by sound.py. Music first, then effects placed on the pictures.
ttl=LN["sw"]["end"]+.4; sl=w("sw",3)+.29; tk=w("f1",0)+.28; wl=w("fly",3)+.14; pc=w("p1",0)+.35; th=w("p1",6)+.19; sn=w("vote",7)+.11
def grow(t0,n=.7,lv=1): t=tt(n); put(fx,t0,np.sin(2*np.pi*np.cumsum(70+160*(t/n)**2+5*np.sin(2*np.pi*11*t))/SR)*np.minimum(1,t/.05)*np.minimum(1,(n-t)/.08)*.6,.8*lv,0,.3); put(fx,t0,whoosh(n,150,3500),.8*lv); put(fx,t0,crunch(n,40),.5*lv)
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
def bite(t0,lv=.8,p=0): put(fx,t0,clang(1900,.12),.25*lv,p,.2); put(fx,t0,taiko(170)[:int(.12*SR)],.7*lv,p,.1); put(fx,t0,crunch(.1,10),.6*lv,p)
def slide(t0,a,b,n=.35,lv=.25): t=tt(n); put(fx,t0,np.sin(2*np.pi*np.cumsum(a+(b-a)*t/n)/SR)*np.sin(np.pi*t/n),lv,0,.3)
# ---- music
drive(0,LN["sw"]["end"],1.2); bounce(w("rule",0),w("pick",0)-.05,1.0); drive(w("pick",0)-.05,w("f1",4)-.1,1.15)
put(mus,w("cute",0)-.05,pad([26,38,44],1.2,700),.6,0,.6); drive(w("fly",0)-.05,w("tiny",0)-.1,1.15)
box_(w("tiny",0),[81,80,81,84],.35,.15); put(mus,w("tiny",0)-.05,pad([45,52,57,60],1.9,900),.3,0,.6); bounce(w("cake",0),w("p1",0)-.05,1.15); drive(w("p1",0)-.05,w("stop",0)-.05,1.0); put(mus,w("stop",0)-.05,pad([26,38,44],1.2,700),.6,0,.6)
drive(w("all",0)-.05,w("s1",0)-.05,1.1); bounce(w("s1",0),w("less",0)-.1,1.25); drive(w("less",0)-.1,w("pick2",0)-.05,1.25); bounce(w("pick2",0),w("one",0)-.1,.9)
put(mus,w("one",0)-.05,pad([45,52,57,60],2.7),.45,0,.7); box_(w("one",0),[69,72,76,75,72,69],.42,.16); put(mus,w("one",2),choir([57,60,64],1.2),.16,0,1.0)
put(mus,w("why",0)-.05,pad([41,48,53,57],2.3),.45,0,.7); box_(w("why",0),[77,76,72,69,68],.4,.15)
put(mus,w("mk",0)-.1,pad([38,44,50,56],2.8,1000),.6,0,.6); put(mus,w("mk",4),choir([50,56,62],1.5),.2,0,.9)
drive(w("vote",0)-.05,w("tell",0)-.05,1.05); put(mus,w("tell",0),pad([45,52,57,60],TOT-w("tell",0)-.02,1200),.6,0,.8); box_(w("tell",0),[76,77,79,80,81],.4,.18)
# ---- the hook
put(fx,0,whoosh(.5,140,4200),1.5); put(fx,.34,boom(1.2,34),1.2,0,.5); put(fx,.34,crunch(.4,40),.8); put(fx,w("hook",5),hum(1.0,48),.7)
for i in range(6): put(fx,w("hook",5)+i*.15,bp(nz(.16),1800,5500)*np.hanning(int(.16*SR)),.35,(-1)**i*.6,.4)
put(fx,w("sw",0),riser(sl-w("sw",0)),.6); put(fx,sl-.35,whoosh(.4,120,4200),1.4); put(fx,sl,boom(2.0,28),1.4,0,.6); put(fx,sl,clang(320,1.8),.8,0,.9); put(fx,sl,crunch(1.0,70),1.1)
put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.15,taiko(80),.5,0,.3)
# ---- the rule and the fight
grow(w("rule",1)+.24,.35,.8); slide(w("rule",5)+.3,900,300,.45,.3); put(fx,w("rule",5)+.15,pluck(84,.3),.35,-.3,.3)
put(fx,w("pick",2),taiko(110),.8); put(fx,w("pick",2),bellt(1046,1.0),.5,-.4,.5); put(fx,w("pick",3),whoosh(.5,180,3600),.9)
put(fx,tk-.25,whoosh(.3,200,4200),1.1); put(fx,tk,clang(820,1.2),.9,.2,.6); put(fx,tk,boom(.9,44),.8,0,.3); put(fx,w("f1",4)-.02,bellt(2637,.9),.5,-.2,.9)
put(fx,w("cute",0)-.1,boom(1.0,34),.7,0,.5); put(fx,w("fly",0)-.1,whoosh(.8,120,4400),1.5); slide(w("fly",0),500,1100,.6,.25)
put(fx,wl,boom(1.6,32),1.4,0,.5); put(fx,wl,crunch(1.0,90),1.4); put(fx,wl+.25,clang(1400,.6),.4,.4,.5); put(fx,wl+.45,clang(1900,.4),.3,-.4,.5)
# ---- a tiny voice
put(fx,w("tiny",3)+.15,pluck(88,.3),.35,0,.3); put(fx,w("cake",3),bellt(1568,.9),.45,.2,.6)
put(fx,pc,clang(480,1.5),.9,0,.8); put(fx,pc,crunch(.6,50),1.1); put(fx,pc,boom(1.0,38),.9,0,.4); slide(w("p1",4)+.05,400,700,.25,.3); put(fx,th-.2,whoosh(.25,300,1800),.8); put(fx,th,boom(1.2,34),1.2,0,.4); put(fx,th,clang(600,.9),.6,0,.5)
put(fx,w("stop",0)-.05,taiko(60),1.0,0,.4); put(fx,w("stop",1),taiko(60),1.0,0,.4)
# ---- everyone
for i in range(9): put(fx,w("all",0)+i*.15,pluck(72+(i*5)%17,.25),.3,(-1)**i*.5,.3)
for a,b in(("s1",3),("s2",6),("s3",4)): put(fx,w(a,0)-.06,taiko(105),.8,0,.3); put(fx,w(a,b),bellt(1318,.8),.4,.3,.5); put(fx,w(a,b)+.1,crunch(.25,18),.6)
slide(w("s2",4)+.1,500,900,.3,.3)
for i in range(1,13): put(fx,w("less",0)-.1+i*.085,clang(1500-i*70,.35),.45,(-1)**i*.4,.4); put(fx,w("less",0)-.1+i*.085,taiko(130-i*4),.6,0,.2)
put(fx,w("less",1),crunch(1.0,90),1.0); slide(w("less",7),1100,260,.9,.35); put(fx,w("pick2",0)+.05,bellt(2637,1.2),.5,.2,.9); put(fx,w("pick2",4)+.35,pluck(60,.3),.3,0,.3); put(fx,w("pick2",4)+.55,pluck(57,.3),.3,0,.3)
# ---- the last one
put(fx,w("one",2),beat2(),.9,0,.2); put(fx,w("one",4)+.15,beat2(),.9,0,.2); put(fx,w("one",5)+.1,beat2(),.8,0,.2); put(fx,w("why",4),bellt(1864,1.0),.3,.2,.8)
put(fx,w("mk",0)-.1,boom(1.4,30),1.0,0,.6); put(fx,w("mk",4),shimmer(1.3,80),.5,.3,.9); put(fx,w("mk",4)+.2,bp(nz(1.2),1800,7000)*np.hanning(int(1.2*SR)),.3,.3,.6)
# ---- the vote
put(fx,w("vote",1),bellt(1318,.9),.4,.4,.4); put(fx,w("vote",2),hum(.6,54),.5); put(fx,w("vote",5),bellt(1046,.9),.4,-.4,.4); put(fx,w("vote",5),boom(.9,40),.6,0,.4); put(fx,sn,clang(1700,.5),.8,0,.5); put(fx,sn,crunch(.15,14),1.0)
for i in range(4): put(fx,w("tell",0)+i*.42,beat2(),.8,0,.2)
put(fx,w("tell",4),riser(TOT-w("tell",4)-.1),.6)
