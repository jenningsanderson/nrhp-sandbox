#!/usr/bin/env python3
"""Union Church (74000045), Portsmouth, Newport County, RI.
Evidence: 1866 simple rectangular steeple-less clapboarded church, three storeys, gable end to East Main Road; east front central flat-headed plain double door flanked by narrow first-(basement)-storey windows and paired 9/9 windows at second/third levels; unique moulded triangular 'eyebrow' frame above every east window and door, oculus between door head and eyebrow; three tall windows each north/south side with eyebrow treatment; west wall blind; two brick chimneys at west end flanking platform. Photo 1 front/side viewed and matched (caption says western, text east).
Match: Chosen top candidate score 29.5 at 10.5 m, area 753 m2: merged footprint (church southern block plus long northern hall extension). Documented church inset modelled only at southern end (20x13 m in rotated frame); northern merged mass excluded, footprint_problem too-big. Portsmouth Historical Society candidate to south rejected as different building.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -20 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge-fix round (candidate)."""
import json, math, sys
from pathlib import Path
REF="74000045"; NAME='Union Church'; GERS="c1a10982-f1e3-4d94-ac58-65a0e5390f2d"
ANG=-20; EAVE=8.6; TOTAL=11.8
WALL=[0.90,0.89,0.85]; ROOF=[0.30,0.31,0.34]; ACCENT=[0.52,0.30,0.24]; TRIM=[0.99,0.98,0.95]; TEXTURE="clapboard"  # accent brick chimneys; roof slot glazing
ANCHOR=(-71.25570350, 41.55878670)
FOOTPRINTS=[
 {'gersId': 'c1a10982-f1e3-4d94-ac58-65a0e5390f2d', 'version': 2, 'outline': [[-71.2555579, 41.5590132], [-71.2557166, 41.5590591], [-71.2559233, 41.5586593], [-71.2556927, 41.5585925], [-71.2556313, 41.5587112], [-71.2557033, 41.558732], [-71.2556994, 41.5587396], [-71.2555579, 41.5590132]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000800000001af850f5bd051c023049abe8dc74440d68228a95dd051c0fe83a33f8fc7444034f21e0c61d051c09a8ddf2582c74440dc14ea445dd051c03ca583f57fc74440605562435cd051c057f43dd983c74440acbe5f715dd051c0459db98784c74440d62604615dd051c0757d7ac784c7444001af850f5bd051c023049abe8dc74440",-71.25570350,41.55878670)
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
    # Stage-5 (photo 1): eyebrow frames are FLAT triangular mouldings in
    # the wall plane (no pyramids, nothing on the blind west wall);
    # oculus between door head and eyebrow apex; east front corrected to
    # two tall upper windows; brick chimneys at west end flanking platform.
    s.walls(-11,7.5,-19,-6,0,8.6)
    s.roof_gable(-11,7.5,-19,-6,8.6,11.8,axis="u")
    # east front
    _door(s,(7.5,-12.5),(1,0),1.7,0.35,3.0,double=True,panels=2)
    _disc(s,(7.5,-12.5),(1,0),0.32,3.62)
    _eyebrow(s,(7.5,-12.5),(1,0),2.7,3.08,4.75)
    for v in (-16.2,-8.8):
        _win(s,(7.5,v),(1,0),0.62,1.0,2.8,cols=2,rows=3)
        _eyebrow(s,(7.5,v),(1,0),1.15,2.88,3.6)
        _win(s,(7.5,v),(1,0),0.98,4.05,7.55,cols=2,rows=4)
        _eyebrow(s,(7.5,v),(1,0),1.55,7.62,8.5)
    # north/south sides: three tall windows with flat eyebrows; one small
    # lower window toward the west end (photo), not a uniform basement row
    for u in (-7,-1.75,3.5):
        _win(s,(u,-19),(0,-1),1.05,3.6,7.65,cols=2,rows=4)
        _eyebrow(s,(u,-19),(0,-1),1.6,7.72,8.55)
        _win(s,(u,-6),(0,1),1.05,3.6,7.65,cols=2,rows=4)
        _eyebrow(s,(u,-6),(0,1),1.6,7.72,8.55)
    _win(s,(-8.6,-19),(0,-1),0.7,1.0,2.3,cols=2,rows=2)
    _win(s,(-8.6,-6),(0,1),0.7,1.0,2.3,cols=2,rows=2)
    # west wall blind: no openings, no eyebrows
    s.steps(((7.5,-19),(7.5,-6)),0.5,w=2.6,top=0.4,n=3)
    _chim(s,-10.1,-16.6,9.0,12.55,w=0.85); _chim(s,-10.1,-8.4,9.0,12.55,w=0.85)
    s.band(-11,7.5,-19,-6,0,0.65,mat="trim",off=0.11)
    s.band(-11,7.5,-19,-6,8.32,8.64,mat="trim",off=0.15)
    for v in (-19,-6):
        s.box(7.32,7.66,v-0.17,v+0.17,0,8.6,mat="trim")
        s.box(-11.17,-10.83,v-0.17,v+0.17,0,8.6,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m / ridge 11.8 m from documented three storeys; Overture height 4.7 m is merged-hall artefact, rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
