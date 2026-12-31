#!/usr/bin/env python3
"""Pima County Courthouse (78000566), 115 N. Church St., Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Spanish Colonial Revival: U-shaped, 2-story N/S wings + 3-story center, quadrangle arcade with bracketed beams, low-pitched red tile roof, plastered walls, churrigueresque entries, balconies, arcaded portales, blue/yellow/green tiled dome 32ft dia. on central tower 100ft total, octagonal tower base, carved parapet/finials, denticulated cornice, copper lantern+finial.
MATCH: name-sim 0.92 'Old Pima County Courthouse', dist9.1m, overlap1.00; REJECT newer 'Pima County Courthouse' 265m away; merged block shrunk. Score 83.8, dist 9.1m, area 3126.6m2, GERS 8a57c11f-8be3-4195-a57f-1c6a3448d097 v3.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v, modelled 76.7x45.3m (shrink 0.72/0.72 of footprint bbox) centred offset (5.49,0.13).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78000566"; NAME="Pima County Courthouse"; GERS="8a57c11f-8be3-4195-a57f-1c6a3448d097"
ANG=-90; EAVE=9.5; TOTAL=30.5; W=76.7; D=45.3; CU=5.49; CV=0.13
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.62, 0.28, 0.18, 1]; ACCENT=[0.12, 0.28, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-110.97309872,32.22310605)
FOOTPRINTS=[{'gersId': '8a57c11f-8be3-4195-a57f-1c6a3448d097', 'version': 3, 'outline': [[-110.972766, 32.2226714], [-110.9727693, 32.2226825], [-110.9728668, 32.2230098], [-110.9728926, 32.2230041], [-110.972938, 32.2231495], [-110.9729499, 32.2231877], [-110.9729625, 32.2232281], [-110.973008, 32.2233739], [-110.9729811, 32.2233799], [-110.9730272, 32.2235276], [-110.9732045, 32.2234881], [-110.9732176, 32.2234852], [-110.9732342, 32.2235383], [-110.9732638, 32.2235317], [-110.9732921, 32.2235254], [-110.9732753, 32.2234715], [-110.9732838, 32.2234696], [-110.9734312, 32.2234367], [-110.9733311, 32.223116], [-110.9733275, 32.2231043], [-110.9733233, 32.223091], [-110.9732247, 32.2227747], [-110.9731797, 32.2226383], [-110.9731644, 32.2225919], [-110.9731617, 32.2225838], [-110.9731586, 32.2225744], [-110.9727634, 32.2226627], [-110.972766, 32.2226714]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000020000001c000000492a53cc41be5bc09560167f801c404061832ada41be5bc01d7233dc801c40404f571c7343be5bc000d8ca958b1c40404ee152df43be5bc0dc2ffa658b1c404048c2be9d44be5bc0334fae29901c40406049a8cf44be5bc04a2f206a911c4040006f810445be5bc02c8606bd921c4040c4af58c345be5bc0d6a31584971c40401208855245be5bc0b88a6ab6971c40409587e01346be5bc06ee0698d9c1c40407bf486fb48be5bc0c84510429b1c404010f9783249be5bc0ec91bc299b1c40405116197849be5bc0a4f32be79c1c40405dd83ff449be5bc0458fceaf9c1c404021bdf26a4abe5bc0a469f57a9c1c40404be07b244abe5bc0460bd0b69a1c404081ae22484abe5bc03ad3dfa69a1c4040fc3960b24cbe5bc0f39ce392991c404080ab860e4bbe5bc06f9ba9108f1c404009336dff4abe5bc06a0c84ae8e1c4040d47bcfed4abe5bc01684f23e8e1c4040348a405049be5bc02870a1e1831c40406428829348be5bc024ab6c697f1c40406ae8555348be5bc0606d31e47d1c404011ce024848be5bc049cf3ea07d1c40408e34023b48be5bc0a27664517d1c4040bb6f6bc141be5bc000451b36801c4040492a53cc41be5bc09560167f801c4040110000006a5e1fe747be5bc07ee5417a8a1c40402e5adb6f48be5bc0883fd4c78d1c40400a534abe48be5bc0694e03ab8f1c4040528ce20b49be5bc0629f008a911c4040990a968f49be5bc013c836ba941c4040a58dd94848be5bc00143a044951c40401172deff47be5bc0ae725765951c40400b11cbc147be5bc072e4dc81951c404035dbcb6c46be5bc0bf95911f961c4040533c2eaa45be5bc05c9a1194911c4040cb86359545be5bc027593d16911c4040f4eed98445be5bc0cecbbcb0901c40409bee2bc544be5bc09521d8028c1c40406b1f3c2446be5bc08f368e588b1c40408fde156646be5bc04e4700378b1c4040b8b9e7af46be5bc0e3d8c4138b1c40406a5e1fe747be5bc07ee5417a8a1c4040",-110.97309872,32.22310605)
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
    # Legible U quadrangle open to the front (+v): rear range v-D2..6,
    # legs u +/-(27..W2) v6..D2, courtyard between, arcade portales inside.
    pw(s,-W2,W2,-D2,6,0,EAVE); pw(s,-W2,-27,6,D2,0,EAVE); pw(s,27,W2,6,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,6,EAVE,EAVE+2.6,8,over=0.4)     # low red-tile roofs per range
    s.roof_hip(-W2,-27,6,D2,EAVE,EAVE+2.4,5,over=0.4); s.roof_hip(27,W2,6,D2,EAVE,EAVE+2.4,5,over=0.4)
    br(s,-W2,W2,-D2,6,8.9,9.5,'trim',off=0.12)            # denticulated cornice read
    br(s,-W2,-27,6,D2,8.9,9.5,'trim',off=0.12); br(s,27,W2,6,D2,8.9,9.5,'trim',off=0.12)
    # central tower + octagonal drum + blue-tiled dome (dome, not cone)
    pw(s,-7,7,-16,2,0,15.0)
    s.cyl(0,-7,6.2,15.0,19.0,mat='wall',seg=8)
    for seg in (nS(-2.2,2.2,-7+6.1),sS(-2.2,2.2,-7-6.1),eS(6.1,-9.2,-4.8),wS(-6.1,-9.2,-4.8)):
        fw(s,seg,.5,1.3,16.0,18.4,'arch',mat='accent')
    dome(s,0,-7,6.5,19.0,0.82,'accent')                   # polychrome tile dome
    s.cyl(0,-7,1.6,24.2,27.2,mat='accent',seg=8)          # lantern
    s.cone(0,-7,1.8,27.2,TOTAL,mat='trim',seg=8)          # copper lantern cap
    for uu in (-6.6,6.6):
        s.column(uu,1.4,15.0,17.0,0.35,mat='trim')        # carved finials
    # courtyard arcade portales on three inner faces, slab + columns + arches
    s.box(-27,27,3.6,6.0,4.45,4.8,mat='roof'); arcade(s,sS(-26,26,3.9),4.45,narch=9)
    s.box(-27,-24.6,6,D2,4.45,4.8,mat='roof'); arcade(s,eS(-24.9,7,D2-1),4.45,narch=3)
    s.box(24.6,27,6,D2,4.45,4.8,mat='roof'); arcade(s,wS(24.9,7,D2-1),4.45,narch=3)
    # churrigueresque centre entry from the courtyard + leg-front entries
    s.box(-2.6,2.6,5.55,6.05,0,5.6,mat='trim'); pw(s,-2.6,2.6,5.53,6.05,0,5.6,mat='trim',sides='S'); fw(s,sS(-2.6,2.6,5.53),.5,2.7,0,4.6,'arch')
    for sgn in (-1,1):
        u0,u1=(27,W2) if sgn>0 else (-W2,-27)
        s.box((u0+u1)/2-2.3,(u0+u1)/2+2.3,D2-0.05,D2+0.45,0,5.4,mat='trim')
        fw(s,nS((u0+u1)/2-2.3,(u0+u1)/2+2.3,D2+0.45),.5,2.4,0,4.4,'arch')
        for uu in ((u0+u1)/2-4.2,(u0+u1)/2+4.2):
            fw(s,nS(uu-0.9,uu+0.9,D2),.5,1.3,5.6,8.5,'arch')
    # windows on modelled walls only: back, outer legs, courtyard upper tier
    for uu in (-32,-24,-16,16,24,32):
        fw(s,sS(uu-1.1,uu+1.1,-D2),.5,1.5,1.2,4.2,'arch'); fw(s,sS(uu-1.1,uu+1.1,-D2),.5,1.4,5.5,8.5,'arch')
    for uu in (-22,-15,-8,8,15,22):
        fw(s,sS(uu-1,uu+1,6),.5,1.4,5.5,8.5,'arch')        # above the arcade
    for vv in (9.5,14.5,19.5):
        fw(s,wS(-W2,vv-1.6,vv+1.6),.5,1.5,1.2,4.2,'arch'); fw(s,wS(-W2,vv-1.6,vv+1.6),.5,1.4,5.5,8.5,'arch')
        fw(s,eS(W2,vv-1.6,vv+1.6),.5,1.5,1.2,4.2,'arch'); fw(s,eS(W2,vv-1.6,vv+1.6),.5,1.4,5.5,8.5,'arch')
        fw(s,eS(-27,vv-1.4,vv+1.4),.5,1.3,5.5,8.5,'arch'); fw(s,wS(27,vv-1.4,vv+1.4),.5,1.3,5.5,8.5,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 30.5m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
