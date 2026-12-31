#!/usr/bin/env python3
"""Old Library Building (79000422), University of Arizona campus, Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Original 3-story E-shaped building 110x195ft, modified Renaissance, steel frame, English-bond red rug-faced brick, terra-cotta trim, large arched wood windows S/W/E, south entry three arched doorways with receding voussoirs, broad tiled walkway. Later additions not modelled.
MATCH: point-in 'Arizona State Museum' — Old Library is now museum building; merged footprint (3767m2) shrunk to 110x195ft E-plan, offset to south historic block, identity_held. Score 90.0, dist 0.0m, area 3767.5m2, GERS 4ab4b25d-63f0-4f6b-90db-78f16bc75571 v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg, front +v, modelled 59.9x35.5m (shrink 0.68/0.6 of footprint bbox) centred offset (0.7,11.36).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79000422"; NAME="Old Library Building"; GERS="4ab4b25d-63f0-4f6b-90db-78f16bc75571"
ANG=180; EAVE=12.5; TOTAL=14.2; W=59.9; D=35.5; CU=0.7; CV=11.36
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.48, 0.36, 0.30, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"  # roof = low hipped roof tone per photos; accent dark glass only
ANCHOR=(-110.95575196,32.23254205)
FOOTPRINTS=[{'gersId': '4ab4b25d-63f0-4f6b-90db-78f16bc75571', 'version': 2, 'outline': [[-110.955919, 32.2327881], [-110.9562273, 32.2327873], [-110.9562268, 32.2326351], [-110.956211, 32.2326352], [-110.9560704, 32.2326355], [-110.9560702, 32.2325762], [-110.956098, 32.2325762], [-110.9560968, 32.2322532], [-110.9559502, 32.2322536], [-110.9559502, 32.2322676], [-110.955756, 32.2322681], [-110.9555885, 32.2322685], [-110.9555884, 32.2322542], [-110.9554443, 32.2322545], [-110.9554446, 32.2323314], [-110.9554449, 32.2324231], [-110.9554451, 32.2324719], [-110.9552915, 32.2324722], [-110.9552916, 32.2325187], [-110.9552922, 32.2326893], [-110.9554335, 32.2326889], [-110.9556362, 32.2326884], [-110.9556362, 32.2327035], [-110.9556484, 32.2327035], [-110.9556485, 32.2327288], [-110.9558629, 32.2327282], [-110.9558631, 32.2327882], [-110.955919, 32.2327881]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001c00000000a8e2c62dbd5bc0f1321e00cc1d4040b642fdd332bd5bc04a3668f9cb1d4040c263e4d132bd5bc06b33a9fcc61d4040d4449f8f32bd5bc0fff27ffdc61d40401d2be74130bd5bc0be310400c71d4040886b104130bd5bc0fa69920ec51d40405871aab530bd5bc0fa69920ec51d4040dbf3a1b030bd5bc018320d79ba1d4040b366bf492ebd5bc06b30687cba1d4040b366bf492ebd5bc0d0f5d8f1ba1d40402bbd361b2bbd5bc0b8b30af6ba1d4040c2fbaa5c28bd5bc00cb265f9ba1d4040f79b3f5c28bd5bc0e8ad7081ba1d40409369d9ff25bd5bc0a7ecf483ba1d4040f3881b0126bd5bc0bd6a0a09bd1d404052a85d0226bd5bc0dfaa460ac01d4040e767340326bd5bc097dea3a3c11d404065a9f57e23bd5bc0551d28a6c11d40402f09617f23bd5bc0ae1a3a2cc31d4040ee47e58123bd5bc087d052c3c81d40402e008dd225bd5bc034d2f7bfc81d4040eb77bc2429bd5bc04c14c6bbc81d4040eb77bc2429bd5bc01615713ac91d4040621ee85729bd5bc01615713ac91d40402c7e535829bd5bc02d6bac0eca1d40406cbd95db2cbd5bc0b0eda309ca1d4040017d6cdc2cbd5bc086f2f400cc1d404000a8e2c62dbd5bc0f1321e00cc1d4040",-110.95575196,32.23254205)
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
    # E plan: front spine + three legs, low hipped roof with wide eaves
    # over every range (photos), terra-cotta bands on spine and legs.
    pw(s,-W2,W2,D2-10,D2,0,EAVE)
    for (u0,u1) in ((-W2,-W2+11),(-5.5,5.5),(W2-11,W2)):
        pw(s,u0,u1,-D2,D2-10,0,EAVE)
        s.roof_hip(u0,u1,-D2,D2-10,EAVE,TOTAL,5.0,over=0.65)   # hipped leg roof
        br(s,u0,u1,-D2,D2-10,11.7,12.5,'trim',off=0.15)
        br(s,u0,u1,-D2,D2-10,5.7,6.05,'trim',off=0.1)
    s.roof_hip(-W2,W2,D2-10,D2,EAVE,TOTAL,5.0,over=0.65)       # hipped spine roof
    br(s,-W2,W2,D2-10,D2,11.7,12.5,'trim',off=0.16)
    br(s,-W2,W2,D2-10,D2,5.7,6.05,'trim',off=0.1)
    # south entry: three arched doorways, broad steps
    for uu in (-3.6,0,3.6):
        fw(s,nS(uu-1.25,uu+1.25,D2),.5,1.9,0,4.5,'arch')
    s.steps(nS(-4,4,D2),.5,w=8,top=0.7,n=3)
    for uu in (-25,-19,-13,-8,8,13,19,25):
        fw(s,nS(uu-1.1,uu+1.1,D2),.5,1.7,1.4,5.2,'arch'); fw(s,nS(uu-1.1,uu+1.1,D2),.5,1.7,6.4,10.8,'arch')
    # leg outer + inner + rear-end arched windows (rear not blank)
    for vv in (-13,-6,1):
        fw(s,wS(-W2,vv-1.8,vv+1.8),.5,1.6,1.4,5.2,'arch'); fw(s,wS(-W2,vv-1.8,vv+1.8),.5,1.6,6.4,10.8,'arch')
        fw(s,eS(W2,vv-1.8,vv+1.8),.5,1.6,1.4,5.2,'arch'); fw(s,eS(W2,vv-1.8,vv+1.8),.5,1.6,6.4,10.8,'arch')
        for uu in (-W2+11,-5.5,5.5,W2-11):
            seg=eS(uu,vv-1.8,vv+1.8) if uu<0 else wS(uu,vv-1.8,vv+1.8)
            fw(s,seg,.5,1.5,1.4,5.2,'arch'); fw(s,seg,.5,1.5,6.4,10.8,'arch')
    for uu in (-24.4,0,24.4):
        fw(s,sS(uu-1.6,uu+1.6,-D2),.5,1.7,1.4,5.2,'arch'); fw(s,sS(uu-1.6,uu+1.6,-D2),.5,1.7,6.4,10.8,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.5m/total 14.2m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
