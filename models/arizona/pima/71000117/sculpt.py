#!/usr/bin/env python3
"""Old Adobe Patio (71000117), 40 W. Broadway, Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Two adobe dwellings facing opposite streets (Broadway north, Jackson south) linked on east by rooms, wall/carriage house west enclosing central patio, 17 rooms. Broadway house: covered porch on wooden columns with curved brackets, central doorway, six double-hung windows + two panel doors on north facade. Jackson facade flush, three paneled doors with transoms, six casement windows. Both flat roofs, vigas/savinas.
MATCH: REJECT point-in 1847m2/20.8m merged modern block and Citizen Building; choose 'Charles O. Brown House' 366m2 dist24.5m — nomination: Old Adobe Patio is the Charles O. Brown House complex. Score 15.5, dist 24.5m, area 366.5m2, GERS 9bc2a3dc-f7e2-4749-ab7a-63d045458181 v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front +v, modelled 19.8x28.8m (shrink 0.92/0.92 of footprint bbox) centred offset (1.32,-3.37).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="71000117"; NAME="Old Adobe Patio"; GERS="9bc2a3dc-f7e2-4749-ab7a-63d045458181"
ANG=0; EAVE=4.4; TOTAL=4.8; W=19.8; D=28.8; CU=1.32; CV=-3.37
WALL=[0.90, 0.84, 0.72, 1]; ROOF=[0.78, 0.74, 0.66, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"  # light stucco per photo; accent dark glass only
ANCHOR=(-110.97187153,32.22075669)
FOOTPRINTS=[{'gersId': '9bc2a3dc-f7e2-4749-ab7a-63d045458181', 'version': 2, 'outline': [[-110.9719188, 32.2208676], [-110.9719719, 32.2208643], [-110.9719656, 32.2207469], [-110.9719049, 32.2207519], [-110.9718489, 32.2207564], [-110.9718297, 32.2205848], [-110.9717942, 32.2205877], [-110.9717432, 32.2205926], [-110.971773, 32.2208565], [-110.9719178, 32.2208473], [-110.9719188, 32.2208676]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008617e9ea33be5bc07d5fb763451c404062c8a0c934be5bc04ead0848451c4040923534af34be5bc0c118366f411c40409e149cb033be5bc0d3832799411c4040d489bac532be5bc0fc30e7be411c404004b2327532be5bc052ff6a1f3c1c404052dc4ce031be5bc02fb3be373c1c40401107640a31be5bc0ac5ed9603c1c4040b188618731be5bc0f44d9a06451c40409e59b7e633be5bc078746db9441c40408617e9ea33be5bc07d5fb763451c4040",-110.97187153,32.22075669)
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
    # Patio ring: Broadway (front) + Jackson (back) dwellings, east link
    # range, west carriage-house wall range; every range roofed.
    pw(s,-W2,W2,D2-7,D2,0,EAVE); pw(s,-W2,W2,-D2,-D2+7,0,EAVE)
    pw(s,W2-5,W2,-D2+7,D2-7,0,EAVE); pw(s,-W2,-W2+3.4,-D2+7,D2-7,0,3.4)
    flat(s,-W2,W2,D2-7,D2); flat(s,-W2,W2,-D2,-D2+7)
    flat(s,W2-5,W2,-D2+7,D2-7)                       # east link roof (was open)
    flat(s,-W2,-W2+3.4,-D2+7,D2-7,h=3.4)             # west range roof (was open)
    br(s,-W2,W2,D2-7,D2,4.15,4.4,'trim',off=0.08); br(s,-W2,W2,-D2,-D2+7,4.15,4.4,'trim',off=0.08)
    # Broadway front: central door, six double-hung windows, two panel doors
    fw(s,nS(-1.1,1.1,D2),.5,1.3,0,2.7,'door')
    for uu in (-7.6,-5.4,-3.2,3.2,5.4,7.6):
        fw(s,nS(uu-0.6,uu+0.6,D2),.5,0.95,0.9,2.6)
    for uu in (-9.0,9.0):
        fw(s,nS(uu-0.55,uu+0.55,D2),.5,0.95,0,2.5,'door')
    # Jackson back: three paneled doors with transoms, six casements
    for uu in (-6.2,0,6.2):
        fw(s,sS(uu-0.65,uu+0.65,-D2),.5,1.15,0,2.7,'door')
    for uu in (-8.6,-3.6,-1.9,1.9,3.6,8.6):
        fw(s,sS(uu-0.5,uu+0.5,-D2),.5,0.8,0.9,2.5)
    # courtyard faces: doors/windows onto the patio
    for uu in (-4.5,4.5):
        fw(s,sS(uu-0.6,uu+0.6,D2-7),.5,1.05,0,2.55,'door')
        fw(s,nS(uu-0.6,uu+0.6,-D2+7),.5,1.05,0,2.55,'door')
    fw(s,wS(W2-5,-3,3),.5,1.0,0.9,2.5); fw(s,eS(-W2+3.4,-3,3),.5,1.0,0.9,2.5)
    # Broadway covered porch: slab on wood columns, brackets + vigas
    porch(s,-W2+1.2,W2-1.2,D2,D2+2.4,3.35,outer='N')
    s.brackets(nS(-W2+1.2,W2-1.2,D2+2.1),3.35,n=9)
    for uu in (-8,-4,0,4,8):
        s.box(uu-0.14,uu+0.14,D2,D2+0.8,3.95,4.18,mat='trim')  # viga ends
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 4.8m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
