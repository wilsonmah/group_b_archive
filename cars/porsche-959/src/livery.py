# Rothmans Porsche 959 Paris-Dakar, car 186, from side, 3/4, front and studio photographs.
# White upper body, royal-blue lower body; a gold band with a thin red line above it runs just
# under the side windows, follows the top of the front wings, sweeps down behind the headlamps to
# cross the nose above the bumper, and follows the rear hips to the tail. Graphics keep the aspect
# ratio of their artwork in decals.png.
NUM=(20,20,520,490);R_WHITE=(20,540,820,690);PORSCHE_W=(20,730,660,800);DUNLOP=(20,840,580,920);BILSTEIN=(20,960,660,1080)
BANNER=(20,1120,1520,1230);R_BLUE=(20,1270,920,1420);SHELL=(20,1460,540,1620);TAIL_SCRIPT=(20,1660,1120,1750);P_BLUE=(20,1780,920,1850);RACING=(1250,1660,1750,1900);VSDNASA=(20,20,520,130)
REAR_STACK=(1000,560,1560,1110);SCHMITT=(1600,700,2040,750);TURBO=(1600,560,2040,640)
PECTEN=(1000,1400,1240,1630);OVAL=(1300,1400,1580,1560);PLATE=(1000,20,1560,140);PLATE_W=(1000,180,1560,300);SHELL_K=(1000,340,1560,520)
# Top of the blue, by station: just under the window along the door, a little under the wing
# crest along the front wing, dropping steeply behind the headlamp to the bumper top, and following
# the rear hip crest back to the tail.
BLU=[(ZT,.815),(-2.00,.860),(-1.70,.900),(-1.30,.925),(-.90,.928),(DZ0,.925),(.40,.925),(DZ1,.924),
     (.90,.915),(1.20,.905),(1.50,.885),(1.70,.860),(1.80,.800),(1.86,.745),(1.92,.680),(ZN,.645)]
def blu(z):return sinterp(z,BLU)
def RB(z):return .016+.020*clamp((z-1.86)/.12,0,1)   # red line, widening to a band across the nose
def gb(z):return .065+.035*clamp((z-1.86)/.12,0,1)   # gold band, wider across the nose
def stripe_cur(z,s):
    global cur
    key=('nose' if z>DZ1 else 'tail' if z<DZ0 else 'door'+str(s),'Livery panels')
    if key not in parts:parts[key]={}
    cur=key
def skin_x(z,y):return side_x(z,y)+(.011 if DZ0<=z<=DZ1 else .007)
def skin_pt(z,y,dx=0):
    """Point just proud of the side skin, pushed out along the section normal so the paint stays
    on top where the side rolls over onto the wing crest."""
    off=(.011 if DZ0<=z<=DZ1 else .007+.004*clamp((z-1.80)/.15,0,1))+dx;x=side_x(z,y)
    d=(side_x(z,y+.003)-side_x(z,y-.003))/.006;n=unit((1,-d,0))
    return (x+n[0]*off,y+n[1]*off)
def band(s,y0f,y1f,m,dx=0,steps=14):
    # Every station of the body lofts is included, so the paint never cuts a chord inside the skin.
    zs=sorted(set(zstations(ZT-.003,ZN+.003,180,seq(1.70,ZN,24)+seq(ZT,-2.0,8)))|set(zstations(DZ1,ZN,48,seq(1.80,ZN,12)))
              |set(zstations(ZT,DZ0,44))|set(zstations(DZ0,DZ1,16)))
    for a,b in zip(zs,zs[1:]):
        la,lb=max(y0f(a),bottom(a)),max(y0f(b),bottom(b));ha,hb=y1f(a),y1f(b)
        if la>=ha-.004 or lb>=hb-.004:continue
        stripe_cur((a+b)/2,s)
        for t0,t1 in zip(seq(0,1,steps),seq(0,1,steps)[1:]):
            q=[]
            for z,lo,hi,t in [(a,la,ha,t0),(b,lb,hb,t0),(b,lb,hb,t1),(a,la,ha,t1)]:
                y=lo+(hi-lo)*t;x,yy=skin_pt(z,y,dx);q.append((s*x,yy,z))
            face(q if s>0 else q[::-1],m)
def ctop(z):return P(YCR,z)-.003            # keep the band on the side, under the crest
def gtop(z):return min(blu(z)+gb(z),ctop(z)-RB(z))
for s in (-1,1):
    band(s,lambda z:bottom(z),blu,'Rblue')
    band(s,blu,gtop,'Gold',.0010,3)
    band(s,gtop,lambda z:min(gtop(z)+RB(z),ctop(z)),'Red',.0010,1)
def side_decal(s,z0,z1,y0,y1,rect,nu=6,nv=3):
    a,b=(z0,z1) if s<0 else (z1,z0)
    conform(lambda u,v:(s*(skin_x(u,v)+.003),v,u),(a,b,y0,y1),rect,nu,nv)
for s in (-1,1):
    current='door'+str(s);part('Door decals')
    # Number panel at the front of the door, the sponsor stack left-aligned beside it.
    side_decal(s,.085,.575,.455,.915,NUM,6,6)
    side_decal(s,-.780,.083,.703,.818,R_WHITE,12,2)
    side_decal(s,-.730,.080,.620,.685,PORSCHE_W,12,1)
    side_decal(s,-.415,.075,.557,.610,DUNLOP,6,1)
    side_decal(s,-.190,.080,.490,.548,BILSTEIN,4,1)
    current='nose';part('Front decals')
    if s<0:      # right side: SCHMITTHELM, DUNLOP, and BILSTEIN low down
        side_decal(s,1.575,1.840,.622,.652,SCHMITT,14,1)
        side_decal(s,1.575,1.895,.552,.607,DUNLOP,18,1)
        side_decal(s,1.610,1.880,.390,.447,BILSTEIN,18,1)
    else:        # left side: SCHMITTHELM, BILSTEIN, then a large DUNLOP (photos)
        side_decal(s,1.600,1.850,.655,.685,SCHMITT,14,1)
        side_decal(s,1.590,1.870,.578,.640,BILSTEIN,18,1)
        side_decal(s,1.550,1.915,.490,.560,DUNLOP,18,1)
    current='tail';part('Rear decals')
    side_decal(s,-1.870,-1.460,.440,.900,REAR_STACK,8,8)
    side_decal(s,-1.440,-1.040,.820,.910,TURBO,10,2)
current='nose';part('Nose livery')
# Across the bumper face the gold and red follow its crowned top edge, which dips under the lamps.
XCN=min(P(XCR,ZN),P(WS,ZN)-.01)
def face_top(x):return top_y(ZN,x) if abs(x)<=XCN else P(YCR,ZN)
def nose_band(lo,hi,m):
    def f(u,v):
        x=u*side_x(ZN,.60)*.995;a,b=lo(x),hi(x);y=a+(b-a)*v
        return (u*(side_x(ZN,y)+.014),y,ZN+.003)    # overlaps the side paint at the corner
    grid(f,seq(-1,1,40),seq(0,1,10),m)
# Measured: blue up to the top of the intake (0.645 m), a gold strip carrying the mesh panels, and
# a red band about 35 mm deep at the bonnet's front edge, running on under the headlamps.
nose_band(lambda x:.420,lambda x:.645,'Rblue')
nose_band(lambda x:.645,lambda x:face_top(x)-.034,'Gold')
nose_band(lambda x:face_top(x)-.034,lambda x:face_top(x)+.004,'Red')
# The red runs on across the top of the bumper under each headlamp, where the wing hump has fallen
# below the bonnet edge, to join the red line along the wing.
def top_red(s,thr=.758):
    zs=seq(1.90,ZN,36);us=seq(0,1,72)
    def q(u,z):
        xc=min(P(XCR,z),P(WS,z)-.01);x=u*xc;return (s*x,top_y(z,x)+.003,z)
    for z0,z1 in zip(zs,zs[1:]):
        for u0,u1 in zip(us,us[1:]):
            p=[q(u0,z0),q(u1,z0),q(u1,z1),q(u0,z1)]
            if max(v[1] for v in p)<thr:face(p if s>0 else p[::-1],'Red')
for s in (-1,1):top_red(s)
def on_bonnet(u,z):return add(bonnet(u,z),(0,.004,0))
conform(on_bonnet,(-.30,.30,1.93,1.735),SHELL_K,10,3)          # Shell at the front of the bonnet
conform(on_bonnet,(-.20,.20,1.70,1.614),PLATE_W,6,1)           # front plate above it
conform(on_bonnet,(-.24,.24,1.595,1.475),VSDNASA,8,2)         # vsd / NASA sticker behind the plate
conform(on_bonnet,(-.26,.26,1.430,1.375),P_BLUE,10,1)          # PORSCHE, then Rothmans behind it
conform(on_bonnet,(-.31,.31,1.350,1.248),R_BLUE,10,2)
conform(on_bonnet,(-.31,.31,1.020,.780),RACING,12,4)           # dark oval sticker ahead of the windscreen
current='canopy';part('Windscreen banner, roof stripes and quarter panels')
grid(lambda u,t:add(wind(u,t),(0,.002,.003)),seq(-1,1,10),[.850,.995],'Ivory')
conform(lambda u,t:add(wind(u,t),(0,.004,.006)),(-.82,.82,.870,.978),BANNER,16,2)
# Rothmans and PORSCHE in blue on the white roof, reading from behind the car (photos).
conform(lambda u,z:add(roof(u,z),(0,.004,0)),(.62,-.62,-.500,-.300),R_BLUE,10,3)
conform(lambda u,z:add(roof(u,z),(0,.004,0)),(.50,-.50,-.575,-.525),P_BLUE,10,1)
for s in (-1,1):
    def qp(z,v):
        p,e=belt(z),edge(z);return add(mix((s*p[0],p[1],z),(s*e[0],e[1],z),v),(s*.008,0,0))
    # On the black quarter window: the pecten, then a white Shell, both low in the panel (photos).
    def qy(z,y):
        (bx,by),(ex,ey)=belt(z),edge(z);v=(y-by)/(ey-by);return add(mix((s*bx,by,z),(s*ex,ey,z),v),(s*.008,0,0))
    a,b=(-.90,-.64) if s<0 else (-.64,-.90)
    conform(qy,(a,b,1.035,1.090),SHELL,6,2)
    a,b=(-1.03,-.93) if s<0 else (-.93,-1.03)
    conform(qy,(a,b,1.030,1.120),PECTEN,3,2)
current='tail';part('Tail livery')
def tail(u,v):return (u,v,ZT-.006)
for y0,y1,m in ((.320,.815,'Rblue'),(.815,.880,'Gold'),(.880,.896,'Red')):
    grid(lambda u,y:(u*(side_x(ZT,y)+.007),y,ZT-.003),seq(-1,1,24),seq(y0,y1,8),m)
conform(lambda u,v:(u,v,ZT-.012),(.090,-.290,.485,.555),PLATE,6,1)

# ── Nose profile ────────────────────────────────────────────────────────────────────────────
# In side view the real bumper is convex: its face rolls back under the intake to a receding chin
# and rounds over into the bonnet edge at the top. Everything in the front body (skin, lamps,
# bumper parts and paint) is bent together so it stays in register; normals follow the bend.
def _nose_bend():
    Z0=1.78;L=ZN-Z0
    def d(y):
        if y<.60:w=min((.60-y)/.18,1.);return .100*w*w,(-2*.100*w/.18 if w<1 else 0)
        if y>.64:w=min((y-.64)/.14,1.2);return .035*w*w,(2*.035*w/.14 if w<1.2 else 0)
        return 0.,0.
    for (grp,_),mats in parts.items():
        if grp!='nose':continue
        for pos,nor,_t,_i in mats.values():
            for i in range(0,len(pos),3):
                y,z=pos[i+1],pos[i+2]
                if z<=Z0:continue
                t=min((z-Z0)/L,1.);g=t*t;gp=2*t/L if t<1 else 0
                dy,ddy=d(y)
                if dy==0 and ddy==0:continue
                pos[i+2]=z-g*dy
                a=-g*ddy;b=1-gp*dy
                nx,ny,nz=nor[i],nor[i+1],nor[i+2]
                n=unit((nx,ny-a/b*nz,nz/b));nor[i],nor[i+1],nor[i+2]=n
_nose_bend()
