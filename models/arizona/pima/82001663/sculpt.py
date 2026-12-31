#!/usr/bin/env python3
"""Cannon, Dr. William Austin, House (82001663), 1189 E. Speedway, Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. One-story L-plan Bungalow, stuccoed brick, south facade front-gable frontispiece (N-S) + hip-roofed east wing, open-truss cornice brackets, finials on gable apexes, elliptical attic ventilator in south gable, recessed corner entry under inset porch, oak/glass door with sidelights, 1/1 windows stucco sills, low-pitched rolled-asphalt roof over wood shingles, two stuccoed chimneys (one per section).
MATCH: REJECT 'Smith House' footprint (that is 82002090, immediately east per nomination); choose 'Douglass House' 158m2 dist6.2m — nomination title Cannon/Douglass House, adjacent east to Smith. Score 33.8, dist 6.2m, area 158.2m2, GERS a623a327-a35b-4efd-9778-79b2b5aeae89 v4.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg, front +v, modelled 13.2x11.6m (shrink 0.96/0.96 of footprint bbox) centred offset (1.9,-0.48).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001663"; NAME="Cannon, Dr. William Austin, House"; GERS="a623a327-a35b-4efd-9778-79b2b5aeae89"
ANG=180; EAVE=3.9; TOTAL=6.9; W=13.2; D=11.6; CU=1.9; CV=-0.48
WALL=[0.84, 0.76, 0.62, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.95427414,32.23623594)
FOOTPRINTS=[{'gersId': 'a623a327-a35b-4efd-9778-79b2b5aeae89', 'version': 4, 'outline': [[-110.9542212, 32.2362936], [-110.954366, 32.236295], [-110.9543674, 32.2361865], [-110.9542605, 32.2361855], [-110.9542603, 32.2361989], [-110.9542224, 32.2361985], [-110.9542212, 32.2362936]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000098c9cbf511bd5bc0872062de3e1e4040849a215514bd5bc0aa9a20ea3e1e404096d7005b14bd5bc0dca0f65b3b1e404056d7a19a12bd5bc00b2593533b1e4040c117cb9912bd5bc0f36cfbc33b1e40401547d4fa11bd5bc0a06ea0c03b1e404098c9cbf511bd5bc0872062de3e1e4040",-110.95427414,32.23623594)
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
    # L-plan Bungalow: south front-gable block + hip-roofed east wing.
    pw(s,-W2,1.5,-D2,D2,0,EAVE); s.roof_gable(-W2,1.5,-D2,D2,EAVE,6.2,axis='v',over=0.45)
    pw(s,1.5,W2,-D2+1,D2,0,EAVE-0.3); s.roof_hip(1.5,W2,-D2+1,D2,EAVE-0.3,5.0,3,over=0.4)
    # front: 1/1 windows, recessed corner entry under inset porch
    fw(s,nS(-5.6,-3.4,D2),.5,1.35,0.9,2.8); fw(s,nS(3.6,5.8,D2),.5,1.25,0.9,2.8)
    fw(s,nS(0.1,2.1,D2),.5,1.15,0,2.5,'door')
    porch(s,-0.5,3.2,D2-0.1,D2+1.9,3.15,outer='N')
    fw(s,nS(-3.9,-1.5,D2),.5,1.05,4.55,5.5,'disc')        # elliptical attic ventilator
    s.column(-2.55,D2+0.15,5.9,TOTAL,0.07,mat='trim')     # gable finial
    s.brackets(nS(-W2,1.5,D2),3.85,n=6)                   # open-truss brackets, front block only
    # side/rear rhythm on modelled walls
    for vv in (-3.6,0.4,3.8):
        fw(s,wS(-W2,vv-1.2,vv+1.2),.5,1.05,0.9,2.7)
    for vv in (-2.6,1.4):
        fw(s,eS(W2,vv-1.2,vv+1.2),.5,1.05,0.9,2.7)
    for uu in (-4.6,-1.2):
        fw(s,sS(uu-1.1,uu+1.1,-D2),.5,1.05,0.9,2.7)
    fw(s,sS(3.2,5.6,-D2+1),.5,1.05,0.9,2.7)
    fw(s,sS(0.2,2.4,-D2+1),.5,1.0,0,2.4,'door')           # rear door, east wing
    s.chimney(-3.5,-1,4.5,6.7,0.75,mat='wall'); s.chimney(4.2,-1,4.2,6.2,0.75,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.2m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
