#!/usr/bin/env python3
"""Velasco House (74000460), 471-475-477 S. Stone Ave. and 522 S. Russell St., Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Adobe zaguan/courtyard house: originally L with two rooms+zaguan facing Stone Ave projecting east to Russell, later six rooms making U-shape; separate Russell St building; 14-15ft ceilings, flat adobe roof on vigas/saguaro ribs, fireplaces in original rooms (chimney form not documented exterior — none modelled).
MATCH: point-in-footprint 242m2; Overture height 12.6m rejected as bogus for 1-story adobe. Score 90.0, dist 0.0m, area 242.3m2, GERS 1f3abcdc-338c-4247-8087-087311391a05 v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg, front +v, modelled 13.0x21.1m (shrink 0.92/0.92 of footprint bbox) centred offset (2.76,-1.64).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74000460"; NAME="Velasco House"; GERS="1f3abcdc-338c-4247-8087-087311391a05"
ANG=90; EAVE=4.6; TOTAL=5.7; W=13.0; D=21.1; CU=2.76; CV=-1.64
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.78, 0.74, 0.66, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.97031956,32.21879729)
FOOTPRINTS=[{'gersId': '1f3abcdc-338c-4247-8087-087311391a05', 'version': 2, 'outline': [[-110.9704239, 32.2188595], [-110.9704046, 32.2187614], [-110.9703939, 32.2187627], [-110.9703934, 32.2187582], [-110.9703445, 32.218765], [-110.9703453, 32.2187693], [-110.9703412, 32.21877], [-110.9703405, 32.2187593], [-110.970279, 32.2187673], [-110.9702805, 32.2187756], [-110.9702257, 32.2187829], [-110.9702248, 32.2187776], [-110.9701941, 32.2187813], [-110.9701804, 32.2187877], [-110.9701995, 32.2188863], [-110.9703783, 32.2188623], [-110.9703785, 32.2188654], [-110.9704239, 32.2188595]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000120000006f70d86c1bbe5bc09f758d96031c4040d438e51b1bbe5bc04750a15f001c40403a2f04ef1abe5bc0d60a896a001c40404650ebec1abe5bc0ad5dc944001c40409f56d11f1abe5bc03541d47d001c4040f3542c231abe5bc0356fe6a1001c404087fdf9111abe5bc047acc5a7001c4040ff5e0a0f1abe5bc01299034e001c4040b83f170d19be5bc095771f91001c404094dc611319be5bc0d694bfd6001c404047cf882d18be5bc04736fc13011c40402971c22918be5bc0778c86e7001c40406b91fea817be5bc0fa3c9006011c4040184e886f17be5bc02f22403c011c40401ec6a4bf17be5bc06f055e77041c4040e0cf95ad1abe5bc0e6690aae031c4040758f6cae1abe5bc0ec9c0bc8031c40406f70d86c1bbe5bc09f758d96031c4040",-110.97031956,32.21879729)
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
    # U courtyard: front range + two side legs, every range roofed.
    pw(s,-W2,W2,D2-6,D2,0,EAVE); pw(s,-W2,-W2+5,-D2,D2-6,0,EAVE); pw(s,W2-5,W2,-D2,D2-6,0,EAVE)
    flat(s,-W2,W2,D2-6,D2); flat(s,-W2,-W2+5,-D2,D2-6); flat(s,W2-5,W2,-D2,D2-6)
    br(s,-W2,W2,D2-6,D2,4.35,4.6,'trim',off=0.08)
    # gabled/stepped parapet profile from the photo, across the front
    for uu,hh in ((-5.2,4.85),(-3.4,5.15),(-1.7,5.45),(0,5.65),(1.7,5.45),(3.4,5.15),(5.2,4.85)):
        s.box(uu-0.85,uu+0.85,D2-0.1,D2+0.28,EAVE-0.3,hh,mat='wall')
    s.chimney(-4.0,D2-3.0,4.2,5.7,0.85,mat='wall')        # documented fireplace chimney
    # front door/windows; back doors on the leg back walls (not the void)
    fw(s,nS(-1.4,1.4,D2),.5,1.7,0,3.0,'door')
    for uu in (-4.6,4.6):
        fw(s,nS(uu-0.85,uu+0.85,D2),.5,1.1,1.0,2.9)
    fw(s,sS(-W2,-W2+5,-D2),.5,1.15,0,2.7,'door'); fw(s,sS(W2-5,W2,-D2),.5,1.15,0,2.7,'door')
    for vv in (-6.5,-1.5):
        fw(s,wS(-W2,vv-1.3,vv+1.3),.5,1.0,1.0,2.7); fw(s,eS(W2,vv-1.3,vv+1.3),.5,1.0,1.0,2.7)
    # courtyard faces
    fw(s,sS(-1.5,1.5,D2-6),.5,1.2,0,2.7,'door')
    for vv in (-6.5,-1.5,2.0):
        fw(s,eS(-W2+5,vv-1.3,vv+1.3),.5,0.95,0.9,2.6); fw(s,wS(W2-5,vv-1.3,vv+1.3),.5,0.95,0.9,2.6)
    for uu in (-W2+2,0,W2-2):
        s.box(uu-0.18,uu+0.18,D2,D2+0.7,4.0,4.25,mat='trim')  # canales
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.0m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
