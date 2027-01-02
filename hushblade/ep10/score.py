# played by sound.py. Music first, then effects placed on the pictures.
ttl=LN["sw"]["end"]+.4; brk=w("pick",13)+.34; dst=w("dust",2); cr=w("g1",0)+.15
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
drive(0,LN["sw"]["end"],1.15); bounce(w("rule",0),w("pick",0)-.05,1.1)
put(mus,w("pick",0)-.05,pad([38,44,50,56],2.1,1000),.5,0,.6); box_(w("pick",3),[81,80,74,73],.3,.15); drive(w("pick",9)-.05,w("exp",0)-.1,1.1); put(mus,w("exp",0)-.05,pad([26,38,44],1.7,700),.6,0,.6)
put(mus,w("truth",0)-.05,pad([45,52,57,60],2.7),.45,0,.7); box_(w("truth",0),[76,72,69,71,72,69],.45,.14)
drive(w("h1",0)-.05,w("h2",0)-.05,1.1); bounce(w("h2",0),w("g2",0)-.05,1.1); drive(w("g2",0)-.05,w("h3",0)-.05,1.15); bounce(w("h3",0),w("g3",0)-.05,1.15); drive(w("g3",0)-.05,w("wait",0)-.1,1.3)
bounce(w("wait",1),w("love",0)-.1,.95)
put(mus,w("love",0)-.05,pad([41,48,53,57],1.7),.45,0,.7); box_(w("love",0),[69,72,77,76],.4,.17); put(mus,w("love",2),choir([57,60,64],1.1),.16,0,1.0)
put(mus,w("dust",0)-.05,pad([48,55,60,64],3.4),.45,0,.7); box_(dst,[88,84,81,79,76,72],.18,.16); box_(w("yes",0),[76,79,84,83,79],.36,.17)
bounce(w("why",0),w("know",0)-.15,.95)
put(mus,w("know",0)-.1,pad([26,38,44,49],1.7,700),.7,0,.6); put(mus,w("know",0),choir([38,45,50],1.4),.24,0,.9)
bounce(w("all",0),w("huge",0)-.1,1.1); put(mus,w("all",6),choir([49,55,58],1.5),.2,0,.9); drive(w("huge",0)-.1,w("tell",0)-.05,1.2); put(mus,w("huge",0),choir([38,45,50,53],1.3),.26,0,.9)
put(mus,w("tell",0),pad([38,45,50,56],TOT-w("tell",0)-.02,1200),.6,0,.8); box_(w("tell",0),[74,74,74,73],.55,.18)
# ---- the hook
put(fx,.05,whoosh(.45,180,4400),1.4); put(fx,.42,clang(760,1.2),.8,0,.6); put(fx,.42,boom(1.0,40),.9,0,.4); put(fx,w("hook",3),boom(.8,46),.7,0,.3)
grow(w("sw",0),.8,1.2); slide(w("sw",3)+.1,500,900,.3,.3); put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.15,taiko(80),.5,0,.3)
# ---- the rule
put(fx,w("rule",0),bellt(1174,.7),.3,.2,.5); grow(w("rule",3)+.3,.25,.8); grow(w("rule",6)-.05,.45,1.2); put(fx,w("rule",6)+.05,crunch(.5,40),.9); put(fx,w("rule",6)+.05,clang(1300,.6),.5,.3,.4)
# ---- B
put(fx,w("pick",0),hum(.7,50),.5); put(fx,w("pick",12)-.02,taiko(110),.8); put(fx,w("pick",12)-.02,bellt(1046,1.0),.5,-.4,.5)
put(fx,brk-.25,whoosh(.3,200,4000),1.1); put(fx,brk,boom(1.3,36),1.1,0,.4); put(fx,brk,clang(1100,1.3),.8,0,.6); put(fx,brk,crunch(.6,45),1.1); put(fx,w("exp",2)+.05,clang(1900,.3),.4,.3,.4); put(fx,w("exp",2)+.15,bellt(2093,.7),.4,.3,.5)
put(fx,w("truth",4),beat2(),.9,0,.2); put(fx,w("truth",6),bellt(1864,1.0),.3,.2,.8)
# ---- three lies
put(fx,w("h1",2)-.05,boom(.8,46),.9,0,.3); put(fx,w("h1",2)-.05,whoosh(.4,200,2600),.9); grow(cr,.35,1.0); put(fx,cr,clang(1400,.9),.5,-.2,.6); grow(w("g1",3),.7,.8)
put(fx,w("h2",3),boom(.7,50),.8,0,.3); slide(w("h2",3)+.15,520,300,.3,.3); grow(w("g2",0),.5,1.2); put(fx,w("g2",2),pluck(79,.4),.35,.3,.4)
put(fx,w("h3",4),bellt(1568,.8),.2,.2,.8); grow(w("g3",0)-.05,.8,1.3); put(fx,w("g3",0),boom(1.5,30),1.2,0,.5); put(fx,w("g3",0)+.05,crunch(.9,60),1.0)
# ---- wait
put(fx,w("wait",0)-.05,clang(2400,.5),.35,0,.7); put(fx,w("wait",0)-.05,beat2(),.9,0,.2)
for i,d in enumerate((.02,.26,.5)): grow(w("wait",3)-.05+d,.2,.8); put(fx,w("wait",3)-.05+d,taiko(95+i*15),.9,0,.3)
put(fx,w("so",0),bellt(1760,1.0),.45,.2,.6); slide(w("so",2)+.1,900,500,.3,.25); put(fx,w("love",3),beat2(),.8,0,.2)
put(fx,dst,boom(1.6,32),1.0,0,.5); put(fx,dst,clang(420,1.8),.6,0,.9); put(fx,dst,crunch(1.3,70),1.0); put(fx,dst,bp(nz(1.8),2500,9000)*np.exp(-tt(1.8)/.7),.45,0,.5)
put(fx,w("yes",3)+.25,boom(.6,60),.8,0,.2); put(fx,w("yes",3)+.25,pluck(72,.4),.4,0,.3)
bite(w("idk",6)-.05,.9); bite(w("idk",7),.9); bite(w("idk",8),.9)
# ---- he knows
put(fx,w("know",0)-.1,boom(1.4,30),1.0,0,.6); put(fx,w("know",2),clang(220,1.4),.5,0,.9)
for i in range(3): put(fx,w("all",3)+.15+i*.16,clang(1500+i*200,.3),.4,(i-1)*.4,.3)
put(fx,w("all",6),riser(w("huge",0)-w("all",6)-.1),.5)
for i in range(6): put(fx,w("all",6)+i*.2,bp(nz(.18),1800,5500)*np.hanning(int(.18*SR)),.3,(-1)**i*.6,.4)
grow(w("huge",0)-.1,.5,1.2); put(fx,w("huge",2)+.18,boom(2.0,27),1.4,0,.6); put(fx,w("huge",2)+.18,clang(260,2.0),.9,0,.9)
# ---- the vote
put(fx,w("vote",1),bellt(1318,.9),.4,.4,.4); put(fx,w("vote",3),whoosh(.5,180,3600),1.0); put(fx,w("vote",3)+.1,clang(800,.6),.5,-.3,.5); put(fx,w("vote",5),bellt(1046,.9),.4,-.4,.4); put(fx,w("vote",7),clang(1900,.3),.35,.2,.4)
put(fx,w("tell",0),taiko(70),1.1,0,.4); put(fx,w("tell",0),boom(1.0,36),.9,0,.4); put(fx,w("tell",1)+.2,taiko(70),1.1,0,.4); put(fx,w("tell",1)+.2,boom(1.0,36),.9,0,.4); put(fx,w("tell",5)+.1,riser(.8),.5)
