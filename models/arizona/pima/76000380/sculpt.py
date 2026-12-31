#!/usr/bin/env python3
"""Warner, Solomon, House and Mill (76000380), 350 S. Grand Ave., Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. L-shaped single-story adobe, one room deep, flat roof with parapet, stuccoed exterior, wood-framed doors/windows, 2ft walls, 10-13ft ceilings, basalt foundation, corner fireplaces (exterior chimney form undocumented — none), adobe patio wall. Mill ruins/demolished, not modelled.
MATCH: nearest 6.7m score33.3, L-size convergence; mill demolished 1929 — house only modelled. Score 33.3, dist 6.7m, area 226.8m2, GERS 63c52a3d-6a0c-4e66-ab19-136ba96c92a7 v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg, front +v, modelled 11.1x19.5m (shrink 0.95/0.95 of footprint bbox) centred offset (0.25,-0.57).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76000380"; NAME="Warner, Solomon, House and Mill"; GERS="63c52a3d-6a0c-4e66-ab19-136ba96c92a7"
ANG=90; EAVE=4.2; TOTAL=4.6; W=11.1; D=19.5; CU=0.25; CV=-0.57
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.34, 0.32, 0.30, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"  # roof mat = basalt foundation tone (dark, not black); accent dark glass only; flat slabs pale trim
ANCHOR=(-110.98859108,32.21465473)
FOOTPRINTS=[{'gersId': '63c52a3d-6a0c-4e66-ab19-136ba96c92a7', 'version': 2, 'outline': [[-110.9885558, 32.2146059], [-110.988476, 32.214607], [-110.988478, 32.21471], [-110.988639, 32.214708], [-110.988638, 32.214699], [-110.988694, 32.214698], [-110.988692, 32.214604], [-110.9885558, 32.2146059]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000005ad18b7f44bf5bc0ab03c534781b40406138d73043bf5bc0103fff3d781b404031b43a3943bf5bc0e40f069e7b1b4040362383dc45bf5bc044183f8d7b1b40404d6551d845bf5bc0f1bdbf417b1b404017f032c346bf5bc020425c397b1b40404774cfba46bf5bc09fcbd424781b40405ad18b7f44bf5bc0ab03c534781b4040",-110.98859108,32.21465473)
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
    # L, one room deep: front range + leg; basalt foundation both ranges.
    pw(s,-W2,W2,D2-5.5,D2,0,EAVE); pw(s,-W2,-W2+5,-D2,D2-5.5,0,EAVE)
    flat(s,-W2,W2,D2-5.5,D2); flat(s,-W2,-W2+5,-D2,D2-5.5)
    br(s,-W2,W2,D2-5.5,D2,0,0.55,'roof',off=0.09)         # basalt foundation
    br(s,-W2,-W2+5,-D2,D2-5.5,0,0.55,'roof',off=0.09)
    br(s,-W2,W2,D2-5.5,D2,3.95,4.2,'trim',off=0.08)
    # openings on modelled walls only (none across the L notch)
    fw(s,nS(-1.1,1.1,D2),.5,1.3,0,2.7,'door')
    for uu in (-4.2,4.2):
        fw(s,nS(uu-0.75,uu+0.75,D2),.5,1.0,1.0,2.6)
    fw(s,sS(0.8,4.6,D2-5.5),.5,1.05,0,2.6,'door')         # notch wall of front range
    fw(s,eS(W2,D2-4.6,D2-1.2),.5,1.0,1.0,2.6)             # front-range right wall
    for vv in (-7.5,-3.5,0.5):
        fw(s,eS(-W2+5,vv-1.3,vv+1.3),.5,1.0,1.0,2.6)      # leg east (notch) wall
        fw(s,wS(-W2,vv-1.3,vv+1.3),.5,1.0,1.0,2.6)
    fw(s,sS(-W2,-W2+5,-D2),.5,1.05,0,2.6,'door')
    # adobe patio wall attached to the leg, capped
    s.box(-W2+5,W2-0.6,-2.35,-2.05,0,2.0,mat='wall')
    s.box(-W2+5,W2-0.6,-2.45,-1.95,2.0,2.18,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 4.6m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
