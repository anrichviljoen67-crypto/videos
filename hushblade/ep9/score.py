# played by sound.py. Music first, then effects placed on the pictures.
ttl=LN["moon"]["end"]+.4; m1=w("moon",0)+.56; m2=w("hit",0)+.43; dst=w("four",2)+.29; fin=w("tell",5)+.34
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
drive(0,LN["moon"]["end"],1.15); bounce(w("rule",0),w("pick",0)-.05,1.0); bounce(w("pick",0),w("sale",0)-.05,.9)
bounce(w("sale",0),w("big1",0)-.05,1.1); drive(w("big1",0),w("spoon",0)-.05,1.1); bounce(w("spoon",0),w("big2",0)-.05,1.1); drive(w("big2",0),w("ask",0)-.1,1.2)
put(mus,w("ask",0)-.05,pad([38,45,50,56],2.3,900),.45,0,.6); box_(w("ask",0),[74,72,69,68],.5,.13); drive(w("no",0)-.1,w("hit",4)-.05,1.25); bounce(w("hit",4),w("see",0)-.05,.9)
bounce(w("see",0),w("see",6)-.1,1.0); put(mus,w("see",6)-.05,pad([26,38,44],1.9,700),.7,0,.6); put(mus,w("mk",0)-.1,choir([38,45,50,53],1.5),.25,0,.9)
put(mus,w("walk",0)-.05,pad([38,45,50,53],2.1,900),.5,0,.6); box_(w("walk",0),[62,65,69,68],.5,.14); put(mus,w("say",0)-.05,pad([37,44,49,56],2.1,1000),.55,0,.6)
put(fx,w("four",0),riser(dst-w("four",0)),.6); put(mus,dst,pad([46,53,58,62],2.2),.45,0,.7); box_(dst,[86,84,81,77,74,72,69,65],.2,.17)
put(mus,w("look",0)-.05,pad([45,52,57,60],2.4),.45,0,.7); box_(w("look",0),[76,72,69,71],.5,.15); put(mus,w("true",0),choir([57,60,64],1.3),.15,0,1.0)
put(mus,w("none",0)-.05,pad([41,48,53,57],2.4),.42,0,.6); box_(w("none",0),[77,76,72,69],.5,.14)
put(mus,w("hold",0)-.05,pad([37,43,49,55],1.9,1000),.55,0,.6); put(mus,w("put",0)-.05,pad([38,44,50,56],2.2,1000),.55,0,.6); put(mus,w("put",0),choir([50,56,62],2.0),.18,0,.9); box_(w("put",4),[81,80,74,73],.3,.16)
drive(w("vote",0)-.05,w("tell",0)-.05,1.0); put(mus,w("vote",3),choir([49,55,58,61],.9),.18,0,.8); put(mus,w("tell",0),pad([45,52,57,60],TOT-w("tell",0)-.02,1200),.6,0,.8); box_(w("tell",0),[76,72,69,67,64],.42,.18)
# ---- the hook
grow(0,.95,1.1); put(fx,0,boom(1.2,36),.9,0,.4); slide(w("hook",3),900,500)
put(fx,m1-.5,whoosh(.55,150,4200),1.4); put(fx,m1,clang(700,1.6),1.0,0,.8); put(fx,m1,boom(1.6,32),1.3,0,.5); put(fx,m1,crunch(.6,45),.8); put(fx,w("moon",5),bellt(392,1.0),.5,0,.7); slide(w("moon",5),700,420,.3,.35)
put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.15,taiko(80),.5,0,.3)
# ---- the rule
put(fx,w("rule",0),hum(.9,54),.6); put(fx,w("rule",0),whoosh(.3,200,3000),.7); put(fx,w("rule",5),beat2(),.9,0,.2); put(fx,w("rule",5)+.4,beat2(),.8,0,.2)
for i,d in enumerate((.12,.5,.92)): grow(w("rule",7)-.06+d,.26,.9); put(fx,w("rule",7)-.06+d,pluck(74+i*5,.4),.4,.2,.3)
# ---- B
put(fx,w("pick",4),pluck(67,.3),.3,.3,.3); put(fx,w("pb",2)-.05,taiko(110),.8); put(fx,w("pb",2)-.05,bellt(1046,1.0),.5,-.4,.5); put(fx,w("pb",3),beat2(),.9,0,.2)
put(fx,w("sale",3),clang(1900,.3),.4,.3,.4); put(fx,w("sale",3)+.1,bellt(2093,.7),.4,.3,.5)
grow(w("big1",0),1.1,1.0); slide(w("big1",3)+.1,620,380,.35,.3)
put(fx,w("spoon",4)+.1,pluck(79,.4),.35,.3,.4); put(fx,w("spoon",5)+.05,clang(1500,.4),.3,.3,.4)
grow(w("big2",0)-.05,.95,1.3); put(fx,w("big2",0)-.05,boom(1.4,30),1.1,0,.4); put(fx,w("big2",0),crunch(1.0,60),.9); slide(w("big2",3),500,900,.45,.3)
put(fx,w("ask",0),bellt(1174,.9),.2,0,.7)
for i in range(4): put(fx,w("ask",1)+i*.28,taiko(100),.35,.3-i*.1,.2)
put(fx,w("no",0)-.05,boom(.9,44),.8,0,.3); put(fx,m2-.45,whoosh(.5,120,4400),1.5); put(fx,m2,clang(560,2.0),1.1,0,.8); put(fx,m2,boom(1.9,28),1.4,0,.5); put(fx,m2,crunch(.8,60),1.0); slide(w("hit",4),1500,500,.7,.28)
# ---- he sees it
put(fx,w("see",0),bp(nz(.6),500,1800)*np.hanning(int(.6*SR)),.35,0,.5); put(fx,w("see",5),hum(.6,44),.9); put(fx,w("see",6)+.3,boom(1.4,30),1.0,0,.6); put(fx,w("see",6)+.3,clang(220,1.4),.5,0,.9)
for i in range(3): put(fx,w("mk",0)-.1+i*.5,boom(.8,34),1.1,(-1)**i*.2,.4); put(fx,w("mk",0)-.1+i*.5,taiko(60),.9,0,.3)
put(fx,w("mk",2),bellt(1318,1.0),.35,.3,.8)
for i in range(6): put(fx,w("walk",0)+i*.15,clang(1300,.08),.12,-.4,.1)
put(fx,w("walk",5),boom(1.0,36),.6,0,.5); put(fx,w("say",0)-.1,hum(1.9,38),.7,0,.3); put(fx,w("say",3)+.05,beat2(),1.0,0,.2)
for i in range(4): put(fx,w("four",0)-.1+i*.13,taiko(95),.8,(-1)**i*.2,.3)
put(fx,dst,boom(2.2,28),1.4,0,.6); put(fx,dst,clang(300,2.2),.9,0,.9); put(fx,dst,crunch(1.6,80),1.3); put(fx,dst,bp(nz(2.0),2500,9000)*np.exp(-tt(2.0)/.8),.5,0,.5)
# ---- quiet
put(fx,w("look",0),bp(nz(1.6),250,900)*np.hanning(int(1.6*SR)),.3,0,.4); put(fx,w("true",2)+.1,beat2(),.8,0,.2); put(fx,w("none",2)+.1,pluck(57,.4),.3,-.3,.3)
put(fx,w("hold",0),whoosh(.6,150,1500),.7); put(fx,w("hold",4)+.34,bellt(1864,1.3),.4,.2,.9); bite(w("hold",6)+.1,.9); bite(w("hold",6)+.38,.9)
put(fx,w("put",0)-.1,hum(1.0,38),.7,0,.3)
for i in range(3): slide(w("put",4)+i*.16,1200-i*200,500,.3,.12)
# ---- the vote
put(fx,w("vote",1),bellt(1318,.9),.4,.4,.4); put(fx,w("vote",3),shimmer(.8,80),.35,0,.8); put(fx,w("vote",5)+.05,clang(900,.8),.45,0,.6); put(fx,w("vote",7),bellt(1046,.9),.4,-.4,.4); put(fx,w("vote",7),boom(1.0,36),.7,0,.4); put(fx,w("vote",9)+.06,clang(1250,.5),.5,0,.5); put(fx,w("vote",9)+.06,crunch(.2,16),.7)
for i in range(3): put(fx,w("tell",0)+i*.42,beat2(),.8,0,.2)
put(fx,w("tell",1)+.75,bellt(1568,1.0),.25,.2,.9); put(fx,fin,bellt(1174,1.4),.3,-.2,.9); put(fx,fin,boom(1.3,30),.9,0,.5)
