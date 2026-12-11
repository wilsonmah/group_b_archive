# Porsche 959 Paris-Dakar coachwork, lofted from smooth cross-sections in the 911 family shape.
# Metres; x to the car's left, y up, z forward, origin on the ground midway between the axles.
# Published figures: wheelbase 2.272 m, length 4.26 m, width 1.84 m. Heights were measured
# against the wheel diameter in side, front 3/4 and studio photographs of the Rothmans 186 and 187
# cars: sill about 0.30 m, window sill 1.02 m, roof 1.41 m, headlamp centres 0.80 m.
mat('Rblue','1F3F9A',.12,.30)
FZ,RZ=1.136,-1.136          # axle stations
TR=.360                     # rolling radius (tall rally tyres)
FX,RX=.752,.775             # wheel-centre half tracks
RA,RV=.415,.440              # wheel-arch half-length and height above the hub (photos: arches hug the tyres)
ZN,ZT=2.030,-2.230          # nose and tail faces
DZ0,DZ1=-.600,.600          # door shut lines (rear and front edge of the door)
ZW=.580                     # windscreen base at the A-pillar
BELT=1.020                  # window sill
def sm(t):t=clamp(t,0,1);return t*t*(3-2*t)
def arch_y(z,zc):
    d=abs(z-zc);return TR+RV*sqrt(1-(d/RA)**2) if d<RA else -1

# ── Section parameters along the car ─────────────────────────────────────────────────────
# ws: half-width at the shoulder; ys: shoulder height; (xc,yc): the crest where the side turns
# onto the top (front-wing crest over the headlamp, window sill, rear-hip crest); ycen: centreline
# height of the top (bonnet, cowl, engine lid); hw: how far in from the crest the front-wing
# hump falls to the bonnet.
WS=[(ZT,.730),(-2.20,.800),(-2.15,.850),(-1.95,.915),(-1.45,.935),(-.95,.905),(-.55,.862),(.00,.855),(.55,.858),(.80,.895),(1.15,.905),(1.55,.885),(1.84,.830),(1.90,.808),(1.95,.778),(1.98,.742),(2.00,.700),(2.015,.640),(2.025,.560),(ZN,.470)]
YS=[(ZT,.600),(-1.90,.640),(-1.10,.650),(-.50,.625),(.60,.615),(1.30,.605),(1.80,.580),(ZN,.545)]
XCR=[(ZT,.580),(-2.10,.670),(-1.80,.725),(-1.30,.765),(-.95,.795),(-.50,.805),(.62,.805),(.80,.700),(1.00,.625),(1.40,.600),(1.75,.600),(1.89,.600),(1.93,.610),(1.98,.620),(ZN,.620)]
YCR=[(ZT,.900),(-2.10,.950),(-1.80,.990),(-1.30,1.020),(-.95,1.045),(-.50,1.030),(.00,1.022),(.62,1.020),(.80,1.008),(1.10,.994),(1.45,.972),(1.70,.952),(1.82,.938),(1.85,.928),(1.87,.900),(1.90,.838),(1.92,.800),(1.94,.760),(1.96,.720),(1.98,.700),(ZN,.695)]
YCEN=[(ZT,.935),(-2.06,.985),(-1.70,1.020),(-1.30,1.055),(-1.18,1.070),(-1.00,1.080),(.62,1.080),(.70,1.030),(.90,.985),(1.20,.930),(1.50,.865),(1.75,.808),(1.90,.785),(1.97,.775),(ZN,.770)]
HW=[(.62,.40),(.90,.30),(1.20,.22),(1.60,.19),(1.80,.22),(1.90,.25),(ZN,.25)]
def P(tab,z):return sinterp(z,tab)
def body_floor(z):
    if z>1.75:return .300+.125*sm((z-1.75)/.28)   # bumper's lower edge rises to about 0.43 m
    if z<-1.70:return .320
    return .300
def bottom(z):return max(body_floor(z),arch_y(z,FZ),arch_y(z,RZ))
def top_y(z,x):
    """Height of the top surface at station z and |x| inboard of the crest."""
    xc,yc,ycen=min(P(XCR,z),P(WS,z)-.01),P(YCR,z),P(YCEN,z)
    a=min(abs(x),xc)
    if z>0:
        # Front: a gently crowned bonnet with the wing hump rising to the crest over the lamp.
        yb=ycen-.025*(a/xc)**2;h=yc-(ycen-.025);d=(xc-a)/P(HW,z)
        return yb+h*((1-d*d)**2 if d<1 else 0)
    return yc+(ycen-yc)*sm(1-a/max(xc,.01))
NL,NU,NT=4,9,16            # samples: lower side, shoulder-to-crest, crest-to-centre
def section(z,top=True):
    """Half cross-section from the bottom edge to the centreline (x>=0)."""
    ws,ys,xc,yc=P(WS,z),P(YS,z),P(XCR,z),P(YCR,z)
    yc=max(yc,ys+.02);xc=min(xc,ws-.01)
    b=bottom(z);pts=[]
    e=.62
    def upper(a):return (xc+(ws-xc)*cos(a)**e,ys+(yc-ys)*sin(a)**e)
    if b<ys:
        for k in range(NL):
            y=b+(ys-b)*k/NL;tuck=.030*clamp((b+.05-y)/.05,0,1)**2
            pts.append((ws-tuck,y))
        a0=0
    else:
        a0=math.asin(clamp((b-ys)/(yc-ys),0,.999)**(1/e))
        pts+= [upper(a0)]*NL
    for k in range(NU+1):pts.append(upper(a0+(pi/2-a0)*k/NU))
    if top:
        for k in range(1,NT+1):
            t=k/NT;x=xc*(1-t)
            pts.append((x,top_y(z,x)))
    return pts
def side_x(z,y):
    """Outer skin x at height y (lower side and shoulder up to the crest)."""
    pts=section(z,False)
    if y<=pts[0][1]:return pts[0][0]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        if y0<=y<=y1 and y1>y0:return x0+(x1-x0)*(y-y0)/(y1-y0)
    return pts[-1][0]
def nose_pt(x,y,off=0.):
    """Point on the nose skin at lateral x and height y: on the flat bumper face, or round the
    wrapped corner; pushed out along the plan-view normal by off."""
    a=abs(x);sg=1 if x>=0 else -1
    if a<=side_x(ZN,y):return (x,y,ZN+off)
    lo,hi=1.70,ZN
    for _ in range(30):
        m=(lo+hi)/2
        if side_x(m,y)>a:lo=m
        else:hi=m
    z=(lo+hi)/2;d=(side_x(z+.004,y)-side_x(z-.004,y))/.008
    n=unit((1,0,-d));return (sg*(a+n[0]*off),y,z+n[2]*off)
def zstations(z0,z1,n,extra=()):
    zs=set(round(z,5) for z in seq(z0,z1,n))
    for zc in (FZ,RZ):
        for i in range(41):
            z=zc+RA*cos(pi*i/40)
            if z0<z<z1:zs.add(round(z,5))
    for z in extra:
        if z0<z<z1:zs.add(round(z,5))
    return sorted(zs)
def loft(z0,z1,n,top=True,mat='Ivory',sides=(-1,1),extra=()):
    zs=zstations(z0,z1,n,extra)
    secs=[section(z,top) for z in zs]
    for s in sides:
        for (za,A),(zb,B) in zip(zip(zs,secs),zip(zs[1:],secs[1:])):
            for k in range(len(A)-1):
                q=[(s*A[k][0],A[k][1],za),(s*B[k][0],B[k][1],zb),(s*B[k+1][0],B[k+1][1],zb),(s*A[k+1][0],A[k+1][1],za)]
                if q[0]==q[3] and q[1]==q[2]:continue
                face(q if s<0 else q[::-1],mat)
def arch_liner(zc,s):
    """Black wheel-arch liner from the outer skin in to the chassis, so the arches read dark."""
    a0=math.acos(clamp((body_floor(zc)-TR)/(RV-.006),-1,1))
    def f(a,t):
        z=zc+(RA-.006)*sin(a);y=TR+(RV-.006)*cos(a);xo=side_x(z,y)-.004
        return (s*(.50+(xo-.50)*t),y,z)
    grid(f,seq(-a0,a0,28),[0,1],'Black',s>0);grid(f,seq(-a0,a0,28),[0,1],'Black',s<0)
def cap(z,dz,mat='Ivory'):
    """Close the loft at station z with a fan to the centre."""
    sec=section(z,True);c=(0,(sec[0][1]+sec[-1][1])/2,z+dz)
    for s in (-1,1):
        for a,b in zip(sec,sec[1:]):
            q=[c,(s*a[0],a[1],z),(s*b[0],b[1],z)]
            face(q if s*dz>0 else q[::-1],mat)

# ── Front body ──────────────────────────────────────────────────────────────────────────────
group('nose','Front body','前车身',(0,.40,.80),'前车身：高耸的前翼子板与直立圆形大灯、低矮的前行李箱盖、前保险杠与进气格栅。')
part('Front wings and bonnet')
loft(DZ1,ZN,48,extra=seq(1.80,ZN,12))
cap(ZN,.0)
part('Wheel-arch liners')
for s in (-1,1):arch_liner(FZ,s)
part('Front wings and bonnet')
def bonnet(x,z):return (x,top_y(z,x),z)
for s in (-1,1):
    for z in (1.00,1.84):
        q=bonnet(s*.40,z);cyl(q,add(q,(0,.007,0)),.014,'Steel',14)
part('Headlamps')
# Round headlamps set into the fronts of the wing humps (911 family), measured on the museum and
# studio photos: about 0.20 m glass, centres 0.58 m out and 0.80 m up, tilted back about 28 deg
# with the hump face and toed out a little. Each sits deep in a dark bowl behind a white lip of
# the wing, with a chrome ring and a fluted clear lens over a silver reflector.
mat('Headlamp','8E979B',.85,.18)
HLX,HLC,HLZ=.580,.805,1.942
def lamp(s):return (s*HLX,HLC,HLZ),unit((s*.10,.53,1))
for s in (-1,1):
    c,n=lamp(s)
    shell(c,n,[(-.200,.134),(-.006,.134),(.000,.130),(.004,.124)],'Ivory',48)        # wing lip
    shell(c,n,[(.002,.124),(-.004,.110),(-.006,.101)],'Black',48)                   # dark bowl
    tor(add(c,mul(n,-.002)),n,.102,.005,'Steel',48,8)                               # chrome ring
    shell(c,n,[(-.007,.101),(-.009,.070),(-.011,.035),(-.012,.000)],'Headlamp',40)  # reflector
    shell(c,n,[(-.003,.099),(.002,.075),(.006,.040),(.007,.000)],'Optical glass',40)
    for r in (.030,.058,.084):tor(add(c,mul(n,.0072-.010*(r/.099)**2)),n,r,.0012,'Lens',40,4)  # lens flutes
    cyl(add(c,mul(n,-.010)),add(c,mul(n,-.004)),.022,'Steel',16)                    # bulb shield
part('Front bumper, intakes and indicators')
# Measured on the museum photo of the 187 car: the upper bumper carries two brass mesh panels in
# the gold band either side of a centre bar; below, the main black intake (V brace behind the
# mesh) spans about +/-0.33 m from 0.49 to 0.645 m; long amber indicators wrap round the corners
# just below the gold, with two black vents under each; a row of holes runs under the intake.
mat('Brass mesh','8A7743',.55,.45)
for s in (-1,1):
    box((s*.180,.6915,ZN+.004),(.300,.075,.008),'Black')
    for k in range(8):box((s*.180,.6605+k*.009,ZN+.009),(.290,.004,.003),'Brass mesh')
    box((s*.355,.705,ZN+.004),(.004,.120,.006),'Black')                 # bumper/bonnet shut line
grid(lambda x,y:nose_pt(x,y,.004),seq(-.33,.33,16),seq(.490,.645,8),'Black')
for k in range(9):box((0,.500+k*.017,ZN+.010),(.640,.003,.003),'Mesh')
for s in (-1,1):
    path([(0,.500,ZN+.002),(s*.27,.636,ZN+.002)],.009,'Charcoal',6)       # V brace behind the mesh
    us=seq(.375,.640,14)
    grid(lambda u,v:nose_pt(s*u,v,.004),us,[.536,.598],'Charcoal',s<0)   # indicator trim
    grid(lambda u,v:nose_pt(s*u,v,.009),seq(.383,.632,14),[.542,.592],'Amber',s<0)
    for y0 in (.478,.504):
        grid(lambda u,v:nose_pt(s*u,v,.004),seq(.42,.60,10),[y0,y0+.016],'Black',s<0)
    for k in range(8):
        x=s*(.050+k*.050);cyl((x,.458,ZN-.002),(x,.458,ZN+.006),.012,'Black',12)
part('Lower lip and skid plate')
# A ribbed blue under-guard sloping down and back from under the bumper.
def lip(x,t):return (x,.440-.180*t,ZN+.010-.280*t)
grid(lip,seq(-.50,.50,20),seq(0,1,4),'Rblue',True)
for k in range(11):
    x=-.45+k*.09;path([add(lip(x,.05),(0,.008,.006)),add(lip(x,.95),(0,.008,.006))],.007,'Rblue',4)
grid(lambda x,z:(x,.300,z),seq(-.62,.62,10),seq(1.55,1.74,4),'Charcoal')
# Black undertray closing the nose from the front arches to the bumper, so the inside of the white
# shell never shows under the corners.
grid(lambda u,z:(u*(side_x(z,bottom(z)+.003)-.004),bottom(z)+.002,z),seq(-1,1,16),zstations(1.60,ZN,24),'Black')

# ── Rear body ───────────────────────────────────────────────────────────────────────────────
group('tail','Rear body','后车身',(0,.55,-.85),'后车身：宽大后翼子板与椭圆中冷器进气口、发动机舱盖、白色 959 环形尾翼与中冷器散热片、琥珀色转向灯与红色尾灯、圆孔排、网格与后保险杠。')
part('Rear wings and engine lid')
loft(ZT,DZ0,44)
cap(ZT,0)
part('Wheel-arch liners')
for s in (-1,1):arch_liner(RZ,s)
part('Rear wings and engine lid')
def lid(u,z):
    xc=min(P(XCR,z),P(WS,z)-.01);x=u*xc;return (x,top_y(z,x),z)
part('Rear quarter intakes')
# Oval intercooler intakes let into the top of each rear wing ahead of the loop wing (photos):
# a black recess inside a raised white lip.
for s in (-1,1):
    def ip(t,r,lift):
        zc,zr=-1.635,.150;z=zc+zr*cos(t)*r
        uc,ur=.77,.15;u=s*(uc+ur*sin(t)*r)
        x,y,_=lid(u,z);return (x,y+lift,z)
    ts=seq(0,2*pi,28)
    for a,b in zip(ts,ts[1:]):
        for r0,r1,l0,l1,m in ((0,.80,.006,.006,'Black'),(.80,1.0,.014,.004,'Ivory')):
            q=[ip(a,r0,l0),ip(b,r0,l0),ip(b,r1,l1),ip(a,r1,l1)]
            face(q if s>0 else q[::-1],m)
part('Rear wing loop and intercooler intake')
# The 959's integrated loop wing: a blade across the tail joined to both rear wings, with the
# intercooler intake seen through the opening beneath it.
WY,WZ0,WZ1=1.050,-1.985,-2.170
WT=.035                     # blade thickness
def blade(u,t):
    z=WZ0+(WZ1-WZ0)*t;x=u*(P(XCR,z)-.03)
    return (x,WY+.012*sin(pi*t)-.008*u*u,z)
grid(blade,seq(-1,1,20),seq(0,1,5),'Ivory',True)
grid(lambda u,t:add(blade(u,t),(0,-WT,0)),seq(-1,1,20),seq(0,1,5),'Ivory')
grid(lambda u,t:(blade(u,0)[0],blade(u,0)[1]-WT*t,WZ0),seq(-1,1,20),[0,1],'Ivory')
grid(lambda u,t:(blade(u,1)[0],blade(u,1)[1]-WT*t,WZ1),seq(-1,1,20),[0,1],'Ivory')
zc=(WZ0+WZ1)/2;dk=top_y(zc,0)
for s in (-1,1):
    # Broad white pods rise from the tops of the rear wings to carry the blade (photos).
    xo=P(XCR,zc)-.03;y0=P(YCR,zc)-.04
    box((s*(xo-.075),(y0+WY-WT+.004)/2,zc),(.150,WY-WT+.004-y0,WZ0-WZ1),'Ivory')
# The intercooler fills the opening between the pods under the blade: dark core, bright fins.
xi=P(XCR,zc)-.03-.150;yb=WY-WT-.004
box((0,(dk+yb)/2,zc),(2*xi,yb-dk+.02,WZ0-WZ1-.03),'Black')
for k in range(int(2*xi/.022)):
    box((-xi+.011+k*.022,(dk+yb)/2,WZ1+.030),(.004,yb-dk,.030),'Steel')
part('Tail lamps and bumper')
TLY=.755
for s in (-1,1):
    # Large amber indicator at each outer corner, red lamp inboard of it (photos).
    box((s*.590,TLY,ZT-.004),(.180,.070,.012),'Amber')
    box((s*.430,TLY,ZT-.004),(.140,.070,.012),'Tail');box((s*.430,TLY,ZT-.011),(.13,.060,.003),'Smoke')
    # The indicator wraps round onto the side of the wing.
    grid(lambda t,y:(s*(side_x(ZT+.010+.060*t,y)+.003),y,ZT+.010+.060*t),[0,.5,1],seq(TLY-.035,TLY+.035,3),'Amber',s<0)
    # Black mesh grilles low in the bumper.
    for yy in (.585,.495):
        box((s*.470,yy,ZT-.004),(.220,.075,.012),'Black')
        for k in range(4):box((s*.470,yy-.026+k*.017,ZT-.011),(.214,.004,.003),'Mesh')
box((0,TLY,ZT-.004),(.720,.090,.010),'Rblue')
for s in (-1,1):                                                   # row of round vents between the lamps
    for k in range(5):cyl((s*(.060+k*.058),TLY,ZT-.002),(s*(.060+k*.058),TLY,ZT-.012),.021,'Black',16)
box((-.100,.520,ZT-.006),(.420,.090,.010),'Ivory')                    # registration plate, right of centre
cyl((.030,.330,ZT+.10),(.030,.330,ZT-.15),.034,'Exhaust',20);cyl((.030,.330,ZT-.15),(.030,.330,ZT-.152),.027,'Black',20)   # single tailpipe
grid(lambda x,z:(x,.310,z),seq(-.62,.62,10),seq(-2.20,-1.55,6),'Silver')

# ── Cabin ───────────────────────────────────────────────────────────────────────────────────
group('canopy','Roof and glazing','车顶与玻璃',(0,1.20,-.05),'圆润的 911 式车顶、大倾角前风挡、A 柱、后窗、黑色 C 柱侧窗与两盏红色车顶信标灯。')
HZ=.000                     # windscreen header (raked about 58 degrees, photos)
RZ0,RW0=-.600,-1.450        # top of the rear window / its foot
CROWN=.045                  # roof crown above the rails
# One smooth glasshouse edge from the A-pillar base over the roof rail to the rear-window foot,
# so the side window has the 911's rounded top.
EY=[(RW0,1.012),(-1.40,1.030),(-1.30,1.068),(-1.20,1.130),(-1.10,1.200),(-1.00,1.248),(-.90,1.285),(-.80,1.316),(-.70,1.332),(-.60,1.342),(-.45,1.348),(-.20,1.352),(-.05,1.349),(.10,1.320),(.20,1.267),(.30,1.204),(.40,1.134),(.50,1.064),(ZW,BELT)]
EX=[(RW0,.700),(-1.20,.675),(-1.00,.650),(-.80,.610),(-.55,.578),(-.20,.568),(.10,.570),(.30,.600),(.45,.630),(ZW,.665)]
def edge(z):
    """Outer edge of the glasshouse top (A-pillar, roof rail, rear-window side) at station z."""
    z=clamp(z,RW0,ZW);return (sinterp(z,EX),sinterp(z,EY))
def belt(z):
    if z>=DZ0:return (P(XCR,z),BELT)
    return (P(XCR,z),sinterp(z,[(RW0,P(YCR,RW0)),(-1.20,1.030),(-.95,1.040),(DZ0,BELT)]))
QT=[(-1.220,1.034),(-1.10,1.085),(-.90,1.180),(-.75,1.240),(-.65,1.270),(DZ0,1.285)]
def qtop(z):
    """Top of the black rear quarter window: well under the roof, so a broad white C-pillar
    sweeps over it to the tail (photos)."""
    (bx,by),(ex,ey)=belt(z),edge(z);hy=max(by,min(sinterp(clamp(z,-1.22,DZ0),QT),ey-.02))
    v=(hy-by)/(ey-by) if ey-by>1e-6 else 0
    return (bx+(ex-bx)*v,hy)
def head(z):
    """Top of the door glass: just under the roof rail, leaving the A-pillar width along the
    windscreen (photos)."""
    (bx,by),(ex,ey)=belt(z),edge(z)
    g=.015+.013*clamp(z/.20,0,1)
    hy=max(by,ey-g);v=(hy-by)/(ey-by) if ey-by>1e-6 else 0
    return (bx+(ex-bx)*v,hy)
def wind(u,t):
    z=ZW+(HZ-ZW)*t;x,y=edge(z)
    crown=.025+(CROWN-.025)*t
    return (u*x,y+crown*(1-u*u)+.014*sin(pi*t)*(1-u*u),z+(.050-.030*t)*(1-u*u))
part('Windscreen')
grid(wind,seq(-1,1,20),seq(0,1,12),'Glass')
for s in (-1,1):path([wind(s,t) for t in seq(0,1,14)],.012,'Black')
path([wind(u,0) for u in seq(-1,1,20)],.012,'Black');path([wind(u,1) for u in seq(-1,1,20)],.012,'Black')
part('Roof')
def roof(u,z):
    x,y=edge(z);return (u*x,y+CROWN*(1-u*u),z)
grid(roof,seq(-1,1,20),seq(RZ0,HZ,12),'Ivory',True)
part('Rear window')
def rglass(u,z):x,y=edge(z);return (u*(x-.045),y+CROWN*(1-u*u)+.002,z)
grid(rglass,seq(-1,1,18),seq(RW0,RZ0,12),'Glass',True)
for z in (RW0,RZ0):path([rglass(u,z) for u in seq(-1,1,14)],.008,'Black',6)
for s in (-1,1):path([rglass(s,z) for z in seq(RW0,RZ0,12)],.008,'Black',6)
for s in (-1,1):grid(lambda t,z:mix(rglass(s,z),roof(s,z),t),[0,1],seq(RW0,RZ0,12),'Ivory',s>0)
grid(lambda u,t:mix(rglass(u,RW0),lid(u,RW0-.02),t),seq(-1,1,18),[0,1],'Ivory')
part('Pillars and rear quarters')
for s in (-1,1):
    zs=sorted(set(seq(RW0,ZW,60))|{DZ0})
    for a,b in zip(zs,zs[1:]):
        # Over the door only the white flank above the glass belongs to the body.
        if DZ0<=a and b<=ZW:pa,pb=head(a),head(b)
        else:pa,pb=belt(a),belt(b)
        ea,eb=edge(a),edge(b)
        q=[(s*pa[0],pa[1],a),(s*pb[0],pb[1],b),(s*eb[0],eb[1],b),(s*ea[0],ea[1],a)]
        face(q if s<0 else q[::-1],'Ivory')
    # Rear quarter window, painted black on the rally car (Shell / 959 panel): from the belt to
    # the glass line, ending in a point where that line meets the belt.
    def qw(z,y):
        (bx,by),(hx,hy)=belt(z),qtop(z);v=(y-by)/(hy-by) if hy-by>1e-6 else 0
        return (s*(bx+(hx-bx)*v+.004),y,z)
    zq=[z for z in seq(-1.23,DZ0-.025,40) if qtop(z)[1]-belt(z)[1]>.004]
    for a,b in zip(zq,zq[1:]):
        q=[qw(a,belt(a)[1]+.006),qw(b,belt(b)[1]+.006),qw(b,qtop(b)[1]),qw(a,qtop(a)[1])]
        face(q if s<0 else q[::-1],'Black')
    path([qw(z,qtop(z)[1]) for z in zq],.006,'Black',6)
part('Roof beacons')
# Two red rally beacons on short stands at the back corners of the roof (photos).
for sx in (-1,1):
    pc=roof(sx*.62,RZ0+.04)
    cyl(pc,add(pc,(0,.040,0)),.010,'Gunmetal',8)
    box(add(pc,(0,.050,0)),(.110,.030,.090),'Ivory')
    box(add(pc,(0,.098,0)),(.100,.066,.080),'Tail')
    box(add(pc,(0,.134,0)),(.104,.008,.084),'Black')
part('Aerial')
ab=roof(.82,-.80)
cyl(ab,add(ab,(0,.012,0)),.012,'Black',16);cyl(add(ab,(0,.012,0)),add(ab,(.04,.42,-.30)),.0022,'Gunmetal',8)

# ── Doors ───────────────────────────────────────────────────────────────────────────────────
for s in (-1,1):
    group('door'+str(s),'Left door' if s>0 else 'Right door','左侧车门' if s>0 else '右侧车门',(s*1.15,.20,.10),'车门、黑框侧窗、门把手与外后视镜。')
    part('Door outer skin')
    loft(DZ0,DZ1,16,top=False,sides=(s,))
    for z in (DZ0,DZ1):path([(s*(side_x(z,y)+.003),y,z) for y in seq(bottom(z),BELT,8)],.004,'Black',6)
    box((s*(side_x(-.45,.925)+.006),.925,-.45),(.012,.026,.16),'Black')
    part('Side window and mirror')
    zs=[z for z in seq(DZ0+.020,ZW,30) if head(z)[1]-BELT>.002]
    for a,b in zip(zs,zs[1:]):
        pa,pb=belt(a),belt(b);ea,eb=head(a),head(b)
        q=[(s*pa[0],pa[1],a),(s*pb[0],pb[1],b),(s*eb[0],eb[1],b),(s*ea[0],ea[1],a)]
        face(q if s<0 else q[::-1],'Glass')
    path([(s*belt(z)[0],belt(z)[1],z) for z in seq(DZ0,ZW,10)],.010,'Black',6)
    path([(s*head(z)[0],head(z)[1],z) for z in zs],.012,'Black',6)
    path([(s*belt(DZ0+.02)[0],BELT,DZ0+.02),(s*head(DZ0+.02)[0],head(DZ0+.02)[1],DZ0+.02)],.016,'Black',6)
    # Black door mirror on the front corner of the door glass, ahead of the quarter light.
    m0=(s*.80,1.040,.17);cyl(m0,(s*.89,1.070,.155),.011,'Black',8)
    box((s*.920,1.080,.145),(.060,.075,.115),'Black');box((s*.920,1.080,.087),(.052,.064,.004),'Glass')
