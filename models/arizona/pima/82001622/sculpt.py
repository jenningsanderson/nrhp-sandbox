#!/usr/bin/env python3
"""Coronado Hotel (82001622), 410 E. 9th St., Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Three-story Spanish Colonial Revival, L-shaped brick/stucco opening to NW corner intersection, stuccoed walls, low-pitched hip roofs red Spanish tile, projecting wood cornice on paired brackets at outer corners, symmetrical fenestration, rectangular tripartite steel casements with wooden shutters/plain sills, Churrigueresque entry surround.
MATCH: name-sim 1.00 'Coronado Hotel' dist2.5m. Score 62.5, dist 2.5m, area 543.7m2, GERS 010da096-7c38-4f50-98c9-2d3e4a6e4f8d v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front +v, modelled 24.8x23.6m (shrink 0.96/0.96 of footprint bbox) centred offset (3.62,-3.02).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001622"; NAME="Coronado Hotel"; GERS="010da096-7c38-4f50-98c9-2d3e4a6e4f8d"
ANG=0; EAVE=10.8; TOTAL=13.0; W=24.8; D=23.6; CU=3.62; CV=-3.02
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.62, 0.28, 0.18, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.96535669,32.22363634)
FOOTPRINTS=[{'gersId': '010da096-7c38-4f50-98c9-2d3e4a6e4f8d', 'version': 2, 'outline': [[-110.9654554, 32.2236451], [-110.9654539, 32.2234978], [-110.965181, 32.2234994], [-110.9651822, 32.2237203], [-110.9653471, 32.2237198], [-110.9653468, 32.2237117], [-110.9653455, 32.223643], [-110.9654429, 32.2236449], [-110.9654554, 32.2236451]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c82f7205cabd5bc090341367a01c4040ec9227ffc9bd5bc02ddd6e939b1c40401e6e8786c5bd5bc07bd6daa09b1c40409beb8f8bc5bd5bc0c4f9e5dda21c404076f2333fc8bd5bc0dc3bb4d9a21c404017d3f13dc8bd5bc0c59dc195a21c4040cff57d38c8bd5bc05b7d7555a01c4040f26904d1c9bd5bc066b56565a01c4040c82f7205cabd5bc090341367a01c4040",-110.96535669,32.22363634)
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
    # L plan opening to the NW corner: front range + leg, red-tile hips.
    pw(s,-W2,W2,D2-10,D2,0,EAVE); pw(s,-W2,-W2+10,-D2,D2-10,0,EAVE)
    s.roof_hip(-W2,W2,D2-10,D2,EAVE,TOTAL,4.5,over=0.45)
    s.roof_hip(-W2,-W2+10,-D2,D2-10,EAVE,TOTAL,4.5,over=0.45)
    br(s,-W2,W2,D2-10,D2,10.25,10.8,'trim',off=0.16)      # projecting cornice
    br(s,-W2,-W2+10,-D2,D2-10,10.25,10.8,'trim',off=0.16)
    s.brackets(nS(-W2,W2,D2),10.25,n=11); s.brackets(wS(-W2,-D2,D2),10.25,n=10)
    s.chimney(-7.5,6.5,11.2,TOTAL,0.8,mat='wall'); s.chimney(6.5,6.5,11.2,TOTAL,0.8,mat='wall')
    # corner entry with Churrigueresque surround at the front-left corner
    s.box(-W2+0.5,-W2+4.6,D2-0.05,D2+0.55,0,5.2,mat='trim'); pw(s,-W2+0.5,-W2+4.6,D2,D2+0.57,0,5.2,mat='trim',sides='N')
    s.box(-W2+1.1,-W2+4.0,D2-0.05,D2+0.7,5.2,5.75,mat='trim')
    s.box(-W2+1.7,-W2+3.4,D2-0.05,D2+0.8,5.75,6.25,mat='roof')
    fw(s,nS(-W2+0.5,-W2+4.6,D2+0.55),.5,2.1,0.05,3.7,'arch')
    fw(s,nS(-W2+0.5,-W2+4.6,D2+0.7),.5,1.0,4.15,5.05,'arch')
    s.box(-W2+0.9,-W2+4.2,D2+0.5,D2+1.5,3.95,4.15,mat='trim')  # small balcony over entry
    s.rail(nS(-W2+1.0,-W2+4.1,D2+1.45),4.15,4.95,n=7)
    # tripartite casements with shutters on modelled walls only
    def trip(seg,t,fl):
        fw(s,seg,t,1.85,fl,fl+2.2)
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        fw(s,seg,t-1.35/L,0.55,fl,fl+2.2,'rect',mat='trim')
        fw(s,seg,t+1.35/L,0.55,fl,fl+2.2,'rect',mat='trim')
    for fl in (1.3,4.7,8.1):
        for uu in (-4.5,0.5,5.5,10.0):
            trip(nS(uu-1.6,uu+1.6,D2),.5,fl)
        trip(nS(-W2+0.5,-W2+4.6,D2),.5,fl) if fl>2 else None
    for fl in (1.3,4.7,8.1):
        for vv in (4.2,8.6):
            trip(eS(W2,vv-1.6,vv+1.6),.5,fl)              # front-range right wall
        for uu in (1.5,6.5,10.5):
            trip(sS(uu-1.6,uu+1.6,D2-10),.5,fl)           # notch wall
        for vv in (-8.5,-4.0,0.0):
            trip(eS(-W2+10,vv-1.6,vv+1.6),.5,fl)          # leg east (notch) wall
            trip(wS(-W2,vv-1.6,vv+1.6),.5,fl)
        for uu in (-10.0,-6.0):
            trip(sS(uu-1.6,uu+1.6,-D2),.5,fl)             # leg back wall
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.8m/total 13.0m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
