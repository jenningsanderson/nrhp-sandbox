#!/usr/bin/env python3
"""Ronstadt House (79000423), 607 N. 6th Ave., Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Two-story plastered-brick house, volcanic-rock basement/foundation, flat roof wide eaves boxed cornice, facade full-height octagonal columns joined by balcony with Sullivanesque hand-cast concrete ornament, second-floor arcaded porch on three sides (later closed in), raised basement.
MATCH: name-sim 1.00 'Ronstadt House' dist10.8m; footprint smaller than nomination 62x72ft — footprint governs. Score 54.2, dist 10.8m, area 202.9m2, GERS 43f877b1-22e8-4148-97b1-6cee159ebaa1 v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v, modelled 14.8x15.0m (shrink 0.98/0.98 of footprint bbox) centred offset (0.81,-2.67).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79000423"; NAME="Ronstadt House"; GERS="43f877b1-22e8-4148-97b1-6cee159ebaa1"
ANG=-90; EAVE=8.6; TOTAL=9.4; W=14.8; D=15.0; CU=0.81; CV=-2.67
WALL=[0.86, 0.78, 0.66, 1]; ROOF=[0.36, 0.30, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"  # roof mat = volcanic-rock basement/chimney tone; accent dark glass only; flat slab pale trim
ANCHOR=(-110.96897411,32.22932133)
FOOTPRINTS=[{'gersId': '43f877b1-22e8-4148-97b1-6cee159ebaa1', 'version': 2, 'outline': [[-110.9689513, 32.2293821], [-110.9690835, 32.2293803], [-110.9690808, 32.2292459], [-110.9689524, 32.2292477], [-110.968953, 32.2292801], [-110.9689214, 32.2292806], [-110.9689227, 32.2293468], [-110.9689506, 32.2293464], [-110.9689513, 32.2293821]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ab3a504c03be5bc0d7e484645c1d4040f7e5cc7605be5bc0606c6b555c1d40409ecb796b05be5bc0fd9efded571d40405e58ed5003be5bc0741717fd571d40401c97715303be5bc0d28fe10c591d40404059e7ce02be5bc0bb4d1311591d404087365bd402be5bc09cb8663c5b1d4040229c604903be5bc048ba0b395b1d4040ab3a504c03be5bc0d7e484645c1d4040",-110.96897411,32.22932133)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to modelled centre: wrap transform
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
# --- stage-5 helpers: panelized walls (~1.6 m) and flat opening panels on
# actual modelled wall planes. Segment convention: outward = left of a->b,
# so nS/sS/eS/wS below face +v/-v/+u/-u respectively (courtyard faces use
# the segment whose left side points into the courtyard).
def nS(u0,u1,v): return ((u0,v),(u1,v))
def sS(u0,u1,v): return ((u1,v),(u0,v))
def eS(u,v0,v1): return ((u,v1),(u,v0))
def wS(u,v0,v1): return ((u,v0),(u,v1))
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    segs=[]
    if 'N' in sides: segs.append(nS(u0,u1,v1))
    if 'S' in sides: segs.append(sS(u0,u1,v0))
    if 'E' in sides: segs.append(eS(u1,v0,v1))
    if 'W' in sides: segs.append(wS(u0,v0,v1))
    for a,b in segs:
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/1.6))
        m=max(1,math.ceil(abs(h1-h0)/1.6))
        for i in range(n):
            p=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n)
            q=(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n)
            for j in range(m):
                s.seg(p,q,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
def _panel(s,seg,t,off,w,h0,h1,mat):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
    d=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(-d[1],d[0])
    c=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    def pt(along,h):
        x,y=s.T(c[0]+n[0]*off+d[0]*along,c[1]+n[1]*off+d[1]*along); return [x,h,-y]
    for i in range(3):
        a0=-w/2+w*i/3; a1=-w/2+w*(i+1)/3
        s.B.g.quad(mat,pt(a0,h0),pt(a1,h0),pt(a1,h1),pt(a0,h1),u=1,v=1)
    return pt
def fw(s,seg,t,w,h0,h1,kind='rect',mat='accent'):
    """Flat dark-glass opening panel (trim frame) on a modelled wall plane."""
    if kind=='arch':
        def arch(off,ww,hh0,hh1,m):
            r=ww/2; spring=hh1-r
            a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
            d=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(-d[1],d[0])
            c=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
            def pt(along,h):
                x,y=s.T(c[0]+n[0]*off+d[0]*along,c[1]+n[1]*off+d[1]*along); return [x,h,-y]
            def top(x): return spring+math.sqrt(max(0.0,r*r-x*x))
            for i in range(6):
                x0=-r+ww*i/6; x1=-r+ww*(i+1)/6
                s.B.g.quad(m,pt(x0,hh0),pt(x1,hh0),pt(x1,top(x1)),pt(x0,top(x0)),u=1,v=1)
        arch(0.13,w+0.28,h0-0.05,h1+0.12,'trim'); arch(0.19,w,h0,h1,mat)
        _panel(s,seg,t,0.23,0.07,h0,h1-w*0.35,'trim')
    elif kind=='disc':
        _panel(s,seg,t,0.13,w+0.3,(h0+h1)/2-(w+0.3)/2,(h0+h1)/2+(w+0.3)/2,'trim')
        _panel(s,seg,t,0.19,w,h0,h1,mat)
    else:
        _panel(s,seg,t,0.13,w+0.18,h0-0.06,h1+0.06,'trim')
        _panel(s,seg,t,0.19,w,h0,h1,mat)
        if kind=='door':
            if w>1.3: _panel(s,seg,t,0.23,0.07,h0,h1,'trim')
            _panel(s,seg,t,0.23,w*0.62,h1-0.85,h1-0.8,'trim')
        else:
            _panel(s,seg,t,0.23,0.07,h0,h1,'trim')
            _panel(s,seg,t,0.23,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,'trim')
def bs(s,seg,h0,h1,mat,off=0.07):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/1.6))
    for i in range(n):
        _panel(s,seg,(i+0.5)/n,off,L/n+0.01,h0,h1,mat)
def br(s,u0,u1,v0,v1,h0,h1,mat,off=0.07,sides='NESW'):
    if 'N' in sides: bs(s,nS(u0,u1,v1),h0,h1,mat,off)
    if 'S' in sides: bs(s,sS(u0,u1,v0),h0,h1,mat,off)
    if 'E' in sides: bs(s,eS(u1,v0,v1),h0,h1,mat,off)
    if 'W' in sides: bs(s,wS(u0,v0,v1),h0,h1,mat,off)
def slab(s,u0,u1,v0,v1,h0,h1,mat='trim'):
    s.box(u0,u1,v0,v1,h0,h1,mat=mat)
    nu=max(1,math.ceil(abs(u1-u0)/1.6)); nv=max(1,math.ceil(abs(v1-v0)/1.6))
    for i in range(nu):
        for j in range(nv):
            a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
            c=v0+(v1-v0)*j/nv; d=v0+(v1-v0)*(j+1)/nv
            pts=[]
            for (u,v) in ((a,c),(b,c),(b,d),(a,d)):
                x,y=s.T(u,v); pts.append([x,h1+0.012,-y])
            s.B.g.quad(mat,pts[0],pts[1],pts[2],pts[3],u=1,v=1)
def flat(s,u0=-W2,u1=W2,v0=-D2,v1=D2,h=EAVE,mat='trim'):
    # pale flat-roof slab inset behind the parapet (trim = pale tone)
    slab(s,u0+0.35,u1-0.35,v0+0.35,v1-0.35,h-0.28,h-0.06,mat=mat)
def porch(s,u0,u1,v0,v1,roofh,outer='N'):
    slab(s,u0,u1,v0,v1,roofh,roofh+0.22,mat='trim')
    if outer in 'NS':
        vv=v1-0.3 if outer=='N' else v0+0.3
        n=max(2,int(abs(u1-u0)/2.6)+1)
        for i in range(n): s.column(u0+(u1-u0)*i/(n-1),vv,0,roofh,0.13,mat='trim')
    else:
        uu=u1-0.3 if outer=='E' else u0+0.3
        n=max(2,int(abs(v1-v0)/2.6)+1)
        for i in range(n): s.column(uu,v0+(v1-v0)*i/(n-1),0,roofh,0.13,mat='trim')
def dome(s,u,v,r,hbase,yscale=0.7,mat='wall'):
    x,y=s.T(u,v); s.B.g.sphere(mat,[x,hbase,-y],r,y_scale=yscale,segments=20,rings=10)
def arcade(s,seg,h_top=4.4,narch=6,mat='accent'):
    """Columns + arched spandrel panels along seg (outward = left)."""
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    for i in range(narch+1):
        t=i/narch; s.column(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,0,h_top,0.2,mat='trim')
    for i in range(narch):
        fw(s,seg,(i+0.5)/narch,L/narch-0.45,h_top-1.7,h_top-0.05,'arch',mat=mat)
def build():
    s=UVSculptor(PTS,T,_th)
    pw(s,-W2,W2,-D2,D2,0,EAVE); flat(s)
    br(s,-W2,W2,-D2,D2,0,0.9,'roof',off=0.1)              # volcanic-rock basement
    br(s,-W2,W2,-D2,D2,8.05,8.6,'trim',off=0.18)          # boxed cornice / wide eaves
    s.chimney(-4.5,-4.5,8.2,TOTAL,0.85,mat='roof')        # chimney in the photos
    # second-floor arcaded porch/balcony wrapping three sides (front+east+west)
    s.box(-W2+0.6,W2-0.6,D2,D2+1.6,4.35,4.62,mat='trim')
    s.box(-W2-1.6,-W2,-D2+0.6,D2+1.6,4.35,4.62,mat='trim')
    s.box(W2,W2+1.6,-D2+0.6,D2+1.6,4.35,4.62,mat='trim')
    for uu in (-W2+1.6,-W2/2,0,W2/2,W2-1.6):
        s.cyl(uu,D2+0.85,0.42,0,8.2,mat='trim',seg=8)     # octagonal facade columns
    for vv in (-4.5,0,4.5):
        s.cyl(-W2-0.85,vv,0.36,0,8.2,mat='trim',seg=8)
        s.cyl(W2+0.85,vv,0.36,0,8.2,mat='trim',seg=8)
    # arched porch openings between the columns, three sides + rails
    for uu in (-4.9,-1.65,1.65,4.9):
        fw(s,nS(uu-1.35,uu+1.35,D2+0.85),.5,2.15,5.15,7.95,'arch')
    for vv in (-2.25,2.25,6.4):
        fw(s,wS(-W2-0.85,vv-1.7,vv+1.7),.5,2.6,5.15,7.95,'arch')
        fw(s,eS(W2+0.85,vv-1.7,vv+1.7),.5,2.6,5.15,7.95,'arch')
    s.rail(nS(-W2+0.9,W2-0.9,D2+1.5),4.62,5.45,n=13)
    s.rail(wS(-W2-1.5,-D2+0.9,D2+1.5),4.62,5.45,n=11)
    s.rail(eS(W2+1.5,-D2+0.9,D2+1.5),4.62,5.45,n=11)
    # raised front door with steps; windows behind the arcade + rear
    fw(s,nS(-1.15,1.15,D2),.5,1.7,0.85,3.65,'door'); s.steps(nS(-1.6,1.6,D2),.5,w=2.6,top=0.85,n=4)
    for uu in (-4.9,4.9):
        fw(s,nS(uu-0.85,uu+0.85,D2),.5,1.3,1.5,3.8)
    for seg,positions in ((wS(-W2,-6,6),(-4,0,4)),(eS(W2,-6,6),(-4,0,4)),(sS(-6,6,-D2),(-4,0,4))):
        a,b=seg
        for p in positions:
            t=(p-(a[1] if a[0]==b[0] else a[0]))/((b[1]-a[1]) if a[0]==b[0] else (b[0]-a[0]))
            fw(s,seg,t,1.2,1.5,3.75); fw(s,seg,t,1.2,5.3,7.75,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.4m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
