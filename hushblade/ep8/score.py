# played by sound.py. Music first, then effects placed on the pictures.
ttl=LN["eat"]["end"]+.4; c1=w("hook",4)+.03; c2=w("rule",4)+.13; wr=w("gone",3)+.37; up=w("grow",4)+.06; sw=w("cut",0)+.42; lies=w("vote",8); fin=w("tell",4)+.36; tru=w("vote",6)+.05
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
# ---- music
drive(0,w("eat",0),1.15); put(mus,w("eat",0),pad([37,43,49,54],1.9,900),.5,0,.5); box_(w("eat",0),[80,79,73,72,67],.3,.15)
bounce(w("rule",0),w("none",0)-.05,.95); put(mus,w("none",0),pad([46,53,58,62],2.6),.4,0,.5); box_(w("none",0),[74,72,69,67],.5,.14)
drive(w("pick",0),w("hard",3)-.1,1.15); put(mus,w("hard",3),pad([37,44,49,56],1.7,900),.5,0,.6); box_(w("hard",3),[81,79,74,73],.3,.16)
bounce(w("lady",0),w("need",0)-.05,1.0); drive(w("need",0),w("ate",0)-.05,1.2); bounce(w("ate",0),w("tiny",0)-.05,1.05)
put(mus,w("tiny",0),pad([50,57,62,66],1.0,2200),.5,0,.5); bounce(w("tiny",4),w("what",0)-.05,1.0); bounce(w("what",0),wr,.95)
put(mus,w("ins",0),pad([38,45,50,57],2.2,900),.42,0,.6); box_(w("ins",0),[74,77,81,80],.5,.14)
put(mus,w("made",0),pad([37,44,49,56],2.4,1000),.5,0,.6); box_(w("made",0),[73,76,80],.35,.15); put(mus,w("me",0),pad([34,46,53],1.6,700),.5,0,.6)
put(mus,w("buy",0),pad([37,43,49,55],1.9,1000),.55,0,.6); put(mus,w("buy",0),choir([49,55,58,61],1.8),.18,0,.9); put(fx,w("grow",0),riser(up-w("grow",0)),.8)
drive(up,sw,1.25); put(mus,w("cut",2),pad([46,53,58,62],1.4),.4,0,.6)
put(mus,w("nova",0)-.05,pad([50,57,62,66,69],1.8,2200),.65,0,.8); put(mus,w("nova",0),choir([62,66,69,74],1.6),.28,0,1.0); box_(w("nova",0),[78,81,86,90],.25,.2)
put(mus,w("hug",0)-.05,pad([46,53,58,62,65],2.3,2000),.6,0,.8); put(mus,w("hug",0),choir([62,65,70,74],2.0),.25,0,1.0); box_(w("hug",0),THEME,.25,.2)
put(mus,w("look",0),pad([38,45,50,56],1.4,900),.5,0,.5); put(mus,w("big",0),pad([37,44,49],1.8,700),.5,0,.6); box_(w("big",0),[73,72,68],.45,.14)
drive(w("vote",0)-.05,w("tell",0)-.05,1.1); put(mus,w("vote",8),choir([48,55,58,61],1.0),.18,0,.8); put(mus,w("tell",0),pad([38,45,50,53],TOT-w("tell",0)-.02,1100),.55,0,.6)
# ---- the hook
put(fx,0,boom(1.3,36),.9,0,.4); put(fx,0,bp(nz(.5),150,800)*np.hanning(int(.5*SR)),.5); bite(.42,1.2,.1); put(fx,.3,whoosh(.25,300,3000),.8)
put(fx,w("hook",3),hum(.5,46),.7); bite(c1,1.6); put(fx,c1,boom(1.1,38),1.0,0,.3); put(fx,c1,crunch(.3,40),.8)
for i in range(3): put(fx,w("hook",5)+i*.16,pluck(88-i*2,.2),.25,(-1)**i*.3,.2)
for i in range(4): bite(w("eat",0)+.05+i*.24,.6)
for i in range(3): bite(w("eat",5)+.17+i*.24,1.0,-.2)
put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.15,taiko(80),.5,0,.3)
# ---- the rule
put(fx,w("rule",0)+.2,whoosh(.45,200,4200),1.2); put(fx,w("rule",0)+.59,clang(1150,1.0),.7,-.3,.5); put(fx,c2,clang(900,1.4),.9,0,.6); put(fx,c2,crunch(.6,40),.9); put(fx,c2,boom(1.1,40),.8,0,.3)
put(fx,w("rule",7),pluck(81,.3),.3,0,.3); put(fx,w("rule",12)-.04,hum(1.0,54),.8); put(fx,w("rule",12),whoosh(.35,200,3000),.8); put(fx,w("rule",15),beat2(),.9,0,.2)
put(fx,w("none",0)+.3,pluck(62,.3),.3,0,.3); put(fx,w("none",2)+.35,pluck(57,.4),.35,-.3,.3)
for i in range(4): put(fx,w("none",2)+.1+i*.18,taiko(160)[:int(.08*SR)],.3,-.3,.1)
# ---- A
put(fx,w("pick",3),taiko(110),.8); put(fx,w("pick",3),bellt(1318,1.0),.5,.4,.5); put(fx,w("pick",4),bp(nz(.9),150,900)*np.linspace(.2,1,int(.9*SR)),.7,0,.2)
h=w("hard",0)+.22; bite(h,1.6); put(fx,h,boom(1.2,36),1.0,0,.3); put(fx,h,hum(.5,38),1.0,0,.2)
for i in range(4): put(fx,w("hard",3)+.35+i*.2,pluck(81-i*3,.3),.28,-.3+i*.2,.5)
put(fx,w("lady",0),pluck(86,.3),.25,0,.4); put(fx,w("lady",4)+.05,pluck(60,.5),.4,-.3,.3)
# ---- a secret, fast
put(fx,w("need",3),beat2(),.9,0,.2)
for i in range(7): put(fx,w("need",4)+i*.12,taiko(130),.4,(-1)**i*.4,.1)
put(fx,w("ate",0),bp(nz(.25),3000,9000)*np.hanning(int(.25*SR)),.35,.3,.2)
for i in range(4): put(fx,w("ate",2)+.05+i*.25,crunch(.1,9),.5,0,.1)
put(fx,w("tiny",0)-.05,shimmer(1.0,86),.6,0,.8); put(fx,w("tiny",0)-.05,whoosh(.5,200,4500),1.0); put(fx,w("tiny",4)+.1,bellt(2093,.8),.4,0,.5); put(fx,w("tiny",6),(lambda t:np.sin(2*np.pi*np.cumsum(900-500*t/.3)/SR)*np.sin(np.pi*t/.3))(tt(.3)),.25,0,.3)
put(fx,w("what",0)-.08,taiko(120),.7,0,.3); put(fx,w("what",3)+.1,pluck(64,.5),.3,0,.4)
put(fx,wr,crunch(.3,30),.7); put(fx,wr,bp(nz(.5),2500,9000)*np.exp(-tt(.5)/.15),.4,0,.3)
# ---- the words
put(fx,w("ins",0)+.25,bellt(1864,1.0),.3,.3,.8); put(fx,w("ins",3),shimmer(1.2,82),.4,0,.9)
put(fx,w("made",0)+.15,bellt(1174,1.3),.35,0,.8); put(fx,w("made",3)+.42,boom(1.6,32),1.2,0,.5); put(fx,w("made",3)+.42,bellt(587,1.8),.6,0,.9)
put(fx,w("me",0),beat2(),1.0,0,.2); put(fx,w("me",1),beat2(),.9,0,.2)
for i in range(4): put(fx,w("buy",2)+.2+i*.07,bellt(1760+i*220,.35),.35,(-1)**i*.3,.3)
put(fx,w("buy",0),boom(1.2,34),.8,0,.5)
# ---- the big one
for i in range(3): put(fx,w("grow",0)+i*.28,beat2(),.9,0,.2)
put(fx,up,boom(2.0,28),1.4,0,.5); put(fx,up,crunch(1.1,70),1.2); put(fx,up,clang(300,2.0),.7,0,.8); put(fx,up+.1,hum(1.2,46),1.0)
put(fx,sw-.4,whoosh(.5,120,4000),1.6); put(fx,sw,clang(800,2.0),1.0,0,.8); put(fx,sw,boom(1.7,30),1.3,0,.4); put(fx,w("cut",2),(lambda t:np.sin(2*np.pi*np.cumsum(1900-900*t/.5)/SR)*np.sin(np.pi*t/.5))(tt(.5)),.25,0,.3)
put(fx,w("cut",2),crunch(.4,30),.7); put(fx,w("cut",5)-.05,bp(nz(.9),2500,9000)*np.exp(-tt(.9)/.3),.4,0,.4)
put(fx,w("nova",0)-.05,shimmer(1.2,88),.55,0,.9)
for i in range(4): put(fx,w("nova",1)+i*.12,taiko(135),.35,-.5+i*.15,.1)
put(fx,w("nova",1)+.48,bp(nz(.3),200,900)*np.exp(-tt(.3)/.1),.8,0,.2)
for i in range(6): put(fx,w("hug",0)+i*.08,pluck([74,77,81,84,86,89][i],.4),.3,(-1)**i*.5,.6)
put(fx,w("look",2)-.03,hum(1.0,44),1.0,0,.3); put(fx,w("look",2),whoosh(.8,150,1800),.8,0,.4); put(fx,w("look",3),boom(1.3,32),.9,0,.5)
put(fx,w("big",4),beat2(),1.0,0,.2); put(fx,w("big",4)+.35,beat2(),.8,0,.2); put(fx,w("big",5)+.1,pluck(91,.2),.25,.3,.4)
# ---- the vote
put(fx,w("vote",1),bellt(1318,.9),.4,.4,.4); put(fx,tru,crunch(.7,45),.9); put(fx,tru,bp(nz(.7),2500,9000)*np.exp(-tt(.7)/.25),.35,0,.4); put(fx,w("vote",7),bellt(1046,.9),.4,-.4,.4); put(fx,lies,whoosh(.5,120,3000),1.1); put(fx,lies,hum(.8,42),1.0); put(fx,lies+.05,boom(1.3,32),1.0,0,.4)
for i in range(4): put(fx,w("tell",0)+i*.38,beat2(),.8,0,.2)
put(fx,w("tell",1),pluck(81,.4),.3,-.3,.5); put(fx,w("tell",1)+.14,pluck(86,.4),.3,-.3,.5); put(fx,w("tell",4)-.1,riser(.42),.5)
put(fx,fin,bellt(294,1.8),.55,0,.9); put(fx,fin,boom(1.3,30),1.1,0,.5)
