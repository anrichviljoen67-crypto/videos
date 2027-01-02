# played by sound.py. Music first, then effects placed on the pictures.
ttl=LN["empty"]["end"]+.4; brk=w("half",3)+.06; tab=w("right",5)+.54; off=w("off",0)+.42; rem=w("mem",0)-.1; dst=w("dust",2); fin=w("tell",4)+.36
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
drive(0,w("empty",0)-.05,1.15); bounce(w("empty",0),LN["empty"]["end"],1.0)
bounce(w("rule",0),w("rule",8)-.05,.85); bounce(w("rule",8),w("pick",0)-.05,1.0); drive(w("pick",0),brk-.05,1.1)
put(mus,brk,pad([38,45,50,56],1.4,900),.45,0,.5); bounce(w("right",0),w("right",5)-.05,1.05); drive(w("right",5),w("pip",0)-.05,1.15)
bounce(w("pip",0),w("aim",0)-.05,1.1); drive(w("aim",0),w("aim",4),1.0); put(mus,w("aim",4),pad([37,44,49,56],2.6,900),.5,0,.6); box_(w("crown",0),[73,76,80,79],.36,.14)
drive(w("still",0),w("still",4)-.05,1.15); put(mus,w("still",4),pad([38,45,50,57],2.6,800),.42,0,.7); box_(w("still",4),THEME[:4],.45,.13)
put(mus,w("fin",0),choir([57,62,65],1.4),.16,0,.9); drive(w("off",0)-.05,off,1.0)
put(mus,rem,pad([46,53,58,62,65],2.0,2200),.7,0,.7); put(mus,rem,choir([62,65,70,74],2.2),.3,0,1.0); box_(rem,THEME,.2,.2)
put(mus,w("room",0)-.05,pad([48,55,60,64],2.4),.45,0,.6); box_(w("room",0),[86,84,81,84,86,89,88,84,81],.25,.2)
put(mus,w("ate",0)-.05,pad([37,43,49,54],2.0,900),.55,0,.5); box_(w("ate",0),[80,79,73,72,67],.34,.15)
put(mus,w("you",0),pad([46,53,58,62],1.7),.45,0,.6); box_(w("you",0),[81,77,74],.45,.13)
put(mus,w("dust",0),pad([50,57,62,65],2.3),.45,0,.6); box_(w("dust",0),[74,77,81,79,77],.4,.16)
put(mus,w("sis",0),pad([46,53,58,62],1.3),.42,0,.6); put(mus,w("sis",5)-.05,pad([50,57,62,66],1.3),.5,0,.7); box_(w("sis",0),[77,81,86,85,86,90],.36,.18)
put(mus,w("hug",0)-.05,pad([50,57,62,66,69],1.8,2000),.6,0,.8); put(mus,w("hug",0),choir([62,66,69,74],1.6),.25,0,1.0); box_(w("hug",0),[86,85,81,78],.3,.17)
put(mus,w("but",0),pad([37,44,49,56],2.6,900),.55,0,.6); box_(w("who",0),[73,72,68],.42,.14)
drive(w("vote",0)-.05,w("tell",0)-.05,1.1); put(mus,w("vote",7),choir([48,55,58,61],2.0),.18,0,.8); put(mus,w("tell",0),pad([38,45,50,53],TOT-w("tell",0)-.02,1100),.55,0,.6); box_(w("tell",0),[81,77,74,73],.36,.17)
# ---- the hook
put(fx,0,boom(1.5,34),1.0,0,.4); put(fx,0,hum(.6,56),.7,.3); put(fx,.36,whoosh(.4,200,4200),1.3); put(fx,.62,boom(1.0,42),.8,0,.3)
put(fx,w("hook",4)-.05,whoosh(.55,3800,250),1.2); put(fx,w("hook",4),hum(.6,64),.8); put(fx,w("hook",6),bp(nz(.12),3000,9000)*np.exp(-tt(.12)/.03),.7,0,.2)
put(fx,w("hook",9),pluck(88,.3),.3,.3,.4)
for i in range(5): put(fx,w("empty",0)+i*.17,taiko(130),.25,(-1)**i*.3,.1)
put(fx,w("empty",4)+.05,whoosh(.25,300,2500),.5); put(fx,w("empty",6)+.26,clang(1240,1.6),.7,-.2,.6); put(fx,w("empty",6)+.26,bellt(1760,1.2),.35,-.2,.6)
put(fx,ttl,clang(880,1.8),.75,0,.8); put(fx,ttl,boom(1.8),1,0,.3); put(fx,ttl+.15,taiko(80),.5,0,.3)
# ---- the rule
put(fx,w("rule",0),hum(.9,54),.6); put(fx,w("rule",0),shimmer(.6,80),.3); put(fx,w("rule",7),beat2(),.8,0,.2); put(fx,w("rule",8),pluck(86,.3),.3,0,.3); put(fx,w("rule",8)+.12,pluck(90,.3),.3,0,.3)
put(fx,w("rule",12)+.37,crunch(.7,45),.9); put(fx,w("rule",12)+.37,bp(nz(.9),2500,9000)*np.exp(-tt(.9)/.35),.4,0,.4); put(fx,w("rule",16)+.15,pluck(57,.4),.35,.3,.3)
# ---- I pick B
put(fx,w("pick",5),whoosh(.3,250,3000),.7); put(fx,w("pick",7),taiko(110),.8); put(fx,w("pick",7),bellt(1046,1.0),.5,-.4,.5)
put(fx,w("say",0)-.04,boom(1.0,42),.8,0,.3); put(fx,w("say",3)-.04,clang(620,1.2),.5,0,.6); put(fx,w("say",3)-.04,boom(1.1,38),.8,0,.3)
put(fx,w("half",0),riser(brk-w("half",0)),.4); put(fx,brk,clang(400,1.8),.9,0,.7); put(fx,brk,crunch(.8,60),1.1); put(fx,brk,boom(1.6,32),1.2,0,.4)
put(fx,w("half",4)+.05,hum(1.0,50),.6,-.4); put(fx,w("half",6),bellt(196,1.2),.35,0,.7)
put(fx,w("right",0)+.15,pluck(81,.3),.3,0,.3); put(fx,w("right",0)+.28,pluck(74,.4),.3,0,.3)
put(fx,tab-.3,whoosh(.38,250,4000),1.2,.2); put(fx,tab,crunch(.9,70),1.3); put(fx,tab,boom(1.5,34),1.2,0,.4)
# ---- the sandwich
put(fx,w("pip",0)+.28,whoosh(.35,400,3500),.9); put(fx,w("pip",3)-.05,whoosh(.45,1200,500),.6)
for i in range(3): put(fx,w("pip",3)+i*.15,pluck(74+i*3,.2),.25,(-1)**i*.3,.2)
put(fx,w("pip",4)+.24,taiko(170)[:int(.15*SR)],.9)
for i in range(3): put(fx,w("pip",4)+.36+i*.17,crunch(.1,9),.55,0,.1)
# ---- the crown
put(fx,w("aim",0)+.2,whoosh(.4,200,4200),1.3); put(fx,w("aim",0)+.47,boom(1.0,42),.8,0,.3); put(fx,w("aim",4),hum(1.2,58),.9); put(fx,w("aim",4),shimmer(1.0,84),.3,0,.8)
put(fx,w("crown",3),bellt(1318,.5),.3,0,.4); put(fx,w("crown",3)+.2,bellt(1318,.5),.3,0,.4); put(fx,w("crown",5)+.05,bellt(1760,.9),.4,0,.5)
for i in range(7): put(fx,w("still",0)+i*.15,taiko(125),.4,(-1)**i*.4,.1)
put(fx,w("still",4)-.05,bp(nz(1.4),250,900)*np.hanning(int(1.4*SR)),.35,0,.4)
put(fx,off-.34,whoosh(.4,200,4400),1.4); put(fx,off,clang(1150,2.0),1.0,0,.8); put(fx,off,boom(1.6,34),1.2,0,.4)
for i in range(5): put(fx,w("off",3)+.1+i*.1,whoosh(.12,900,2200),.35,(-1)**i*.5)
put(fx,w("off",5)+.62,clang(1700,.7),.55,-.4,.5); put(fx,w("off",5)+.8,clang(1900,.4),.3,-.4,.5)
# ---- everything comes back
put(fx,rem,riser(.42),.4); put(fx,w("mem",2),boom(1.8,30),1.0,0,.5); put(fx,w("mem",2),shimmer(1.4,86),.6,0,.9)
for i in range(6): put(fx,w("mem",2)+.05+i*.09,pluck(74+[0,3,7,10,12,15][i],.4),.3,(-1)**i*.5,.6)
for i in range(3): put(fx,w("room",0)-.05+i*.26,(lambda t:np.sin(2*np.pi*np.cumsum(240+500*t)/SR)*np.exp(-t/.09))(tt(.25)),.4,(-1)**i*.5,.3)
put(fx,w("room",2),bellt(1174,1.0),.25,.2,.7); put(fx,w("room",4),shimmer(.9,88),.35,0,.8)
for i in range(9): bite(w("ate",0)+.02+i*.21,.8-.04*i,(-1)**i*.15)
put(fx,w("ate",0)-.05,hum(1.7,40),.8,0,.3); put(fx,w("you",2)+.36,clang(500,1.4),.5,0,.8); put(fx,w("you",2)+.36,boom(1.1,40),.6,0,.4)
put(fx,dst,crunch(.8,50),.8); put(fx,dst,bp(nz(1.4),2500,9000)*np.exp(-tt(1.4)/.5),.45,0,.5); put(fx,w("dust",6)+.35,taiko(75),.4,.3,.3)
put(fx,w("sis",0)+.75,bellt(1568,1.0),.16,.2,.8); put(fx,w("sis",8),shimmer(1.2,86),.5,0,.9)
for i in range(3): put(fx,w("hug",0)-.05+i*.14,taiko(130),.3,-.4+i*.2,.1)
put(fx,w("hug",2)-.02,bp(nz(.3),200,900)*np.exp(-tt(.3)/.1),.7,0,.2)
put(fx,w("but",0)+.1,bellt(1864,1.2),.35,.2,.8); put(fx,w("but",3)-.05,boom(1.5,32),1.0,0,.5)
for i in range(3): bite(w("but",3)+.33+i*.21,.8)
put(fx,w("who",2)+.12,beat2(),1.0,0,.2); put(fx,w("who",2)+.45,beat2(),.8,0,.2)
# ---- the vote
put(fx,w("vote",1),bellt(1318,.9),.4,.4,.4); put(fx,w("vote",3),whoosh(.4,250,2500),.6); put(fx,w("vote",4),bp(nz(.7),150,700)*np.hanning(int(.7*SR)),.5,0,.2); put(fx,w("vote",7),bellt(1046,.9),.4,-.4,.4); put(fx,w("vote",7),boom(1.2,34),.8,0,.5)
q=w("vote",9)-.05+.35
while q<w("tell",0)-.05: put(fx,q,clang(820,.9),.75,-.1,.6); put(fx,q,taiko(100),.7,0,.2); q+=.55
put(fx,w("tell",0),boom(1.2,36),.8,0,.4); put(fx,w("tell",0),riser(fin-w("tell",0)),.4)
for i in range(4): put(fx,w("tell",1)+i*.32,beat2(),.7,0,.2)
put(fx,fin,bellt(294,1.8),.5,0,.9); put(fx,fin,taiko(150)[:int(.2*SR)],.8,0,.3); put(fx,fin,boom(1.2,32),.9,0,.5)
