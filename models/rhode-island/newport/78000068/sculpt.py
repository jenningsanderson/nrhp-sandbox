#!/usr/bin/env python3
"""Lawton--Almy--Hall Farm (78000068), Portsmouth, Newport County, RI.
Evidence: Farmhouse two sections: earliest rear late-17th/early-18th-c. N-S axis, gambrel roof 2.5 storeys, frame, always shingled (composition siding at nomination), no cellar, heavy timbers on rock piles; c.1725 one-storey gable ell sheltering north entrance; c.1800 five-bay two-bay-deep south extension at right angle, 38 ft E-W, one room deep, T shape, gable ridge E-W same height as gambrel ridge; plain facade, protruded window enframements plain cappings, central door simplified pilaster/entablature with transom, 6/6 sash front, older 12/12 and 6/9 sash rear; enlarged central keeping-room chimney shared by both sections.
Match: Chosen top candidate score 61.4 at 8.6 m, area 281 m2, polygon-overlap farm complex; footprint rectangle 19.9x14.3 m is larger than documented T-plan farmhouse (front 38 ft), so documented farmhouse inset modelled only, outbuildings excluded, footprint_problem too-big (one of 9 contributing buildings).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 38 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge-fix round (candidate)."""
import json, math, sys
from pathlib import Path
REF="78000068"; NAME='Lawton--Almy--Hall Farm'; GERS="773e0547-d0b6-4de8-9b0e-23b3bba5a21c"
ANG=38; EAVE=5.8; TOTAL=9.0
WALL=[0.60,0.54,0.46]; ROOF=[0.38,0.35,0.32]; ACCENT=[0.52,0.30,0.24]; TRIM=[0.94,0.92,0.86]; TEXTURE="shingle"  # always-shingled; accent brick chimney, roof slot glazing/rock base
ANCHOR=(-71.27455525, 41.55972590)
FOOTPRINTS=[
 {'gersId': '773e0547-d0b6-4de8-9b0e-23b3bba5a21c', 'version': 2, 'outline': [[-71.2746067, 41.5596225], [-71.2744079, 41.5597224], [-71.2745038, 41.5598293], [-71.2747026, 41.5597294], [-71.2746067, 41.5596225]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000005000000cdf0fa2793d151c08acdc7b5a1c74440e61027e68fd151c0586bcdfba4c744402de8627891d151c0d96b8b7ca8c7444013c836ba94d151c00bce8536a5c74440cdf0fa2793d151c08acdc7b5a1c74440",-71.27455525,41.55972590)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.0])

import math as _m
# Stage-5 helpers. Palette slots (explicit colours in header): wall=main
# wall, roof=roof + dark glazing, accent=brick/stone secondary (green
# lantern only at 77000024), trim=light trim/stone/stucco. Openings are
# explicit-direction, proud of the wall plane, thin-framed, with glazing
# bars; mouldings are flat in the wall plane, never pyramids.
def _p(s,u,v,h):
    x,y=s.T(u,v); return [x,h,-y]
def _quad(s,mat,pts):
    n=max(1,int(_m.hypot(pts[1][0]-pts[0][0],pts[1][1]-pts[0][1],pts[1][2]-pts[0][2])/1.4))
    m=max(1,int(_m.hypot(pts[3][0]-pts[0][0],pts[3][1]-pts[0][1],pts[3][2]-pts[0][2])/1.4))
    def L(a,b,f): return tuple(a[k]+(b[k]-a[k])*f for k in range(3))
    for i in range(n):
        for j in range(m):
            a=L(L(pts[0],pts[1],i/n),L(pts[3],pts[2],i/n),j/m)
            b=L(L(pts[0],pts[1],(i+1)/n),L(pts[3],pts[2],(i+1)/n),j/m)
            c=L(L(pts[0],pts[1],(i+1)/n),L(pts[3],pts[2],(i+1)/n),(j+1)/m)
            d=L(L(pts[0],pts[1],i/n),L(pts[3],pts[2],i/n),(j+1)/m)
            s.B.g.quad(mat,*[_p(s,*r) for r in (a,b,c,d)],u=2,v=1)
def _tri(s,mat,pts):
    s.B.g.triangle(mat,*[_p(s,*r) for r in pts])
def _profile(s,axis,stations,mat="roof",cap="wall",cap_idx=(0,-1)):
    def pt(along,cross,h): return (along,cross,h) if axis=="u" else (cross,along,h)
    for (a0,p0),(a1,p1) in zip(stations,stations[1:]):
        for j in range(len(p0)-1):
            _quad(s,mat,[pt(a0,*p0[j]),pt(a1,*p1[j]),pt(a1,*p1[j+1]),pt(a0,*p0[j+1])])
    if cap:
        for idx in cap_idx:
            a,prof=stations[idx]
            for j in range(1,len(prof)-1):
                _tri(s,cap,[pt(a,*prof[0]),pt(a,*prof[j]),pt(a,*prof[j+1])])
def _strip(s,p,q,normal,w=0.22,mat="trim",proud=0.07):
    d=[q[k]-p[k] for k in range(3)]; L=_m.hypot(*d) or 1; d=[x/L for x in d]
    n=[normal[0],normal[1],0.0]
    perp=[d[1]*n[2]-d[2]*n[1],d[2]*n[0]-d[0]*n[2],d[0]*n[1]-d[1]*n[0]]
    pl=_m.hypot(*perp) or 1; perp=[x/pl*w/2 for x in perp]
    off=[normal[0]*proud,normal[1]*proud,0.0]
    pts=[tuple(p[k]-perp[k]+off[k] for k in range(3)),
         tuple(q[k]-perp[k]+off[k] for k in range(3)),
         tuple(q[k]+perp[k]+off[k] for k in range(3)),
         tuple(p[k]+perp[k]+off[k] for k in range(3))]
    _quad(s,mat,pts)
def _fquad(s,c,dir,w,h0,h1,off,mat):
    t=(-dir[1],dir[0]); cu,cv=c[0]+dir[0]*off,c[1]+dir[1]*off
    pts=[(cu-t[0]*w/2,cv-t[1]*w/2,h0),(cu+t[0]*w/2,cv+t[1]*w/2,h0),
         (cu+t[0]*w/2,cv+t[1]*w/2,h1),(cu-t[0]*w/2,cv-t[1]*w/2,h1)]
    _quad(s,mat,pts)
def _win(s,c,dir,w,h0,h1,cols=2,rows=2,mat="roof",frame=0.08,fmat="trim"):
    if frame: _fquad(s,c,dir,w+2*frame,h0-frame,h1+frame,0.055,fmat)
    _fquad(s,c,dir,w,h0,h1,0.095,mat)
    t=(-dir[1],dir[0])
    for k in range(1,cols):
        f=(k/cols-0.5)*w
        _fquad(s,(c[0]+t[0]*f,c[1]+t[1]*f),dir,0.045,h0,h1,0.125,fmat)
    for k in range(1,rows):
        hh=h0+(h1-h0)*k/rows
        _fquad(s,c,dir,w,hh-0.028,hh+0.028,0.125,fmat)
def _door(s,c,dir,w,h0,h1,mat="roof",double=False,panels=2):
    _fquad(s,c,dir,w+0.16,h0-0.04,h1+0.08,0.055,"trim")
    _fquad(s,c,dir,w,h0,h1,0.095,mat)
    t=(-dir[1],dir[0]); leaves=[-w/4,w/4] if double else [0]
    if double: _fquad(s,c,dir,0.05,h0,h1,0.125,"trim")
    for lf in leaves:
        cc=(c[0]+t[0]*lf,c[1]+t[1]*lf); pw=(w/2-0.18) if double else (w-0.3)
        for i in range(panels):
            ph0=h0+0.22+i*(h1-h0-0.44)/panels; ph1=ph0+(h1-h0-0.44)/panels-0.16
            _fquad(s,cc,dir,pw,ph0,ph1,0.115,"trim")
            _fquad(s,cc,dir,pw-0.05,ph0+0.025,ph1-0.025,0.13,mat)
def _disc(s,c,dir,r,hc,mat="roof"):
    t=(-dir[1],dir[0])
    for rr,off,mm in ((r+0.1,0.06,"trim"),(r,0.1,mat)):
        cu,cv=c[0]+dir[0]*off,c[1]+dir[1]*off; cen=(cu,cv,hc)
        pts=[(cu+t[0]*rr*_m.cos(2*_m.pi*i/16),cv+t[1]*rr*_m.cos(2*_m.pi*i/16),
              hc+rr*_m.sin(2*_m.pi*i/16)) for i in range(16)]
        for i in range(16): _tri(s,mm,[cen,pts[i],pts[(i+1)%16]])
def _eyebrow(s,c,dir,w,h0,h1):
    # flat triangular moulding in the wall plane: trim outer, wall inner
    t=(-dir[1],dir[0])
    for ww,hh0,hh1,off,mm in ((w,h0,h1,0.06,"trim"),(w-0.34,h0+0.1,h1-0.26,0.085,"wall")):
        cu,cv=c[0]+dir[0]*off,c[1]+dir[1]*off
        _tri(s,mm,[(cu-t[0]*ww/2,cv-t[1]*ww/2,hh0),(cu+t[0]*ww/2,cv+t[1]*ww/2,hh0),(cu,cv,hh1)])
def _dormer(s,u,v,face,hb,w=1.2,h=1.5,depth=1.4,mat="wall"):
    if face in "SN":
        sgn=1 if face=="S" else -1; v1=v+sgn*depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),hb,hb+h,mat=mat,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),hb+h,hb+h+w*0.5,axis="v",over=0.14)
        _win(s,(u,v),(0,-sgn),w*0.58,hb+0.28,hb+h-0.18,cols=2,rows=2)
        _strip(s,(u-w/2-0.08,v,hb+h),(u,v,hb+h+w*0.52),(0,-sgn),w=0.16)
        _strip(s,(u+w/2+0.08,v,hb+h),(u,v,hb+h+w*0.52),(0,-sgn),w=0.16)
    else:
        sgn=1 if face=="W" else -1; u1=u+sgn*depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,hb,hb+h,mat=mat,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,hb+h,hb+h+w*0.5,axis="u",over=0.14)
        _win(s,(u,v),(-sgn,0),w*0.58,hb+0.28,hb+h-0.18,cols=2,rows=2)
def _chim(s,u,v,h0,h1,w=0.95,mat="accent"):
    s.chimney(u,v,h0,h1,w=w,mat=mat)
    s.box(u-w/2-0.1,u+w/2+0.1,v-w/2-0.1,v+w/2+0.1,h1-0.62,h1-0.44,mat=mat)
    s.box(u-w/2-0.07,u+w/2+0.07,v-w/2-0.07,v+w/2+0.07,h1-0.3,h1-0.16,mat=mat)
def _dentils(s,p,q,h,n):
    for i in range(n):
        f=(i+0.5)/n; u=p[0]+(q[0]-p[0])*f; v=p[1]+(q[1]-p[1])*f
        s.box(u-0.09,u+0.09,v-0.09,v+0.09,h-0.3,h,mat="trim")

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: windows shortened to sash proportions (front 6/6, rear
    # 12/12 lower and 6/9 upper), plain five-bay rhythm with protruded
    # enframements/plain cappings, true rear gambrel profile, brick
    # enlarged central chimney, low rock-pile base.
    s.walls(-5.8,5.8,-7,-2.4,0,5.8)
    s.roof_gable(-5.8,5.8,-7,-2.4,5.8,9.0,axis="u")
    s.walls(-3.9,3.9,-2.4,6.6,0,4.6)
    prof=[(-4.15,4.55),(-3.0,7.3),(0,9.0),(3.0,7.3),(4.15,4.55)]
    _profile(s,"v",[(-2.4,prof),(6.6,prof)],mat="roof",cap="wall",cap_idx=(1,))
    s.walls(-2.2,2.2,6.6,8.2,0,3.0)
    s.roof_gable(-2.2,2.2,6.6,8.2,3.0,4.4,axis="v")
    def capped(c,dir,w,h0,h1,cols,rows):
        _win(s,c,dir,w,h0,h1,cols=cols,rows=rows,frame=0.11)
        t=(-dir[1],dir[0]); cc=(c[0]+dir[0]*0.1,c[1]+dir[1]*0.1)
        s.box(min(cc[0]-t[0]*(w/2+0.16),cc[0]+t[0]*(w/2+0.16))-0.06,
              max(cc[0]-t[0]*(w/2+0.16),cc[0]+t[0]*(w/2+0.16))+0.06,
              min(cc[1]-t[1]*(w/2+0.16),cc[1]+t[1]*(w/2+0.16))-0.06,
              max(cc[1]-t[1]*(w/2+0.16),cc[1]+t[1]*(w/2+0.16))+0.06,
              h1+0.1,h1+0.24,mat="trim")
    # plain five-bay front, 6/6 sash
    for u in (-4.6,-2.3,0,2.3,4.6):
        capped((u,-7),(0,-1),0.85,4.0,5.32,2,3)
        if u!=0: capped((u,-7),(0,-1),0.85,1.35,2.92,2,3)
    _door(s,(0,-7),(0,-1),1.2,0.3,2.95)
    _win(s,(0,-7),(0,-1),1.05,3.05,3.5,cols=3,rows=1)  # transom
    s.box(-0.88,0.88,-7.3,-6.94,3.56,3.82,mat="trim")  # entablature
    for u in (-0.74,0.74): s.box(u-0.13,u+0.13,-7.24,-6.96,0.3,3.56,mat="trim")
    s.steps(((-5.8,-7),(5.8,-7)),0.5,w=2.2,top=0.4,n=3)
    for v in (-5.8,-3.6):
        capped((5.8,v),(1,0),0.82,1.35,2.92,2,3); capped((5.8,v),(1,0),0.82,4.0,5.32,2,3)
        capped((-5.8,v),(-1,0),0.82,1.35,2.92,2,3); capped((-5.8,v),(-1,0),0.82,4.0,5.32,2,3)
    # rear section: 12/12 lower, 6/9 upper
    for v in (0,2.6,5.2):
        capped((3.9,v),(1,0),0.82,1.3,2.88,3,4); capped((3.9,v),(1,0),0.78,3.45,4.5,2,3)
        capped((-3.9,v),(-1,0),0.82,1.3,2.88,3,4); capped((-3.9,v),(-1,0),0.78,3.45,4.5,2,3)
    _door(s,(0,8.2),(0,1),1.05,0.3,2.65)
    _win(s,(0,6.6),(0,1),0.7,5.6,6.9,cols=2,rows=2)
    _chim(s,0,-2.2,7.4,10.3,w=1.25)
    # low rock-pile / no-cellar base
    s.band(-5.8,5.8,-7,-2.4,0,0.5,mat="roof",off=0.12)
    s.band(-3.9,3.9,-2.4,6.6,0,0.45,mat="roof",off=0.12)
    for u,v in ((-5.8,-7),(5.8,-7),(-5.8,-2.4),(5.8,-2.4),(-3.9,6.6),(3.9,6.6)):
        s.box(u-0.42,u+0.42,v-0.42,v+0.42,0,0.55,mat="roof")
    s.band(-5.8,5.8,-7,-2.4,5.52,5.82,mat="trim",off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8 m / ridge 9.0 m both sections (documented same ridge height, 2.5 storeys rear).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
