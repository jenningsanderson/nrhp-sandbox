#!/usr/bin/env python3
"""Cordova House (72000198), 173-177 N. Meyer Ave., Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Single-story L-plan unfired adobe, cement plaster, flat roof with slight later parapet of fired adobe brick, no porches/overhangs, doors open directly to Meyer Ave street, simple panel doors with narrow fixed lights on three sides, double-hung windows, simple wood trim. Short leg of L faces east/Meyer.
MATCH: REJECT point-in 'Tucson Museum of Art' 2122m2 merged; choose 'La Casa Cordova' 193m2 dist13.9m by name/size convergence. Score 26.1, dist 13.9m, area 193.1m2, GERS cbeaaf14-fc3b-4506-9d04-e42726d3b74b v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v, modelled 18.0x19.8m (shrink 0.82/0.82 of footprint bbox) centred offset (1.06,-2.02).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="72000198"; NAME="Cordova House"; GERS="cbeaaf14-fc3b-4506-9d04-e42726d3b74b"
ANG=-90; EAVE=4.0; TOTAL=4.4; W=18.0; D=19.8; CU=1.06; CV=-2.02
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.58, 0.34, 0.24, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"  # roof mat = fired adobe-brick parapet tone; accent dark glass only; flat slabs pale trim
ANCHOR=(-110.97469723,32.22391617)
FOOTPRINTS=[{'gersId': 'cbeaaf14-fc3b-4506-9d04-e42726d3b74b', 'version': 2, 'outline': [[-110.9746309, 32.224006], [-110.9746874, 32.2239954], [-110.9746599, 32.2238905], [-110.9748467, 32.2238554], [-110.9748341, 32.2238071], [-110.9745907, 32.2238528], [-110.9746309, 32.224006]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f24a485a60be5bc0cc0d863aac1c4040b0b4424761be5bc02bba9ae1ab1c404040ceead360be5bc04bb1a371a81c404044c769e363be5bc03904334ba71c4040a3a190ae63be5bc06a8e07b6a51c404016dfabb15fbe5bc01c8f6335a71c4040f24a485a60be5bc0cc0d863aac1c4040",-110.97469723,32.22391617)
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
    # L plan: main range v-D2..D2-6, short leg u-W2..-W2+8 to Meyer (+v).
    pw(s,-W2,W2,-D2,D2-6,0,EAVE); pw(s,-W2,-W2+8,D2-6,D2,0,EAVE)
    flat(s,-W2,W2,-D2,D2-6); flat(s,-W2,-W2+8,D2-6,D2)
    # fired-brick parapet course on both ranges (roof material, not accent)
    br(s,-W2,W2,-D2,D2-6,3.78,4.05,'roof',off=0.08)
    br(s,-W2,-W2+8,D2-6,D2,3.78,4.05,'roof',off=0.08)
    # openings on modelled walls only (none across the L notch)
    fw(s,nS(-W2,-W2+8,D2),.38,1.2,0,2.6,'door')          # leg front to Meyer
    fw(s,nS(-W2,-W2+8,D2),.78,1.0,0.9,2.5)
    fw(s,nS(-W2+8,W2,D2-6),.3,1.2,0,2.6,'door')          # main-range notch wall
    fw(s,nS(-W2+8,W2,D2-6),.72,1.0,0.9,2.5)
    fw(s,eS(-W2+8,D2-6,D2),.5,1.0,0.9,2.5)               # leg east wall
    for vv in (-6.5,-1.5,2.0):
        fw(s,eS(W2,vv-1.4,vv+1.4),.5,1.0,0.9,2.5)
    for uu in (-6,0,6):
        fw(s,sS(uu-1.4,uu+1.4,-D2),.5,1.0,0.9,2.5)
    for vv in (-6,0,6):
        fw(s,wS(-W2,vv-1.4,vv+1.4),.5,1.0,0.9,2.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 4.4m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
