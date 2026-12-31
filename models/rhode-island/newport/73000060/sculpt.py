#!/usr/bin/env python3
"""Tillinghast, John, House (73000060), Newport, Newport County, RI.
Evidence: 1760 timber-framed 2.5-storey house on stone basement, beaded clapboarding, decked hipped roof, two internal chimneys; Colonial Revival triangular-pedimented Corinthian entrance porch with iron railings on south front; 2/2 sash in protruding frames, lower capping cornices; three dormers with heavy triangular pediments in south front; panelled Tuscan corner pilasters, modillion/dentil eaves cornice with frieze band; north-east extension topped by glazed observatory, 2.5-storey rear ell running north, glazed porch on west side. Photos viewed are interiors; exterior from Section 7.
Match: Chosen named candidate score 34.8 at 24.5 m, area 365 m2, name 'John Tillinghast House'; nearer 22 m2 and 18 m2 sheds rejected as too small for the documented 2.5-storey house with rear ell.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -17 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge-fix round (candidate)."""
import json, math, sys
from pathlib import Path
REF="73000060"; NAME='Tillinghast, John, House'; GERS="4b3c1546-8716-441c-8208-73e16bceb5b2"
ANG=-17; EAVE=6.8; TOTAL=10.9
WALL=[0.92,0.88,0.76]; ROOF=[0.34,0.38,0.42]; ACCENT=[0.52,0.30,0.24]; TRIM=[0.97,0.95,0.90]; TEXTURE="clapboard"  # roof slot also dark glazing; accent brick chimneys
ANCHOR=(-71.30962908, 41.48620496)
FOOTPRINTS=[
 {'gersId': '4b3c1546-8716-441c-8208-73e16bceb5b2', 'version': 3, 'outline': [[-71.3096929, 41.4861598], [-71.309706, 41.4861274], [-71.3095129, 41.4860835], [-71.3094225, 41.4863068], [-71.3095538, 41.4863366], [-71.3095861, 41.486257], [-71.3096023, 41.4862168], [-71.3096641, 41.4862309], [-71.3096761, 41.4862011], [-71.3097, 41.4862065], [-71.3097156, 41.4861679], [-71.3097167, 41.4861652], [-71.3096929, 41.4861598]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000d0000006b532b02d2d351c0a1d0fc7b3abe444000581d39d2d351c04258326c39be44402bcc310fcfd351c007d0effb37be444061890794cdd351c045e91c4d3fbe444090d6bdbacfd351c086ec174740be4440f5b23742d0d351c0bd395cab3dbe44400c512a86d0d351c00562235a3cbe4440b38f5f89d1d351c0ffe66ad03cbe44409576b4bbd1d351c0bee36fd63bbe44408fe4f21fd2d351c0234dbc033cbe4440e8436161d2d351c0b86eefbf3abe44409a61fe65d2d351c0063a49a93abe44406b532b02d2d351c0a1d0fc7b3abe4440",-71.30962908,41.48620496)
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
    # Stage-5: observatory/west porch rebuilt as framed glazing at reduced
    # bulk; rear-ell and west walls fenestrated (documented rhythm,
    # inference labelled in README); brick chimneys, porch, pilasters.
    s.walls(-3.6,13.2,-10,1.9,0,6.8)
    s.roof_hip(-3.6,13.2,-10,1.9,6.8,9.8,4.2)
    s.box(-1,10,-7.5,-0.5,9.75,9.95,mat="roof")
    s.walls(1.7,13.2,1.9,15.8,0,6.4)
    s.roof_hip(1.7,13.2,1.9,15.8,6.4,9.0,3.6)
    # west glazed porch: light frame mass, proud glazed panels + mullions
    s.walls(-5.7,-3.6,-6,-1.6,0,3.4,mat="trim")
    s.box(-5.9,-3.4,-6.2,-1.4,3.4,3.65,mat="roof")
    for v in (-5.2,-3.8,-2.4): _win(s,(-5.7,v),(-1,0),1.05,0.7,3.05,cols=2,rows=3)
    _win(s,(-4.65,-6),(0,-1),1.4,0.7,3.05,cols=2,rows=3)
    _win(s,(-4.65,-1.6),(0,1),1.4,0.7,3.05,cols=2,rows=3)
    # NE observatory: reduced, framed glazing on all four faces
    s.walls(9.0,12.3,11.4,15.0,8.0,10.1,mat="trim")
    s.box(8.85,12.45,11.25,15.15,7.9,8.1,mat="trim")
    s.pyramid(10.65,13.2,1.85,2.0,10.1,10.9)
    for u in (9.85,11.45):
        _win(s,(u,11.4),(0,-1),1.15,8.35,9.85,cols=2,rows=2)
        _win(s,(u,15.0),(0,1),1.15,8.35,9.85,cols=2,rows=2)
    for v in (12.45,13.95):
        _win(s,(12.3,v),(1,0),1.15,8.35,9.85,cols=2,rows=2)
        _win(s,(9.0,v),(-1,0),1.15,8.35,9.85,cols=2,rows=2)
    # south front 2/2 sash, documented scale
    for u in (-1,2.2,7.4,10.6):
        _win(s,(u,-10),(0,-1),0.95,1.35,3.35,cols=2,rows=2)
        _win(s,(u,-10),(0,-1),0.95,4.35,6.15,cols=2,rows=2)
        s.box(u-0.62,u+0.62,-10.18,-9.94,3.38,3.54,mat="trim")
    # Corinthian entrance porch: entablature, pediment, 4 columns, rail
    s.box(3.2,6.4,-11.6,-10,3.9,4.22,mat="trim")
    s.pyramid(4.8,-10.8,1.65,0.85,4.22,5.05,mat="trim")
    for u in (3.5,4.35,5.25,6.1): s.column(u,-11.35,0.4,3.9,r=0.15)
    s.rail(((3.35,-11.35),(4.25,-11.35)),0.5,1.3,n=5)
    s.rail(((5.35,-11.35),(6.25,-11.35)),0.5,1.3,n=5)
    _door(s,(4.8,-10),(0,-1),1.4,0.4,3.55,double=True)
    s.steps(((-3.6,-10),(13.2,-10)),(4.8+3.6)/16.8,w=2.4,top=0.4,n=3)
    for u in (0.5,4.8,9.1): _dormer(s,u,-9.15,"S",7.25,w=1.25,h=1.5,depth=1.5)
    # east/west main walls, both floors (west lower clear of porch)
    for v in (-6,-1):
        _win(s,(13.2,v),(1,0),0.95,1.35,3.35); _win(s,(13.2,v),(1,0),0.95,4.35,6.15)
    for v in (-8.3,0.6):
        _win(s,(-3.6,v),(-1,0),0.95,1.35,3.35); _win(s,(-3.6,v),(-1,0),0.95,4.35,6.15)
    # rear ell: east, west (explicit west-facing) and north, regular rhythm
    for v in (5,9,13):
        _win(s,(13.2,v),(1,0),0.95,1.3,3.2); _win(s,(13.2,v),(1,0),0.95,4.1,5.9)
        _win(s,(1.7,v),(-1,0),0.95,1.3,3.2); _win(s,(1.7,v),(-1,0),0.95,4.1,5.9)
    for u in (4.5,7.5,10.5):
        _win(s,(u,15.8),(0,1),0.95,1.3,3.2); _win(s,(u,15.8),(0,1),0.95,4.1,5.9)
    _chim(s,1.5,-4,8.4,11.15,w=1.0); _chim(s,8,-4,8.4,11.15,w=1.0)
    # stone basement (roof-slot grey), cornice + dentils, corner pilasters
    s.band(-3.6,13.2,-10,1.9,0,0.9,mat="roof",off=0.13)
    s.band(1.7,13.2,1.9,15.8,0,0.85,mat="roof",off=0.13)
    s.band(-3.6,13.2,-10,1.9,6.42,6.82,mat="trim",off=0.15)
    s.band(1.7,13.2,1.9,15.8,6.08,6.42,mat="trim",off=0.13)
    _dentils(s,(-3.4,-10.14),(13.0,-10.14),6.42,30)
    _dentils(s,(13.34,-9.8),(13.34,1.7),6.42,21)
    _dentils(s,(-3.74,-9.8),(-3.74,1.7),6.42,21)
    for u,v in ((-3.6,-10),(13.2,-10),(-3.6,1.9),(13.2,15.8),(1.7,15.8)):
        s.box(u-0.2,u+0.2,v-0.2,v+0.2,0.9,6.45,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8 m / total 9.8 m from documented 2.5 storeys on stone basement; Overture height 7.3 m is below hip ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
