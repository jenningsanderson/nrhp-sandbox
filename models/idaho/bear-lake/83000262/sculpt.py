#!/usr/bin/env python3
"""Grimmett, John, Jr., House and Outbuildings (83000262), 135 W. 2nd, North, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-27). "one-and-a-half story Queen Anne cottage with a steeply hipped main block and a large gabled ell emerging at right front"; shed porch at intersection, shiplap below, square shingle flared half-story, patterned shingle gable, turned porch posts, small gabled dormer with blind arched screen above porch, transomed entry; log barn/granary outbuildings also nominated. Photo view from north.
MATCH: Point-in chosen outline 9.1x8.0m area72.2m2 score90 dist0; compact cottage plan fits, larger 15.0x8.3m candidate 2.5m west rejected as neighbouring/outbuilding mass not containing NRHP point. House modelled; barn/granary outside chosen outline.
Anchor = footprint ring vertex-mean (-111.40463, 42.230867), never NRHP point. Frame u at 0 deg from east, v 90 deg CCW.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="83000262"; NAME='Grimmett, John, Jr., House and Outbuildings'; GERS="0363d4ac-dd33-4437-87ea-bfe0727409ce"
ANG=0; EAVE=3.6; TOTAL=6.9
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-111.40463,42.230867)
FOOTPRINTS=[{'gersId': '0363d4ac-dd33-4437-87ea-bfe0727409ce', 'version': 2, 'outline': [[-111.404575, 42.230831], [-111.404575, 42.230903], [-111.404685, 42.230903], [-111.404685, 42.230831], [-111.404575, 42.230831]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000de718a8ee4d95bc095f3c5de8b1d4540de718a8ee4d95bc02ec6c03a8e1d4540a20bea5be6d95bc02ec6c03a8e1d4540a20bea5be6d95bc095f3c5de8b1d4540de718a8ee4d95bc095f3c5de8b1d4540",-111.40463,42.230867)
T,_th=uv_transform(ANG)
def _seg(s,p,q,h0,h1,mat,off=0.0):
    n=max(1,int(math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.2)))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        s.seg(a,b,h0,h1,mat,off)
def W(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    if "N" in sides: _seg(s,(u0,v1),(u1,v1),h0,h1,mat)
    if "S" in sides: _seg(s,(u1,v0),(u0,v0),h0,h1,mat)
    if "E" in sides: _seg(s,(u1,v0),(u1,v1),h0,h1,mat)
    if "W" in sides: _seg(s,(u0,v1),(u0,v0),h0,h1,mat)
def Bnd(s,u0,u1,v0,v1,h0,h1,mat="trim",off=0.06):
    for p,q in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]: _seg(s,p,q,h0,h1,mat,off)
def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx; o=0.07
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3): op(s,u,v,w,h0,h1,nx,ny,mat="roof",lintel=True)
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    nu=max(1,int(math.ceil((u1-u0)/1.2))); nv=max(1,int(math.ceil((v1-v0)/1.2)))
    for i in range(nu):
        for j in range(nv):
            a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu; c=v0+(v1-v0)*j/nv; d=v0+(v1-v0)*(j+1)/nv
            s.B.g.quad(mat,P(s.T(a,c),h),P(s.T(b,c),h),P(s.T(b,d),h),P(s.T(a,d),h),normal=[0,1,0])
def boxseg(s,u0,u1,v0,v1,h0,h1,mat="trim"):
    n=max(1,int(math.ceil(max(u1-u0,v1-v0)/1.2)))
    for i in range(n):
        if (u1-u0)>=(v1-v0): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h0,h1,mat=mat)
        else: s.box(u0,u1,v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n,h0,h1,mat=mat)
def plinth(s,h=0.4):
    fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    for i in range(len(fp)): _seg(s,fp[i],fp[(i+1)%len(fp)],0,h,"trim")
    cu=sum(p[0] for p in fp)/len(fp); cv=sum(p[1] for p in fp)/len(fp)
    for i in range(len(fp)):
        p,q=fp[i],fp[(i+1)%len(fp)]; n=max(1,int(math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.2)))
        for j in range(n):
            a=(p[0]+(q[0]-p[0])*j/n,p[1]+(q[1]-p[1])*j/n); b=(p[0]+(q[0]-p[0])*(j+1)/n,p[1]+(q[1]-p[1])*(j+1)/n)
            s.B.g.triangle("trim",P(s.T(cu,cv),h),P(s.T(*a),h),P(s.T(*b),h))
def _tri(s,p,q,apex,mat):
    n=max(1,int(math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.2)))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        s.B.g.triangle(mat,P(s.T(*a),p[2]),P(s.T(*b),q[2]),P(s.T(apex[0],apex[1]),apex[2]))
def G(s,u0,u1,v0,v1,eave,ridge,axis="u",gmat="wall",over=0.35):
    if axis=="u":
        vm=(v0+v1)/2; n=max(1,int(math.ceil((u1-u0+2*over)/1.2)))
        for i in range(n):
            a=u0-over+(u1-u0+2*over)*i/n; b=u0-over+(u1-u0+2*over)*(i+1)/n
            s.B.roof_quad("roof",(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
            s.B.roof_quad("roof",(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
        _tri(s,(u0,v0,eave),(u0,v1,eave),(u0,vm,ridge),gmat); _tri(s,(u1,v1,eave),(u1,v0,eave),(u1,vm,ridge),gmat)
    else:
        um=(u0+u1)/2; n=max(1,int(math.ceil((v1-v0+2*over)/1.2)))
        for i in range(n):
            a=v0-over+(v1-v0+2*over)*i/n; b=v0-over+(v1-v0+2*over)*(i+1)/n
            s.B.roof_quad("roof",(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
            s.B.roof_quad("roof",(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
        _tri(s,(u0,v0,eave),(u1,v0,eave),(um,v0,ridge),gmat); _tri(s,(u1,v1,eave),(u0,v1,eave),(um,v1,ridge),gmat)
def H(s,u0,u1,v0,v1,eave,ridge,inset,over=0.35):
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(1,int(math.ceil((u1-u0)/1.2)))
        for i in range(n):
            x0=u0+(u1-u0)*i/n; x1=u0+(u1-u0)*(i+1)/n
            ra=a+(b-a)*i/n; rb=a+(b-a)*(i+1)/n
            s.B.roof_quad("roof",(s.T(x0-over if i==0 else x0,v0-over),eave),(s.T(x1+over if i==n-1 else x1,v0-over),eave),(s.T(rb,vm),ridge),(s.T(ra,vm),ridge))
            s.B.roof_quad("roof",(s.T(x1+over if i==n-1 else x1,v1+over),eave),(s.T(x0-over if i==0 else x0,v1+over),eave),(s.T(ra,vm),ridge),(s.T(rb,vm),ridge))
        _tri(s,(u1+over,v0-over,eave),(u1+over,v1+over,eave),(b,vm,ridge),"roof")
        _tri(s,(u0-over,v1+over,eave),(u0-over,v0-over,eave),(a,vm,ridge),"roof")
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset; n=max(1,int(math.ceil((v1-v0)/1.2)))
        for i in range(n):
            y0=v0+(v1-v0)*i/n; y1=v0+(v1-v0)*(i+1)/n
            ra=a+(b-a)*i/n; rb=a+(b-a)*(i+1)/n
            s.B.roof_quad("roof",(s.T(u1+over,y0-over if i==0 else y0),eave),(s.T(u1+over,y1+over if i==n-1 else y1),eave),(s.T(um,rb),ridge),(s.T(um,ra),ridge))
            s.B.roof_quad("roof",(s.T(u0-over,y1+over if i==n-1 else y1),eave),(s.T(u0-over,y0-over if i==0 else y0),eave),(s.T(um,ra),ridge),(s.T(um,rb),ridge))
        _tri(s,(u0-over,v1+over,eave),(u1+over,v1+over,eave),(um,b,ridge),"roof")
        _tri(s,(u1+over,v0-over,eave),(u0-over,v0-over,eave),(um,a,ridge),"roof")
def SH(s,u0,u1,v0,v1,h0,h1,over=0.3):
    n=max(1,int(math.ceil((u1-u0)/1.2)))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.B.roof_quad("roof",(s.T(a-over if i==0 else a,v0-over),h0),(s.T(b+over if i==n-1 else b,v0-over),h0),(s.T(b+over if i==n-1 else b,v1+over),h1),(s.T(a-over if i==0 else a,v1+over),h1))
def SHU(s,u0,u1,v0,v1,h0,h1,over=0.3):
    n=max(1,int(math.ceil((v1-v0)/1.2)))
    for i in range(n):
        a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
        s.B.roof_quad("roof",(s.T(u0-over,b+over if i==n-1 else b),h0),(s.T(u0-over,a-over if i==0 else a),h0),(s.T(u1+over,a-over if i==0 else a),h1),(s.T(u1+over,b+over if i==n-1 else b),h1))
def col(s,u,v,h0,h1,w=0.24,mat="trim"): s.box(u-w/2,u+w/2,v-w/2,v+w/2,h0,h1,mat=mat)
def chim(s,u,v,h0,h1,w=0.7,mat="roof"):
    boxseg(s,u-w/2,u+w/2,v-w/2,v+w/2,h0,h1,mat=mat); s.box(u-w/2-0.09,u+w/2+0.09,v-w/2-0.09,v+w/2+0.09,h1-0.15,h1,mat="trim")
def rail(s,p,q,h0,h1):
    n=max(2,int(math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/0.35)))
    for i in range(n+1):
        u=p[0]+(q[0]-p[0])*i/n; v=p[1]+(q[1]-p[1])*i/n; col(s,u,v,h0,h1,0.07)
    # top rail as segmented boxes along the line
    m=max(1,int(math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.2)))
    for i in range(m):
        a=(p[0]+(q[0]-p[0])*i/m,p[1]+(q[1]-p[1])*i/m); b=(p[0]+(q[0]-p[0])*(i+1)/m,p[1]+(q[1]-p[1])*(i+1)/m)
        _seg(s,a,b,h1-0.09,h1,"trim",0.05); _seg(s,b,a,h1-0.09,h1,"trim",0.05)
def dorm(s,u,v,face,base,w=1.6,h=1.4,depth=1.6):
    if face=="S":
        W(s,u-w/2,u+w/2,v,v+depth,base,base+h,sides="EWS"); G(s,u-w/2,u+w/2,v,v+depth,base+h,base+h+w*0.5,axis="v",over=0.15)
    elif face=="N":
        W(s,u-w/2,u+w/2,v-depth,v,base,base+h,sides="EWN"); G(s,u-w/2,u+w/2,v-depth,v,base+h,base+h+w*0.5,axis="v",over=0.15)
    elif face=="E":
        W(s,u-depth,u,v-w/2,v+w/2,base,base+h,sides="NSE"); G(s,u-depth,u,v-w/2,v+w/2,base+h,base+h+w*0.5,axis="u",over=0.15)
    else:
        W(s,u,u+depth,v-w/2,v+w/2,base,base+h,sides="NSW"); G(s,u,u+depth,v-w/2,v+w/2,base+h,base+h+w*0.5,axis="u",over=0.15)
def bay(s,pts,h0,h1,mat="wall"):
    for i in range(len(pts)-1): _seg(s,pts[i],pts[i+1],h0,h1,mat)
def steps(s,u,v,nx,ny,w=1.6,top=0.6):
    for i in range(3):
        hh=top*(3-i)/3; off=0.25+i*0.32
        cu,cv=u+nx*off,v+ny*off
        if nx: s.box(cu-0.17,cu+0.17,cv-w/2,cv+w/2,0,hh,mat="trim")
        else: s.box(cu-w/2,cu+w/2,cv-0.17,cv+0.17,0,hh,mat="trim")
def massing(s):
    plinth(s,0.35)
    W(s,-4.3,1.2,-3.8,2.0,0,3.4); H(s,-4.3,1.2,-3.8,2.0,3.4,6.2,2.2)
    W(s,-4.3,-0.7,0.6,3.9,0,3.6,mat='trim'); G(s,-4.3,-0.7,0.6,3.9,3.6,6.4,axis='v',gmat='trim')
    W(s,1.2,4.3,-2.5,1.5,0,2.9); SH(s,1.2,4.3,-2.5,1.5,3.3,2.8)
    boxseg(s,-0.5,4.3,2.0,3.9,0,0.35,mat='trim'); SH(s,-0.5,4.3,2.0,3.9,3.15,2.65)
    dorm(s,1.4,2.6,'N',3.0,w=1.1,h=1.0,depth=1.2)
def openings(s):
    op(s,-2.5,3.9,1.0,4.1,5.5,0,1); op(s,-2.5,3.9,1.4,1.0,2.6,0,1); op(s,-4.3,2.2,0.9,1.1,2.5,-1,0)
    door(s,0.6,2.0,1.0,0,1,h0=0.35,h1=2.55); op(s,2.6,2.0,1.0,1.1,2.5,0,1); op(s,4.3,-0.5,1.0,1.1,2.4,1,0)
    op(s,-1.5,-3.8,1.0,1.1,2.5,0,-1); op(s,1.4,3.9,0.7,3.25,3.85,0,1,mat='trim',lintel=False)
def details(s):
    for u in (-0.3,1.4,3.1,4.1): col(s,u,3.7,0.35,2.65,0.16)
    rail(s,(-0.4,3.75),(1.2,3.75),0.35,1.15); Bnd(s,-4.3,-0.7,0.6,3.9,3.35,3.6)
    chim(s,0.2,-1.5,4.5,6.9,0.65); steps(s,0.6,3.9,0,1)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
