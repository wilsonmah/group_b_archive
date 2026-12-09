# Rothmans Porsche 959 Paris-Dakar, car 186, from side, 3/4, front and studio photographs.
# White upper body, royal-blue lower body; a gold band with a thin red line above it runs just
# under the side windows, follows the top of the front wings, sweeps down behind the headlamps to
# cross the nose above the bumper, and follows the rear hips to the tail. Graphics keep the aspect
# ratio of their artwork in decals.png.
NUM=(20,20,520,490);R_WHITE=(20,540,820,690);PORSCHE_W=(20,730,660,800);DUNLOP=(20,840,580,920);BILSTEIN=(20,960,660,1080)
BANNER=(20,1120,1520,1230);R_BLUE=(20,1270,920,1420);SHELL=(20,1460,540,1620);TAIL_SCRIPT=(20,1660,1120,1750)
PECTEN=(1000,1400,1240,1630);OVAL=(1300,1400,1580,1560);PLATE=(1000,20,1560,140);PLATE_W=(1000,180,1560,300);SHELL_K=(1000,340,1560,520)
# Top of the blue, by station: just under the window along the door, a little under the wing
# crest along the front wing, dropping steeply behind the headlamp to the bumper top, and following
# the rear hip crest back to the tail.
BLU=[(ZT,.815),(-2.00,.860),(-1.70,.900),(-1.30,.925),(-.90,.928),(DZ0,.925),(.40,.925),(DZ1,.924),
     (.90,.915),(1.20,.905),(1.50,.885),(1.70,.860),(1.80,.800),(1.86,.745),(1.92,.680),(ZN,.635)]
def blu(z):return sinterp(z,BLU)
RB=.016                                       # red line width
def gb(z):return .065+.035*clamp((z-1.86)/.12,0,1)   # gold band, wider across the nose
def stripe_cur(z,s):
    global cur
    key=('nose' if z>DZ1 else 'tail' if z<DZ0 else 'door'+str(s),'Livery panels')
    if key not in parts:parts[key]={}
    cur=key
def skin_x(z,y):return side_x(z,y)+(.011 if DZ0<=z<=DZ1 else .007)
def band(s,y0f,y1f,m,dx=0,steps=14):
    zs=zstations(ZT-.003,ZN+.003,180,seq(1.70,ZN,24)+seq(ZT,-2.0,8))
    for a,b in zip(zs,zs[1:]):
        la,lb=max(y0f(a),bottom(a)),max(y0f(b),bottom(b));ha,hb=y1f(a),y1f(b)
        if la>=ha-.004 or lb>=hb-.004:continue
        stripe_cur((a+b)/2,s)
        for t0,t1 in zip(seq(0,1,steps),seq(0,1,steps)[1:]):
            q=[]
            for z,lo,hi,t in [(a,la,ha,t0),(b,lb,hb,t0),(b,lb,hb,t1),(a,la,ha,t1)]:
                y=lo+(hi-lo)*t;q.append((s*(skin_x(z,y)+dx),y,z))
            face(q if s>0 else q[::-1],m)
def ctop(z):return P(YCR,z)-.003            # keep the band on the side, under the crest
def gtop(z):return min(blu(z)+gb(z),ctop(z)-RB)
for s in (-1,1):
    band(s,lambda z:bottom(z),blu,'Rblue')
    band(s,blu,gtop,'Gold',.0010,3)
    band(s,gtop,lambda z:min(gtop(z)+RB,ctop(z)),'Red',.0010,1)
def side_decal(s,z0,z1,y0,y1,rect,nu=6,nv=3):
    a,b=(z0,z1) if s<0 else (z1,z0)
    conform(lambda u,v:(s*(skin_x(u,v)+.003),v,u),(a,b,y0,y1),rect,nu,nv)
for s in (-1,1):
    current='door'+str(s);part('Door decals')
    # Number panel at the front of the door, the sponsor stack left-aligned beside it.
    side_decal(s,.130,.620,.455,.915,NUM,6,6)
    side_decal(s,-.555,.125,.705,.8325,R_WHITE,10,2)
    side_decal(s,-.555,.125,.605,.679,PORSCHE_W,8,1)
    side_decal(s,-.365,.125,.525,.595,DUNLOP,6,1)
    side_decal(s,-.195,.125,.455,.515,BILSTEIN,4,1)
    current='nose';part('Front decals')
    side_decal(s,1.54,1.90,.500,.551,DUNLOP,6,1)
    side_decal(s,1.56,1.88,.430,.490,BILSTEIN,6,1)
    current='tail';part('Rear decals')
    side_decal(s,-2.10,-1.68,.630,.760,SHELL,6,2)
current='nose';part('Nose livery')
# Across the bumper face the gold and red follow its crowned top edge, which dips under the lamps.
XCN=min(P(XCR,ZN),P(WS,ZN)-.01)
def face_top(x):return top_y(ZN,x) if abs(x)<=XCN else P(YCR,ZN)
def nose_band(lo,hi,m):
    def f(u,v):
        x=u*side_x(ZN,.60)*.995;a,b=lo(x),hi(x);y=a+(b-a)*v
        return (u*(side_x(ZN,y)+.007),y,ZN+.003)
    grid(f,seq(-1,1,40),seq(0,1,10),m)
nose_band(lambda x:.350,lambda x:.635,'Rblue')
nose_band(lambda x:.635,lambda x:face_top(x)-.017,'Gold')
nose_band(lambda x:face_top(x)-.017,lambda x:face_top(x)-.001,'Red')
def on_bonnet(u,z):return add(bonnet(u,z),(0,.004,0))
conform(on_bonnet,(-.30,.30,1.93,1.735),SHELL_K,10,3)          # Shell at the front of the bonnet
conform(on_bonnet,(-.20,.20,1.70,1.614),PLATE_W,6,1)           # front plate above it
conform(on_bonnet,(-.28,.28,1.28,1.187),R_BLUE,10,2)           # Rothmans at the back of the bonnet
current='canopy';part('Windscreen banner, roof stripes and quarter panels')
grid(lambda u,t:add(wind(u,t),(0,.002,.003)),seq(-1,1,10),[.850,.995],'Rblue')
conform(lambda u,t:add(wind(u,t),(0,.004,.006)),(-.82,.82,.870,.978),BANNER,16,2)
# Blue, red and blue stripes running fore and aft along the roof.
for x0,x1,m in ((-.17,-.11,'Rblue'),(-.03,.03,'Red'),(.11,.17,'Rblue')):
    grid(lambda u,z:add(roof(u,z),(0,.004,0)),[x0/.56,x1/.56],seq(RZ0+.02,HZ-.02,12),m)
for s in (-1,1):
    def qp(z,v):
        p,e=belt(z),edge(z);return add(mix((s*p[0],p[1],z),(s*e[0],e[1],z),v),(s*.008,0,0))
    a,b=(-.98,-.58) if s<0 else (-.58,-.98)
    conform(lambda u,v:qp(u,.14+.40*v),(a,b,0,1),SHELL,6,2)
    a,b=(-.80,-.66) if s<0 else (-.66,-.80)
    conform(lambda u,v:qp(u,.58+.22*v),(a,b,0,1),OVAL,3,2)
    a,b=(-.92,-.82) if s<0 else (-.82,-.92)
    conform(lambda u,v:qp(u,.58+.22*v),(a,b,0,1),PECTEN,3,2)
current='tail';part('Tail livery')
def tail(u,v):return (u,v,ZT-.006)
for y0,y1,m in ((.320,.815,'Rblue'),(.815,.880,'Gold'),(.880,.896,'Red')):
    grid(lambda u,y:(u*(side_x(ZT,y)+.007),y,ZT-.003),seq(-1,1,24),seq(y0,y1,8),m)
conform(lambda u,v:(u,v,ZT-.014),(.30,-.30,.737,.773),TAIL_SCRIPT,10,1)   # PORSCHE across the reflector
conform(lambda u,v:(u,v,ZT-.012),(.19,-.19,.500,.560),PLATE,6,1)
for s in (-1,1):conform(tail,(s*.42+.07,s*.42-.07,.460,.570),PECTEN,3,2)
