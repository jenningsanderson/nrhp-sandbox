#!/usr/bin/env python3
"""Old Main, University of Arizona (72000199), University of Arizona campus, Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Two-story elongated cross plan ~195x120ft, center section with wings N/S, four pyramidal-roofed towers ~50ft centered on four sides marking arched entries (primary E/W), raised basement, 12ft-wide roofed porch surrounding second story (shed roof, brick posts below, wood posts+rail above), Mansard-variant main roof, first story ashlar stone, second red brick.
MATCH: point-in-footprint, name 'Old Main'. Score 90.0, dist 0.0m, area 2051.2m2, GERS 6c30db47-af88-40fc-8271-4378ed98c520 v3.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v, modelled 63.1x36.7m (shrink 0.92/0.92 of footprint bbox) centred offset (0.59,-0.6).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="72000199"; NAME="Old Main, University of Arizona"; GERS="6c30db47-af88-40fc-8271-4378ed98c520"
ANG=-90; EAVE=10.5; TOTAL=15.2; W=63.1; D=36.7; CU=0.59; CV=-0.6
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-110.9534429,32.23188316)
FOOTPRINTS=[{'gersId': '6c30db47-af88-40fc-8271-4378ed98c520', 'version': 3, 'outline': [[-110.9533405, 32.2317156], [-110.9532383, 32.2317154], [-110.9532379, 32.2318769], [-110.9532375, 32.2320419], [-110.953344, 32.2320421], [-110.9533437, 32.2321758], [-110.953382, 32.2321759], [-110.953382, 32.2321878], [-110.9534421, 32.2321879], [-110.9535123, 32.232188], [-110.9535123, 32.2321733], [-110.9535525, 32.2321734], [-110.9535528, 32.232039], [-110.9536602, 32.2320392], [-110.9536606, 32.2318774], [-110.953661, 32.2317124], [-110.9535461, 32.2317122], [-110.9535464, 32.231578], [-110.953511, 32.231578], [-110.9535111, 32.2315678], [-110.953387, 32.2315676], [-110.953387, 32.2315774], [-110.9533408, 32.2315773], [-110.9533405, 32.2317156]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000018000000f25cdf8703bd5bc08cfc55dba81d4040dbf236db01bd5bc0627da8d9a81d4040b27389d901bd5bc054196b24ae1d404088f4dbd701bd5bc09ee6898cb31d40409f758d9603bd5bc0c865378eb31d404040564b9503bd5bc019f6c5efb71d404016a6ef3504bd5bc0aeb59cf0b71d404016a6ef3504bd5bc0ddc36f54b81d40404b88033205bd5bc072834655b81d40405c35745806bd5bc007431d56b81d40405c35745806bd5bc09040cddab71d404038a1100107bd5bc02500a4dbb71d404097c0520207bd5bc0c2323674b31d4040cc9fcac408bd5bc0ecb1e375b31d4040f61e78c608bd5bc03cd79c28ae1d40401f9e25c808bd5bc0f1097ec0a81d40409dae38e606bd5bc0c78ad0bea81d4040fccd7ae706bd5bc08e3c1059a41d40401558005306bd5bc08e3c1059a41d4040dfb76b5306bd5bc041e77f03a41d40409f5be84a04bd5bc01768d201a41d40409f5be84a04bd5bc011bf0754a41d4040527c218903bd5bc07cff3053a41d4040f25cdf8703bd5bc08cfc55dba81d4040",-110.9534429,32.23188316)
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
    # Elongated cross plan; ashlar stone first story (trim) under red-brick
    # second story (wall), raised basement band in roof-grey stone.
    for (u0,u1,v0,v1) in ((-W2,W2,-D2+7,D2-7),(-11,11,-D2,D2)):
        pw(s,u0,u1,v0,v1,0,4.55,mat='trim')               # stone first story
        pw(s,u0,u1,v0,v1,4.55,EAVE,mat='wall')            # brick second story
        br(s,u0,u1,v0,v1,0,0.85,'roof',off=0.09)          # raised basement
    # Mansard-variant roofs: steep hips with flat caps, both ranges
    s.roof_hip(-W2,W2,-D2+7,D2-7,EAVE,13.6,7.5,over=0.35)
    s.roof_hip(-11,11,-D2,D2,EAVE,13.6,6.5,over=0.35)
    s.box(-W2+7.5,W2-7.5,-2.2,2.2,13.35,13.65,mat='roof')
    s.box(-2.2,2.2,-D2+6.5,D2-6.5,13.35,13.65,mat='roof')
    # continuous surrounding second-story porch: deck + roof slabs attached
    # on all sides of both ranges, brick posts below, wood posts + rail above
    slabs=[(-W2-0.4,W2+0.4,D2-7,D2-3.4),(-W2-0.4,W2+0.4,-D2+3.4,-D2+7),
           (-W2-3.6,-W2,-D2+7,D2-7),(W2,W2+3.6,-D2+7,D2-7),
           (11,14.6,-D2,D2-7),(11,14.6,D2-7,D2),(-14.6,-11,-D2,D2-7),(-14.6,-11,D2-7,D2),
           (-11,11,D2,D2+3.6),(-11,11,-D2-3.6,-D2)]
    for (u0,u1,v0,v1) in slabs:
        s.box(u0,u1,v0,v1,4.55,4.82,mat='trim')           # porch deck
        s.box(u0,u1,v0,v1,8.75,9.0,mat='roof')            # porch roof
    def porch_run(seg):
        a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(2,int(L/4.5)+1)
        for i in range(n):
            u=a[0]+(b[0]-a[0])*i/(n-1); v=a[1]+(b[1]-a[1])*i/(n-1)
            s.column(u,v,0,4.55,0.24,mat='wall')          # brick post below
            s.column(u,v,4.82,8.75,0.13,mat='trim')       # wood post above
        s.rail(seg,4.82,5.75,n=max(5,int(L/2.2)))
    porch_run(nS(-W2,W2,D2-3.7)); porch_run(sS(-W2,W2,-D2+3.7))
    porch_run(wS(-W2-3.3,-D2+7,D2-7)); porch_run(eS(W2+3.3,-D2+7,D2-7))
    porch_run(nS(-11,11,D2+3.3)); porch_run(sS(-11,11,-D2-3.3))
    porch_run(eS(14.3,-D2+1,D2-8)); porch_run(wS(-14.3,-D2+1,D2-8))
    porch_run(eS(14.3,-D2+8,D2-1)); porch_run(wS(-14.3,-D2+8,D2-1))
    # four pyramidal entry towers centred on the four sides
    for (uu,vv) in ((0,D2-3.5),(0,-D2+3.5),(-W2+3.5,0),(W2-3.5,0)):
        pw(s,uu-3.2,uu+3.2,vv-3.2,vv+3.2,0,4.55,mat='trim')
        pw(s,uu-3.2,uu+3.2,vv-3.2,vv+3.2,4.55,12.6,mat='wall')
        s.pyramid(uu,vv,3.7,3.7,12.6,15.2,mat='roof')
    fw(s,nS(-2.6,2.6,D2-0.3),.5,2.6,0,3.6,'arch'); fw(s,sS(-2.6,2.6,-D2+0.3),.5,2.6,0,3.6,'arch')
    fw(s,wS(-W2+0.3,-2.6,2.6),.5,2.4,0,3.5,'arch'); fw(s,eS(W2-0.3,-2.6,2.6),.5,2.4,0,3.5,'arch')
    # arched windows on modelled walls only (clear of the cross recesses)
    for uu in (-27,-21,-15.5,15.5,21,27):
        fw(s,nS(uu-1,uu+1,D2-7),.5,1.3,1.2,3.9,'arch'); fw(s,nS(uu-1,uu+1,D2-7),.5,1.3,5.3,8.5,'arch')
        fw(s,sS(uu-1,uu+1,-D2+7),.5,1.3,1.2,3.9,'arch'); fw(s,sS(uu-1,uu+1,-D2+7),.5,1.3,5.3,8.5,'arch')
    for sgn in (-1,1):
        for vv in (-14.8,14.8):
            seg=eS(11,vv-1.6,vv+1.6) if sgn>0 else wS(-11,vv-1.6,vv+1.6)
            fw(s,seg,.5,1.3,1.2,3.9,'arch'); fw(s,seg,.5,1.3,5.3,8.5,'arch')
        seg=nS(sgn*5-1,sgn*5+1,D2) if sgn>0 else nS(-6,-4,D2)
        fw(s,seg,.5,1.3,5.3,8.5,'arch')
    br(s,-W2,W2,-D2+7,D2-7,4.4,4.62,'trim',off=0.1)       # stone/brick storey break
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 15.2m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
