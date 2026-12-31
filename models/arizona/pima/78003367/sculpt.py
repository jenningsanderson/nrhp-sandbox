#!/usr/bin/env python3
"""Post Trader's Store and Riallito House (78003367), 5425 E. Fort Lowell Rd., Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed (text not digitized). Text PDF not digitized (22KB stub); Photos/inventory sheet viewed: adobe/stucco, irregular one-story plan, flat roof with parapet, arched entry with carved wooden door, wood-frame windows with grill work, landscaped courtyard, Spanish-design pool/garage ancillary (not modelled). Photo: stepped parapet, arched doorway, small grilled windows.
MATCH: point-in-footprint 591m2. Score 90.0, dist 0.0m, area 591.2m2, GERS f1b83830-de80-4317-a3d6-6c65fd7cd142 v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg, front +v, modelled 29.1x25.2m (shrink 0.88/0.88 of footprint bbox) centred offset (0.89,1.35).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78003367"; NAME="Post Trader's Store and Riallito House"; GERS="f1b83830-de80-4317-a3d6-6c65fd7cd142"
ANG=180; EAVE=4.4; TOTAL=5.6; W=29.1; D=25.2; CU=0.89; CV=1.35
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.78, 0.74, 0.66, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.87752413,32.26070634)
FOOTPRINTS=[{'gersId': 'f1b83830-de80-4317-a3d6-6c65fd7cd142', 'version': 2, 'outline': [[-110.8774763, 32.2607877], [-110.8776841, 32.2608142], [-110.8777089, 32.260675], [-110.8775817, 32.2606588], [-110.8775966, 32.2605747], [-110.8775187, 32.2605648], [-110.8775046, 32.2606443], [-110.8773901, 32.2606297], [-110.8773582, 32.2608093], [-110.8774699, 32.2608235], [-110.8774763, 32.2607877]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f7e05a9228b85bc07b59c97d61214040076eeef92bb85bc08caa155c622140401f3af3612cb85bc041f163cc5d2140405b446f4c2ab85bc012b57e445d2140402c05ee8a2ab85bc01f5503835a2140403888314429b85bc0903ef72f5a214040bbc50d0929b85bc0c531dcca5c2140406355ce2827b85bc0e3ee62505c21404028f801a326b85bc00ffffa32622140405cee827728b85bc09e4319aa62214040f7e05a9228b85bc07b59c97d61214040",-110.87752413,32.26070634)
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
    # Irregular one-story complex (not a solid rectangle): store range at
    # the front, house range back-left, lower wing back-right, courtyard
    # notch between them.
    pw(s,-W2,6,3,D2,0,EAVE); pw(s,-W2,-2,-D2,3,0,EAVE-0.3); pw(s,6,W2,-6,3,0,EAVE-0.7)
    flat(s,-W2,6,3,D2); flat(s,-W2,-2,-D2,3,h=EAVE-0.3); flat(s,6,W2,-6,3,h=EAVE-0.7)
    br(s,-W2,6,3,D2,4.15,4.45,'trim',off=0.09)
    # stepped-parapet arched entry, legible at the store front
    s.box(-7.6,-0.4,D2-0.1,D2+0.5,0,5.0,mat='wall'); pw(s,-7.6,-0.4,D2,D2+0.52,0,5.0,sides='N')
    s.box(-6.4,-1.6,D2-0.1,D2+0.55,5.0,5.35,mat='wall')
    s.box(-5.2,-2.8,D2-0.1,D2+0.6,5.35,5.6,mat='trim')
    fw(s,nS(-7.6,-0.4,D2+0.5),.5,1.9,0.05,3.3,'arch')     # carved-wood arched door
    fw(s,nS(-7.6,-0.4,D2+0.5),.5,0.9,3.7,4.7,'arch')      # arch light above
    # small grilled windows (narrow, mullioned) on modelled walls
    for uu in (-12.2,-9.8,1.8,4.2):
        fw(s,nS(uu-0.55,uu+0.55,D2),.5,0.85,1.25,2.7)
    for vv in (6,9.5):
        fw(s,wS(-W2,vv-1.2,vv+1.2),.5,0.85,1.25,2.7)
    for uu in (-11,-7.5,-4):
        fw(s,sS(uu-0.55,uu+0.55,-D2),.5,0.85,1.2,2.6)
    for vv in (-9,-4,0.5):
        fw(s,eS(-2,vv-1.2,vv+1.2),.5,0.85,1.2,2.6)        # courtyard face, house
    fw(s,sS(-0.5,5.5,3),.5,1.15,0,2.6,'door')             # courtyard door, store
    for vv in (-3.5,0.5):
        fw(s,eS(W2,vv-1.2,vv+1.2),.5,0.85,1.15,2.5)
        fw(s,wS(6,vv-1.2,vv+1.2),.5,0.85,1.15,2.5)        # courtyard face, wing
    fw(s,sS(8.5,12.5,-6),.5,1.05,0,2.5,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 4.9m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
