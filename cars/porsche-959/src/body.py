# Porsche 959 Paris-Dakar coachwork, lofted from smooth cross-sections in the 911 family shape.
# Metres; x to the car's left, y up, z forward, origin on the ground midway between the axles.
# Published figures: wheelbase 2.272 m, length 4.26 m, width 1.84 m. Heights were measured
# against the wheel diameter in side, front 3/4 and studio photographs of the Rothmans 186 and 187
# cars: sill about 0.30 m, window sill 1.02 m, roof 1.41 m, headlamp centres 0.80 m.
mat('Rblue','1F3F9A',.12,.30)
FZ,RZ=1.136,-1.136          # axle stations
TR=.360                     # rolling radius (tall rally tyres)
FX,RX=.752,.775             # wheel-centre half tracks
RA=.460                     # wheel-arch radius
ZN,ZT=2.030,-2.230          # nose and tail faces
DZ0,DZ1=-.500,.640          # door shut lines (rear and front edge of the door)
ZW=.640                     # windscreen base at the A-pillar
BELT=1.020                  # window sill
def sm(t):t=clamp(t,0,1);return t*t*(3-2*t)
def arch_y(z,zc):
    d=abs(z-zc);return TR+sqrt(RA*RA-d*d) if d<RA else -1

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
    a0=math.acos(clamp((body_floor(zc)-TR)/(RA-.006),-1,1))
    def f(a,t):
        z=zc+(RA-.006)*sin(a);y=TR+(RA-.006)*cos(a);xo=side_x(z,y)-.004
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
group('tail','Rear body','后车身',(0,.55,-.85),'后车身：宽大后翼子板、发动机舱盖、959 环形尾翼与中冷器进气口、尾灯带与后保险杠。')
part('Rear wings and engine lid')
loft(ZT,DZ0,44)
cap(ZT,0)
part('Wheel-arch liners')
for s in (-1,1):arch_liner(RZ,s)
part('Rear wings and engine lid')
def lid(u,z):
    xc=min(P(XCR,z),P(WS,z)-.01);x=u*xc;return (x,top_y(z,x),z)
part('Rear quarter intakes')
# Black intake slots in the rear wings behind the doors (959 feature).
for s in (-1,1):
    for k in range(4):
        z=-.64-k*.050
        box((s*(side_x(z,.76)+.003),.760,z),(.012,.14,.028),'Black')
part('Rear wing loop and intercooler intake')
# The 959's integrated loop wing: a blade across the tail joined to both rear wings, with the
# intercooler intake seen through the opening beneath it.
WY,WZ0,WZ1=1.075,-1.985,-2.150
def blade(u,t):
    z=WZ0+(WZ1-WZ0)*t;x=u*(P(XCR,z)-.02)
    return (x,WY+.020*sin(pi*t)-.010*u*u,z)
grid(blade,seq(-1,1,20),seq(0,1,5),'Ivory',True)
grid(lambda u,t:add(blade(u,t),(0,-.022,0)),seq(-1,1,20),seq(0,1,5),'Ivory')
grid(lambda u,t:(blade(u,0)[0],blade(u,0)[1]-.022*t,WZ0),seq(-1,1,20),[0,1],'Ivory')
grid(lambda u,t:(blade(u,1)[0],blade(u,1)[1]-.022*t,WZ1),seq(-1,1,20),[0,1],'Ivory')
for s in (-1,1):
    # End uprights down to the hips.
    z=(WZ0+WZ1)/2;x=s*(P(XCR,z)-.03)
    plate([(x,P(YCR,z)-.01,WZ0+.02),(x,WY-.01,WZ0+.02),(x,WY-.01,WZ1-.02),(x,P(YCR,z)-.01,WZ1-.02)],'Ivory',(-s*.06,0,0))
box((0,.990,-2.050),(.70,.060,.200),'Black')
for k in range(16):box((-.33+k*.044,1.022,-2.050),(.006,.004,.19),'Mesh')
part('Tail lamps and bumper')
TLY=.755
for s in (-1,1):
    box((s*.580,TLY,ZT-.004),(.200,.070,.012),'Tail');box((s*.580,TLY,ZT-.011),(.19,.060,.003),'Smoke')
    box((s*.410,TLY,ZT-.004),(.140,.070,.012),'Amber')
box((0,TLY,ZT-.004),(.680,.070,.012),'Tail');box((0,TLY,ZT-.011),(.676,.060,.003),'Smoke')   # full-width reflector strip
box((0,.530,ZT-.006),(.420,.090,.010),'Yellow')                    # registration plate
for s in (-1,1):cyl((s*.36,.410,ZT+.02),(s*.36,.410,ZT-.08),.034,'Exhaust',20);cyl((s*.36,.410,ZT-.08),(s*.36,.410,ZT-.082),.026,'Black',20)
grid(lambda x,z:(x,.310,z),seq(-.62,.62,10),seq(-2.20,-1.55,6),'Silver')

# ── Cabin ───────────────────────────────────────────────────────────────────────────────────
group('canopy','Roof and glazing','车顶与玻璃',(0,1.20,-.05),'圆润的 911 式车顶、前风挡、A 柱、后窗、C 柱侧窗与车顶灯舱。')
HZ=.120                     # windscreen header
RZ0,RW0=-.550,-1.180        # top of the rear window / its foot
CROWN=.045                  # roof crown above the rails
# One smooth glasshouse edge from the A-pillar base over the roof rail to the rear-window foot,
# so the side window has the 911's rounded top.
EY=[(RW0,1.035),(-1.05,1.060),(-.95,1.090),(-.80,1.185),(-.65,1.285),(-.45,1.355),(-.20,1.392),(.00,1.397),(.15,1.378),(.30,1.290),(.45,1.160),(ZW,BELT)]
EX=[(RW0,.660),(-1.00,.650),(-.80,.610),(-.55,.578),(-.20,.568),(.10,.570),(.30,.600),(.45,.630),(ZW,.665)]
def edge(z):
    """Outer edge of the glasshouse top (A-pillar, roof rail, rear-window side) at station z."""
    z=clamp(z,RW0,ZW);return (sinterp(z,EX),sinterp(z,EY))
def belt(z):
    if z>=DZ0:return (P(XCR,z),BELT)
    return (P(XCR,z),sinterp(z,[(RW0,P(YCR,RW0)),(-.85,1.042),(DZ0,BELT)]))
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
    zs=seq(RW0,ZW,48)
    for a,b in zip(zs,zs[1:]):
        if DZ0<=a and b<=ZW:continue                  # the door carries its own frame and glass
        pa,pb=belt(a),belt(b);ea,eb=edge(a),edge(b)
        q=[(s*pa[0],pa[1],a),(s*pb[0],pb[1],b),(s*eb[0],eb[1],b),(s*ea[0],ea[1],a)]
        face(q if s<0 else q[::-1],'Ivory')
    # Rear quarter window, painted black on the rally car (Shell / 959 panel).
    def qw(z,v):
        p,e=belt(z),edge(z);return add(mix((s*p[0],p[1],z),(s*e[0],e[1],z),v),(s*.004,0,0))
    zq=seq(-1.04,-.54,10)
    for a,b in zip(zq,zq[1:]):
        vtop=lambda z:.86-.16*clamp((-.74-z)/.30,0,1)
        q=[qw(a,.10),qw(b,.10),qw(b,vtop(b)),qw(a,vtop(a))]
        face(q if s<0 else q[::-1],'Black')
part('Roof lamp pod')
# A white rally lamp pod with a black grille face on the rear of the roof, offset to the right.
pc=roof(-.42/.56,-.40)
for dx in (-.10,.10):cyl(add(pc,(dx,-.010,0)),add(pc,(dx,.040,0)),.010,'Gunmetal',8)
box(add(pc,(0,.085,0)),(.330,.090,.150),'Ivory')
box(add(pc,(0,.085,.077)),(.300,.066,.004),'Black')
for k in range(6):box(add(pc,(-.125+k*.05,.085,.080)),(.004,.064,.004),'Steel')
part('Aerial')
ab=roof(.82,-.80)
cyl(ab,add(ab,(0,.012,0)),.012,'Black',16);cyl(add(ab,(0,.012,0)),add(ab,(.04,.42,-.30)),.0022,'Gunmetal',8)

# ── Doors ───────────────────────────────────────────────────────────────────────────────────
for s in (-1,1):
    group('door'+str(s),'Left door' if s>0 else 'Right door','左侧车门' if s>0 else '右侧车门',(s*1.15,.20,.10),'车门、黑框侧窗、门把手与外后视镜。')
    part('Door outer skin')
    loft(DZ0,DZ1,16,top=False,sides=(s,))
    for z in (DZ0,DZ1):path([(s*(side_x(z,y)+.003),y,z) for y in seq(bottom(z),BELT,8)],.004,'Black',6)
    box((s*(side_x(-.36,.92)+.006),.920,-.36),(.012,.024,.12),'Black')
    part('Side window and mirror')
    zs=seq(DZ0,ZW,18)
    for a,b in zip(zs,zs[1:]):
        pa,pb=belt(a),belt(b);ea,eb=edge(a),edge(b)
        q=[(s*pa[0],pa[1],a),(s*pb[0],pb[1],b),(s*eb[0],eb[1],b),(s*ea[0],ea[1],a)]
        face(q if s<0 else q[::-1],'Glass')
    path([(s*belt(z)[0],belt(z)[1],z) for z in seq(DZ0,ZW,10)],.010,'Black',6)
    path([(s*edge(z)[0],edge(z)[1],z) for z in seq(DZ0,ZW,16)],.012,'Black',6)
    path([(s*belt(DZ0)[0],BELT,DZ0),(s*edge(DZ0)[0],edge(DZ0)[1],DZ0)],.016,'Black',6)
    m0=(s*.80,1.050,.53);cyl(m0,(s*.89,1.070,.515),.011,'Black',8)
    box((s*.920,1.080,.505),(.060,.075,.115),'Black');box((s*.920,1.080,.447),(.052,.064,.004),'Glass')
