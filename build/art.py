ARCS={5:('','#C23B33'),6:('','#2F62C9')}
def mix(c,d,p):
    a=[int(c[i:i+2],16) for i in(1,3,5)]; b=[int(d[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(u*(1-p)+v*p) for u,v in zip(a,b))
def art(m,col,aw,ah,seed):
    r=random.Random(seed); dk=mix(col,'#0B1118',.62); md=mix(col,'#0B1118',.25); lt=mix(col,'#ffffff',.55); hl=mix(col,'#ffffff',.82)
    s=[f'<defs><linearGradient id="sky{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(dk,"#000000",.35)}"/><stop offset="1" stop-color="{md}"/></linearGradient></defs><rect width="{aw}" height="{ah}" fill="url(#sky{seed})"/>']
    A=s.append
    def ci(x,y,q,f,o=1): A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{q:.1f}" fill="{f}"'+(f' opacity="{o}"' if o!=1 else '')+'/>')
    def pl(p,f,o=1): A(f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x,y in p)}" fill="{f}"'+(f' opacity="{o}"' if o!=1 else '')+'/>')
    def pa(d,st,sw=3,f='none',o=1): A(f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{sw}"'+(f' opacity="{o}"' if o!=1 else '')+'/>')
    def stars(n=22):
        for _ in range(n*max(1,ah//130)): ci(r.random()*aw,r.random()*ah,r.choice([1,1.4,2]),hl,.8)
    def bld(base,f,mn,mx,win=None):
        x=-4
        while x<aw:
            q=r.randint(12,24); h=r.randint(mn,mx); A(f'<rect x="{x}" y="{base-h}" width="{q}" height="{h}" fill="{f}"/>')
            if win:
                for _ in range(h//18): A(f'<rect x="{x+r.randint(3,q-6)}" y="{base-h+r.randint(5,max(6,h-8))}" width="3" height="4" fill="{win}"/>')
            x+=q
    if m in('desert','dunes'):
        ci(aw*(.7 if m=='desert' else .35),ah*.3,17,hl)
        pa(f'M0 {ah*.6} Q {aw*.3} {ah*.42} {aw*.6} {ah*.62} T {aw} {ah*.55} V {ah} H 0 Z','none',0,md); pa(f'M0 {ah*.8} Q {aw*.4} {ah*.6} {aw} {ah*.86} V {ah} H 0 Z','none',0,lt)
        if m=='dunes': pl([(aw*.62,ah*.6),(aw*.8,ah*.3),(aw*.98,ah*.6)],lt,.75)
    elif m=='storm':
        for i in range(5): ci(aw*(.1+.2*i),ah*.16+r.randint(-6,6),24,md)
        pl([(aw*.55,ah*.25),(aw*.36,ah*.62),(aw*.5,ah*.6),(aw*.4,ah*.95),(aw*.68,ah*.5),(aw*.54,ah*.52),(aw*.66,ah*.25)],hl)
    elif m=='road':
        ci(aw*.5,ah*.42,24,lt); pl([(0,ah),(aw*.45,ah*.42),(aw*.55,ah*.42),(aw,ah)],md)
        for i in range(4): pl([(aw*.5-1-i*1.3,ah*(.5+.13*i)),(aw*.5+1+i*1.3,ah*(.5+.13*i)),(aw*.5+2+i*1.6,ah*(.57+.13*i)),(aw*.5-2-i*1.6,ah*(.57+.13*i))],hl)
    elif m=='aurora':
        stars(16)
        for i in range(4): pa(f'M {-10} {ah*(.2+.13*i)} C {aw*.3} {ah*(-.05+.2*i)}, {aw*.6} {ah*(.6+.08*i)}, {aw+10} {ah*(.15+.14*i)}',[lt,md,hl,md][i],8,o=.75)
        pl([(0,ah),(aw*.25,ah*.68),(aw*.45,ah*.85),(aw*.75,ah*.6),(aw,ah*.86),(aw,ah)],mix(dk,'#000000',.4))
    elif m=='beams':
        for a in(.12,.38,.7): pl([(aw*a,ah),(aw*(a+.16),0),(aw*(a+.42),0)],lt,.45)
        bld(ah,mix(dk,'#000000',.4),14,34)
    elif m=='snow':
        pl([(0,ah*.75),(aw*.3,ah*.3),(aw*.55,ah*.75)],md); pl([(aw*.35,ah*.75),(aw*.7,ah*.2),(aw,ah*.75)],lt); A(f'<rect y="{ah*.74}" width="{aw}" height="{ah*.3}" fill="{hl}"/>')
        for x in(14,34,96,116): pl([(x-9,ah*.84),(x,ah*.48),(x+9,ah*.84)],dk)
        for _ in range(16): ci(r.random()*aw,r.random()*ah*.7,1.5,'#ffffff')
    elif m=='eclipse': stars(14); ci(aw*.5,ah*.48,34,hl); ci(aw*.5,ah*.48,31,lt); ci(aw*.54,ah*.46,29,mix(dk,'#000000',.4))
    elif m=='skyline':
        ci(aw*r.choice([.25,.5,.75]),ah*.32,20,lt); bld(ah,md,30,66); bld(ah,mix(dk,'#000000',.35),16,44,hl)
    elif m=='rain':
        bld(ah,md,34,74); bld(ah,mix(dk,'#000000',.35),16,44,lt)
        for _ in range(26):
            x=r.random()*aw;y=r.random()*ah; pa(f'M{x:.0f} {y:.0f} l-4 13',hl,1.4,o=.7)
    elif m in('planets',):
        stars(26)
        for k in range(max(1,ah//260)+1):
            cx=r.uniform(.15,.85)*aw; cy=(k+.5)/(max(1,ah//260)+1)*ah+r.uniform(-14,14); q=r.uniform(14,26 if ah<200 else 46)
            ci(cx,cy,q,[lt,md,hl][(k+seed)%3]);
            if (k+seed)%2: A(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{q*1.7:.0f}" ry="{q*.35:.0f}" fill="none" stroke="{hl}" stroke-width="3" transform="rotate(-18 {cx:.0f} {cy:.0f})"/>')
    elif m=='circuit':
        for i in range(int(aw/18)+1):
            x=8+i*18; y=0
            d=f'M{x} 0'
            while y<ah:
                y+=r.randint(16,40); d+=f' V{min(y,ah)}'
                if r.random()<.5: x2=max(4,min(aw-4,x+r.choice([-9,9]))); d+=f' H{x2}'; x=x2
                if r.random()<.5: ci(x,min(y,ah-4),4,hl)
            pa(d,[lt,md][i%2],2.5)
    elif m=='grass':
        ci(aw*.7,ah*.3,18,lt)
        for i in range(16): x=i*9; h=r.randint(40,95); pa(f'M{x} {ah} Q {x+r.randint(-4,4)} {ah-h*.6} {x+r.randint(-16,16)} {ah-h}',[md,lt,mix(dk,'#000000',.3)][i%3],6)
    elif m=='split':
        pl([(0,0),(aw,0),(aw,ah*.0),(0,ah)],mix(ARCS[6][1],'#0B1118',.35)); pl([(aw,0),(aw,ah),(0,ah)],mix(ARCS[5][1],'#0B1118',.35)); pa(f'M{aw} 0 L0 {ah}','#ffffff',5)
        for i in range(8): pa(f'M{r.random()*aw:.0f} {r.random()*ah:.0f} l{r.randint(-60,60)} {r.randint(-60,60)}','#ffffff',1.5,o=.5)
    elif m=='kaleido':
        cx,cy=aw/2,ah/2
        for ring in(70,50,32,16):
            for i in range(12):
                a=i*math.pi/6+ring*.03; b=a+math.pi/12
                pl([(cx,cy),(cx+ring*1.3*math.cos(a),cy+ring*1.3*math.sin(a)),(cx+ring*1.3*math.cos(b),cy+ring*1.3*math.sin(b))],[lt,md,hl,md][(ring//10+i)%4],.8)
    elif m=='arena':
        for i in range(5): A(f'<ellipse cx="{aw/2}" cy="{ah*.95}" rx="{94-15*i}" ry="{76-13*i}" fill="{[md,lt,md,hl,dk][i]}"/>')
        for i in range(8): ci(10+i*17,ah*.12,2.5,hl)
    elif m=='sunhill':
        ci(aw*.5,ah*.5,30,lt); pa(f'M0 {ah*.7} Q {aw*.3} {ah*.5} {aw} {ah*.75} V{ah} H0Z','none',0,md)
        x=aw*.72; pa(f'M{x} {ah*.86} V{ah*.45}',mix(dk,'#000000',.4),5); A(f'<ellipse cx="{x}" cy="{ah*.42}" rx="30" ry="8" fill="{mix(dk,"#000000",.4)}"/>'); pa(f'M0 {ah*.88} Q {aw*.5} {ah*.76} {aw} {ah*.9} V{ah} H0Z','none',0,mix(dk,'#000000',.4))
    elif m=='hex':
        for j in range(5):
            for i in range(6):
                cx=i*27+(j%2)*13.5; cy=j*23+6; pl([(cx+13*math.cos(math.pi/6+k*math.pi/3),cy+13*math.sin(math.pi/6+k*math.pi/3)) for k in range(6)],r.choice([dk,md,md,lt,hl]))
    elif m=='burst':
        cx,cy=aw/2,ah*.55
        for i in range(18):
            a=i*math.pi/9; pl([(cx,cy),(cx+110*math.cos(a),cy+110*math.sin(a)),(cx+110*math.cos(a+.17),cy+110*math.sin(a+.17))],[lt,md][i%2])
        ci(cx,cy,14,hl)
    elif m=='dawn':
        for i in range(36): A(f'<rect y="{ah*i/36:.0f}" width="{aw}" height="{ah/36+1:.0f}" fill="{mix(dk,lt,i/42)}"/>')
        ci(aw/2,ah*.93,70,hl)
        for _ in range(110):
            y=r.random()**1.6*ah; ci(r.random()*aw,y,r.uniform(1,3),hl,.8)
    elif m=='canal':
        ci(aw*.25,ah*.25,13,hl); bld(ah*.68,md,24,52,hl); A(f'<rect y="{ah*.68}" width="{aw}" height="{ah*.4}" fill="{lt}"/>')
        for i in range(4): pa(f'M{r.randint(0,40)} {ah*(.75+.07*i)} h{r.randint(30,80)}',dk,2.5)
    elif m=='tv':
        A(f'<rect x="{aw*.16}" y="{ah*.26}" width="{aw*.68}" height="{ah*.58}" rx="12" fill="{lt}"/><rect x="{aw*.22}" y="{ah*.33}" width="{aw*.44}" height="{ah*.44}" rx="9" fill="{hl}"/>'); pa(f'M{aw*.5} {ah*.26} L{aw*.34} {ah*.06} M{aw*.5} {ah*.26} L{aw*.68} {ah*.06}',lt,4)
        ci(aw*.75,ah*.42,5,dk); ci(aw*.75,ah*.58,5,dk); pa(f'M{aw*.25} {ah*.5} h{aw*.36} M{aw*.25} {ah*.6} h{aw*.25}',md,3)
    elif m=='mountain': ci(aw*.75,ah*.25,14,hl); pl([(0,ah),(aw*.35,ah*.25),(aw*.8,ah)],lt); pl([(aw*.3,ah),(aw*.72,ah*.42),(aw*1.1,ah)],md); pl([(aw*.35,ah*.25),(aw*.25,ah*.45),(aw*.35,ah*.4),(aw*.46,ah*.45)],hl)
    elif m=='branches':
        cy=ah*.5; pa(f'M0 {cy} H{aw}',hl,6)
        for i in range(7): x=8+i*17; d=r.choice([-1,1]); pa(f'M{x} {cy} C{x+22} {cy},{x+20} {cy+d*20},{x+34} {cy+d*r.randint(26,46)}',[lt,md][i%2],3.5)
    elif m=='forest':
        ci(aw*.55,ah*.3,18,hl)
        for i in range(9): x=i*17; h=r.randint(50,86); pl([(x-15,ah),(x,ah-h),(x+15,ah)],[md,mix(dk,'#000000',.35),mix(md,lt,.4)][i%3])
    elif m=='ocean':
        ci(aw*.3,ah*.3,16,hl)
        for i in range(4):
            y=ah*(.45+.14*i); d=f'M-10 {y:.0f}'+''.join(f' q 15 {-14 if k%2==0 else 14} 30 0' for k in range(6)); pa(d+f' V{ah} H-10 Z','none',0,[lt,md,mix(md,lt,.5),mix(dk,'#000000',.2)][i])
    elif m=='lights':
        for i in range(5):
            y=8+i*20; pa(f'M0 {y} Q{aw/2} {y+18} {aw} {y}',md,2)
            for k in range(8): x=8+k*17; q=x/aw; ci(x,y+36*q*(1-q)*1+4,4.5,[hl,ARCS[5][1],'#5cc46a',lt][(i+k)%4])
    elif m=='shards':
        cx,cy=aw/2,ah/2
        for i in range(11):
            a=i*2*math.pi/11; b=a+2*math.pi/11-.06; q=r.uniform(50,100); pl([(cx+12*math.cos(a),cy+12*math.sin(a)),(cx+q*math.cos(a),cy+q*math.sin(a)),(cx+q*math.cos(b),cy+q*math.sin(b)),(cx+12*math.cos(b),cy+12*math.sin(b))],[lt,md,hl][i%3],.9)
    elif m=='comic':
        for i in range(9):
            for j in range(7): ci(8+i*16,6+j*17,2+j*.9,lt)
        pl([(aw*.5+(44 if k%2 else 26)*math.cos(k*math.pi/9),ah*.5+(34 if k%2 else 20)*math.sin(k*math.pi/9)) for k in range(18)],hl)
    elif m=='columns':
        pl([(aw*.12,ah*.32),(aw*.5,ah*.08),(aw*.88,ah*.32)],lt)
        for i in range(5): A(f'<rect x="{aw*.17+i*aw*.147:.0f}" y="{ah*.36}" width="11" height="{ah*.46}" fill="{hl}"/>')
        A(f'<rect x="{aw*.1}" y="{ah*.84}" width="{aw*.8}" height="8" fill="{lt}"/>')
    elif m=='bubbles':
        for _ in range(26): q=r.uniform(4,22); ci(r.random()*aw,r.random()*ah,q,r.choice([lt,md,md,hl]),.65)
    elif m=='masks':
        for i in range(6): A(f'<ellipse cx="{aw*(.12+.155*i):.0f}" cy="{ah*.5}" rx="22" ry="38" fill="{[md,lt][i%2]}" opacity=".85"/>')
        ci(aw*.5,ah*.5,5,hl)
    elif m=='ripples':
        for q in(66,52,38,24,10): A(f'<circle cx="{aw/2}" cy="{ah/2}" r="{q}" fill="none" stroke="{[lt,md][(q//14)%2]}" stroke-width="6"/>')
    elif m=='wasteland':
        ci(aw*.3,ah*.35,22,hl); pl([(0,ah),(0,ah*.7),(aw*.2,ah*.74),(aw*.3,ah*.45),(aw*.36,ah*.45),(aw*.42,ah*.72),(aw*.7,ah*.68),(aw*.76,ah*.3),(aw*.9,ah*.36),(aw,ah*.7),(aw,ah)],md); A(f'<rect y="{ah*.84}" width="{aw}" height="{ah*.2}" fill="{lt}"/>')
    elif m=='void':
        for i,q in enumerate((190,96,66,40)): A(f'<rect x="{aw/2-q*.75}" y="{ah/2-q*.6}" width="{q*1.5}" height="{q*1.2}" fill="{[ "#3c3c46","#6b6b78","#a5a5b2","#000000"][i]}" transform="rotate({i*9} {aw/2} {ah/2})"/>')
    elif m=='gears':
        for cx,cy,q,f in((aw*.36,ah*.42,26,lt),(aw*.76,ah*.68,19,hl)):
            for k in range(10): A(f'<rect x="{cx-4}" y="{cy-q-6}" width="8" height="12" fill="{f}" transform="rotate({k*36} {cx} {cy})"/>')
            ci(cx,cy,q,f); ci(cx,cy,q*.4,dk)
    elif m=='retro':
        stars(12); pl([(aw*.5-10,ah*.8),(aw*.5,ah*.12),(aw*.5+10,ah*.8)],hl); pl([(aw*.5-32,ah*.95),(aw*.5-8,ah*.5),(aw*.5-8,ah*.84)],lt); pl([(aw*.5+32,ah*.95),(aw*.5+8,ah*.5),(aw*.5+8,ah*.84)],lt); A(f'<ellipse cx="{aw/2}" cy="{ah*.56}" rx="46" ry="9" fill="none" stroke="{lt}" stroke-width="4"/>')
    elif m=='stage':
        pl([(aw*.5,0),(aw*.2,ah*.86),(aw*.8,ah*.86)],hl,.75); A(f'<ellipse cx="{aw/2}" cy="{ah*.86}" rx="{aw*.32}" ry="9" fill="{hl}"/>')
        for i in range(4): A(f'<rect x="{i*8}" y="0" width="7" height="{ah}" fill="{[md,lt][i%2]}"/><rect x="{aw-i*8-7}" y="0" width="7" height="{ah}" fill="{[md,lt][i%2]}"/>')
    elif m=='city':
        for i in range(10): A(f'<rect y="{ah*i/10:.0f}" width="{aw}" height="{ah/10+1:.0f}" fill="{mix(dk,md,i/10)}"/>')
        ci(aw*.65,ah*.12,34,hl); bld(ah,mix(dk,lt,.35),int(ah*.35),int(ah*.8),hl); bld(ah,mix(dk,'#000000',.3),int(ah*.15),int(ah*.5),lt)
    elif m=='fracture':
        for i in range(16):
            y=ah*i/16; pl([(0,y),(aw,y+r.randint(-60,60)),(aw,y+ah/16+r.randint(-30,60)),(0,y+ah/14)],[dk,md,mix(dk,'#000000',.4),md][i%4])
        x=aw*.5; d=f'M{x} 0'; y=0
        while y<ah: y+=r.randint(40,90); d+=f' L{aw*r.uniform(.2,.8):.0f} {y}'
        pa(d,hl,5); pa(d,'#ffffff',1.5)
    return ''.join(s)

def person(x,b,h,f,cape=False):
    k=h/100
    p=lambda u,v:f'{x+u*k:.1f} {b-v*k:.1f}'
    return (f'<circle cx="{x}" cy="{b-92*k:.1f}" r="{7.5*k:.1f}" fill="{f}"/><path d="M {p(-4,84)} L {p(-15,79)} L {p(-20,48)} L {p(-15,46)} L {p(-11,66)} L {p(-10,46)} L {p(-13,0)} L {p(-4,0)} L {p(0,40)} L {p(4,0)} L {p(13,0)} L {p(10,46)} L {p(11,66)} L {p(15,46)} L {p(20,48)} L {p(15,79)} L {p(4,84)} Z" fill="{f}"/>')
CNT=[0]
def poster(n,m,col,aw,ah,fig):
    CNT[0]+=1
    vw=118; vh=math.ceil(118*ah/aw)+1
    a=art(m,col,vw,vh,1000+CNT[0])
    s=f'<g transform="scale({aw/vw:.4f})">{a}'
    sil='#070A0F'
    ab={'beams','burst','circuit','kaleido','shards','comic','hex','split','fracture','ripples','void','bubbles','masks','branches','planets','eclipse','arena','dawn','stage'}
    if fig:
        if n in('iw',): s+=person(24,vh*.93,38,sil)+person(43,vh*.95,46,sil)+person(63,vh*.96,54,sil)+person(84,vh*.95,46,sil)+person(101,vh*.93,38,sil)
        elif n in('gotg','g2','g3'): s+=''.join(person(x,vh*.95,h,sil) for x,h in((22,40),(42,52),(60,46),(78,54),(97,30)))
        elif n in('tb','mv','lt','mom','dd'): s+=person(35,vh*.94,56,sil)+person(60,vh*.96,70,sil)+person(86,vh*.94,56,sil)
        elif n in('faws','eg','qm','wf','vq'): s+=person(43,vh*.95,66,sil)+person(76,vh*.95,62,sil)
        else:
            k=CNT[0]; s+=person([59,38,80,59,46,74][k%6],vh*.96,[82,60,70,48,92,64][k%6],sil)
        s+=f'<path d="M0 {vh*.93:.0f} Q 59 {vh*.9:.0f} 118 {vh*.93:.0f} V {vh} H 0 Z" fill="{sil}"/>'
    s+='</g>'
    return s
