#!/usr/bin/env python3
"""Manning, Levi H., House (79000421), 9 Paseo Redondo, Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Stuccoed brick on rock foundation, rectangular 10-room main house + utility wing joined by arched loggia around central patio, flat roof low parapet, three towers (large round 1-story center south facade forming porch, two smaller 2-story NE towers with denticulated cornices), east porch, porches with pillars/arches, arched tower windows, other windows heavy flat lintels/lug sills with grilled transom strips.
MATCH: point-in merged 'El Rio Community Health Centers' 3317m2 — historic house incorporated with Elks/additions; shrunk to main house+utility patio core, identity_held. Score 90.0, dist 0.0m, area 3317.5m2, GERS 2ddbdb5c-4efe-4618-8ebe-c2154689c1e1 v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg, front +v, modelled 36.9x44.5m (shrink 0.52/0.52 of footprint bbox) centred offset (10.33,2.56).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79000421"; NAME="Manning, Levi H., House"; GERS="2ddbdb5c-4efe-4618-8ebe-c2154689c1e1"
ANG=180; EAVE=6.8; TOTAL=9.0; W=36.9; D=44.5; CU=10.33; CV=2.56
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"  # roof mat = rock foundation tone; accent dark glass only; flat slabs pale trim
ANCHOR=(-110.9788779,32.22334633)
FOOTPRINTS=[{'gersId': '2ddbdb5c-4efe-4618-8ebe-c2154689c1e1', 'version': 2, 'outline': [[-110.9793121, 32.2233484], [-110.9793644, 32.2233348], [-110.9793084, 32.2231434], [-110.979225, 32.2231612], [-110.9791847, 32.2230194], [-110.9788777, 32.2230852], [-110.978871, 32.2230648], [-110.9788911, 32.2230591], [-110.978867, 32.2229797], [-110.9788039, 32.2229922], [-110.9787785, 32.2229774], [-110.9787518, 32.222972], [-110.9787315, 32.2229752], [-110.9787208, 32.2229831], [-110.9787087, 32.2229979], [-110.9787034, 32.2230115], [-110.978647, 32.223024], [-110.9787295, 32.2232964], [-110.9787198, 32.2232999], [-110.9787111, 32.2233081], [-110.9787079, 32.2233187], [-110.9787099, 32.2233275], [-110.978716, 32.2233352], [-110.9787217, 32.2233388], [-110.9787313, 32.2233416], [-110.9786378, 32.2235904], [-110.9786217, 32.2235949], [-110.9786108, 32.2236037], [-110.9786122, 32.2236196], [-110.9786229, 32.2236275], [-110.978639, 32.2236287], [-110.9786497, 32.2236253], [-110.9786591, 32.2236162], [-110.9787825, 32.2236457], [-110.9787612, 32.2237129], [-110.9788589, 32.2237376], [-110.9788712, 32.2237016], [-110.9790494, 32.2237467], [-110.9790737, 32.2236618], [-110.9789716, 32.2236343], [-110.9790388, 32.2234417], [-110.9789181, 32.2234134], [-110.9789354, 32.223362], [-110.9790386, 32.2233416], [-110.9790561, 32.2233995], [-110.9792236, 32.2233654], [-110.9792451, 32.2234381], [-110.9793336, 32.2234176], [-110.9793121, 32.2233484]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000031000000ef84a80cadbe5bc095ce2cae961c4040773705e8adbe5bc08407173c961c4040adac23fdacbe5bc0bca882f68f1c40403d9b559fabbe5bc039ded38b901c404097cf4df6aabe5bc0d0af52e68b1c40402812a7eea5be5bc05e1c4b0e8e1c40402e008dd2a5be5bc0c4712a638d1c40401c36db26a6be5bc0a0c959338d1c40408d08c6c1a5be5bc001964b998a1c4040a0ec1cb9a4be5bc0ad2127028b1c4040cae1934ea4be5bc0a15f00868a1c4040acf996dea3be5bc03cf6b3588a1c404029047289a3be5bc0d7e88b738a1c40408ffa905ca3be5bc0c507d1b58a1c4040e2b3d029a3be5bc0d1c9f7318b1c4040fade9513a3be5bc0e2900da48b1c404006d50627a2be5bc08f1ce90c8c1c404059880e81a3be5bc043a8f7f9941c4040a63c5f58a3be5bc09cd95317951c4040dcaee133a3be5bc048371d5c951c40408fb57526a3be5bc0e98a08b5951c40405f31d92ea3be5bc01366dafe951c40409b046f48a3be5bc0d705723f961c4040ac585760a3be5bc0c5f6a45d961c404095449b88a3be5bc00ceb2175961c404048687000a2be5bc08bd9379c9e1c4040fb29e9bca1be5bc0b586f7c19e1c4040cb60318fa1be5bc0de61c90b9f1c4040dd9d1095a1be5bc04f5f2a919f1c404078a7f1c1a1be5bc03d7e6fd39f1c4040c5e57805a2be5bc0377980dd9f1c404060ef5932a2be5bc07307fbc09f1c4040b31bc759a2be5bc08beda4749f1c40406ad95a5fa4be5bc00db21b6ca01c4040ff250406a4be5bc0bf98d29fa21c404082b9cc9fa5be5bc05971056fa31c4040c3bf63d3a5be5bc00c080841a21c4040c78ad0bea8be5bc0418b5bbba31c4040eb77bc24a9be5bc0a82e2af3a01c40409e6d7f78a7be5bc0c6617a0ca01c4040f7e05a92a8be5bc00508d5bc991c4040993d1a98a6be5bc07c3e6fcf981c404063f9a9e0a6be5bc0a7954220971c404062218491a8be5bc00ceb2175961c4040c19ceadaa8be5bc0ac38d55a981c40402b5e7699abbe5bc06b07c83c971c40402bd1a3f3abbe5bc01717a29e991c4040eff7d566adbe5bc0e7acaaf2981c4040ef84a80cadbe5bc095ce2cae961c4040",-110.9788779,32.22334633)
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
    # Main house (front, +v=south) + utility wing (rear-west) joined by an
    # arched loggia around a central patio; east porch; three towers.
    pw(s,-14,14,6,D2,0,EAVE)                              # main house
    pw(s,-14,-6,-18,-2,0,EAVE-1.2)                        # utility wing
    flat(s,-14,14,6,D2); flat(s,-14,-6,-18,-2,h=EAVE-1.2)
    br(s,-14,14,6,D2,0,0.7,'roof',off=0.09)               # rock foundation
    br(s,-14,14,6,D2,6.45,6.8,'trim',off=0.1)             # low parapet / cornice
    # loggia west side of patio + east porch/loggia + south patio loggia
    s.box(-14,-11,-2,6,3.6,3.85,mat='trim'); arcade(s,eS(-11.3,-1.5,5.5),3.6,narch=3)
    s.box(11,14,-18,6,3.6,3.85,mat='trim'); arcade(s,wS(11.3,-17,5),3.6,narch=5)
    s.box(-6,11,-18,-15,3.6,3.85,mat='trim'); arcade(s,nS(-5,10,-15.3),3.6,narch=4)
    porch(s,14,16.6,7,D2-1,3.9,outer='E')                 # east porch of main house
    # large round 1-story centre-south porch tower
    s.cyl(0,D2+0.6,3.6,0,4.6,mat='wall',seg=16); s.cyl(0,D2+0.6,3.85,4.6,5.05,mat='trim',seg=16)
    fw(s,nS(-1.7,1.7,D2+4.05),.5,1.8,0.1,3.2,'arch')
    # two smaller 2-story NE towers as an adjacent pair at the rear-east
    for uu in (7.5,13.0):
        pw(s,uu-2.5,uu+2.5,-21.5,-16.5,0,8.2)
        flat(s,uu-2.5,uu+2.5,-21.5,-16.5,h=8.2)
        br(s,uu-2.5,uu+2.5,-21.5,-16.5,7.65,8.2,'trim',off=0.13)  # denticulated cornice
        fw(s,sS(uu-1,uu+1,-21.5),.5,1.15,4.6,7.0,'arch')
        fw(s,sS(uu-1,uu+1,-21.5),.5,1.15,1.1,3.4,'arch')
    # main-house openings on modelled walls (front clear of round tower)
    for uu in (-11,-7.5,-4.2,4.2,7.5,11):
        fw(s,nS(uu-0.85,uu+0.85,D2),.5,1.25,1.1,3.4); fw(s,nS(uu-0.85,uu+0.85,D2),.5,1.25,4.2,6.2)
    for vv in (9.5,14,18.5):
        fw(s,wS(-14,vv-1.5,vv+1.5),.5,1.2,1.1,3.3); fw(s,wS(-14,vv-1.5,vv+1.5),.5,1.2,4.2,6.1)
        fw(s,eS(14,vv-1.5,vv+1.5),.5,1.2,4.2,6.1)
    for uu in (-9,-4.5,0,4.5,9):                          # patio face of main house
        fw(s,sS(uu-0.85,uu+0.85,6),.5,1.25,1.1,3.4); fw(s,sS(uu-0.85,uu+0.85,6),.5,1.25,4.2,6.2)
    for vv in (-14.5,-9.5,-4.5):                          # utility wing, patio + outer
        fw(s,eS(-6,vv-1.4,vv+1.4),.5,1.1,1.0,3.1); fw(s,wS(-14,vv-1.4,vv+1.4),.5,1.1,1.0,3.1)
    fw(s,sS(-11.5,-8.5,-18),.5,1.2,0,2.7,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.0m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
