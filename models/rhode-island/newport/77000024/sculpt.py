#!/usr/bin/env python3
"""Beavertail Light (77000024), Jamestown, Newport County, RI.
Evidence: 1856 tower ten-foot-square straight-sided rock-faced grey granite, quoined corners, unpainted; three window openings (west ground, north top, south halfway); iron lantern room and lantern decagonal, circular galleries, green glazed lantern; one-storey gable oil ell c.13 ft square north of tower connecting keeper's house; keeper's house 1856 two-storey hip-roofed c.25x31 ft, one-storey gable ell 16x17 ft west, assistant keeper's house 1898 two-storey hip c.25x31 ft attached west, axes perpendicular, keeper axis E-W; dwellings brick stuccoed painted white, granite sills painted grey, openings boarded at nomination. Photo captions confirm assistant/tower/keeper/signal relationship.
Match: Chosen 'Beavertail Lighthouse Museum' candidate score 63.3 at 24.9 m, area 224 m2 (merged keeper/assistant/oil-room/tower-arm complex; one of 5 contributing buildings). Named 'Beavertail Light' tower-only footprint (20 m2, score 58.9) and aquarium/signal candidates rejected as single components; documented tower + keeper houses modelled within merged footprint, signal house/garage excluded, one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge-fix round (candidate)."""
import json, math, sys
from pathlib import Path
REF="77000024"; NAME='Beavertail Light'; GERS="01a0ff9e-c0e0-4343-b6f8-8be663698bd9"
ANG=0; EAVE=12.4; TOTAL=15.9
WALL=[0.58,0.58,0.56]; ROOF=[0.20,0.22,0.24]; ACCENT=[0.13,0.32,0.27]; TRIM=[0.96,0.95,0.92]; TEXTURE="stone"  # accent green lantern ONLY; roof slot dark/boarded openings
ANCHOR=(-71.39949904, 41.44946183)
FOOTPRINTS=[
 {'gersId': '01a0ff9e-c0e0-4343-b6f8-8be663698bd9', 'version': 2, 'outline': [[-71.3995286, 41.44946], [-71.3995381, 41.4494393], [-71.3995088, 41.4494317], [-71.3994572, 41.4494191], [-71.3994587, 41.4494156], [-71.3994602, 41.4494123], [-71.3994673, 41.4493964], [-71.3994475, 41.4493913], [-71.3993973, 41.4493784], [-71.3993514, 41.4494775], [-71.3993703, 41.4494821], [-71.3994738, 41.4495074], [-71.3994755, 41.4495035], [-71.3994873, 41.4495064], [-71.3995139, 41.4495129], [-71.399519, 41.4495141], [-71.3995101, 41.4495346], [-71.3996065, 41.4495581], [-71.3996448, 41.4494699], [-71.3995693, 41.4494513], [-71.3995601, 41.4494492], [-71.3995514, 41.4494472], [-71.3995442, 41.4494638], [-71.3995356, 41.4494617], [-71.3995286, 41.44946]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001900000044b467e091d951c01a6ec0e787b944406240400892d951c0c1841b3a87b94440b69d5b8d91d951c091a45afa86b94440b689eeb490d951c05059a89086b94440922639bb90d951c0f7274c7386b944406ec383c190d951c0c7759d5786b9444092544bdf90d951c056783cd285b94440033e3f8c90d951c0b04d74a785b944401667b1b98fd951c0b0c33d3b85b9444028a72cf98ed951c0d8648d7a88b94440995f72488fd951c096d123a188b94440f7a68efa90d951c0ae275f7589b944406803b00191d951c001f8a75489b94440b62a2e3391d951c0ddabfb6c89b9444009b3bfa291d951c0a85082a389b944405cc823b891d951c0a24b93ad89b94440fd7acf9291d951c0d1b58a598ab944403831242793d951c07193ac1e8bb944400e81c8c793d951c0a884cc3a88b9444014ff1c8b92d951c08552c59e87b944405692866492d951c04f9b278d87b944408b04094092d951c0afa3607c87b944409d13d62192d951c031dea00788b944409de5c3fd91d951c0fc2603f687b9444044b467e091d951c01a6ec0e787b94440",-71.39949904,41.44946183)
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
    # Stage-5: circular galleries with legible railings at lantern room
    # and lantern; keeper openings boarded grey / dark, dwellings white
    # stucco, green reserved for lantern glazing; oil ell connected to
    # tower; tower height inferred (labelled in README).
    s.walls(-5.7,3.7,-0.8,6.8,0,6.2,mat="trim")
    s.roof_hip(-5.7,3.7,-0.8,6.8,6.2,8.6,2.6)
    s.walls(-11,-5.7,0,9.4,0,6.2,mat="trim")
    s.roof_hip(-11,-5.7,0,9.4,6.2,8.6,2.0)
    s.walls(-5.7,-1,0.5,5.4,0,3.4,mat="trim")
    s.roof_gable(-5.7,-1,0.5,5.4,3.4,5.0,axis="u")
    s.walls(2.5,6.4,-3.4,0.4,0,3.5,mat="trim")       # oil ell
    s.roof_gable(2.5,6.4,-3.4,0.4,3.5,5.1,axis="v")
    s.walls(3.2,5.6,-5.15,-3.4,0,3.2,mat="trim")     # connector to tower
    s.roof_gable(3.2,5.6,-5.15,-3.4,3.2,4.5,axis="v")
    s.walls(2.9,5.95,-8.2,-5.15,0,12.4)              # granite tower
    # quoined corners: alternating light blocks
    for u in (2.9,5.95):
        for v in (-8.2,-5.15):
            for i in range(10):
                if i%2==0: s.box(u-0.26,u+0.26,v-0.26,v+0.26,i*1.24,(i+1)*1.24,mat="trim")
    s.band(2.9,5.95,-8.2,-5.15,12.02,12.42,mat="trim",off=0.14)
    def gallery(r,deck):
        s.cyl(4.42,-6.67,r,deck,deck+0.24,mat="roof",seg=24)
        n=16
        for k in range(n):
            a0=2*_m.pi*k/n; a1=2*_m.pi*(k+1)/n
            p0=(4.42+(r-0.09)*_m.cos(a0),-6.67+(r-0.09)*_m.sin(a0))
            p1=(4.42+(r-0.09)*_m.cos(a1),-6.67+(r-0.09)*_m.sin(a1))
            s.column(p0[0],p0[1],deck+0.24,deck+1.0,r=0.035,mat="roof")
            _quad(s,"roof",[(p0[0],p0[1],deck+0.9),(p1[0],p1[1],deck+0.9),
                            (p1[0],p1[1],deck+1.0),(p0[0],p0[1],deck+1.0)])
            _quad(s,"roof",[(p0[0],p0[1],deck+0.55),(p1[0],p1[1],deck+0.55),
                            (p1[0],p1[1],deck+0.62),(p0[0],p0[1],deck+0.62)])
    gallery(2.5,12.4)
    s.cyl(4.42,-6.67,1.55,12.64,14.0,mat="accent",seg=10)   # lantern room, green
    for k in range(10):
        a=2*_m.pi*k/10
        s.column(4.42+1.56*_m.cos(a),-6.67+1.56*_m.sin(a),12.64,14.0,r=0.05,mat="roof")
    gallery(2.05,14.0)
    s.cyl(4.42,-6.67,1.12,14.24,15.0,mat="accent",seg=10)   # lantern, green
    for k in range(10):
        a=2*_m.pi*k/10
        s.column(4.42+1.13*_m.cos(a),-6.67+1.13*_m.sin(a),14.24,15.0,r=0.045,mat="roof")
    s.cone(4.42,-6.67,1.45,15.0,15.85,mat="roof",seg=10)
    s.cyl(4.42,-6.67,0.09,15.85,16.25,mat="roof",seg=8)
    # three documented tower openings only
    _win(s,(2.9,-6.67),(-1,0),0.65,1.3,2.9,cols=1,rows=2)
    _win(s,(4.42,-5.15),(0,1),0.65,9.8,11.4,cols=1,rows=2)
    _win(s,(4.42,-8.2),(0,-1),0.65,5.7,7.3,cols=1,rows=2)
    # keeper openings boarded (grey wall tone) with granite sills, not green
    def boarded(c,dir):
        for h0,h1 in ((1.2,3.25),(4.15,5.85)):
            _win(s,c,dir,0.95,h0,h1,cols=1,rows=2,mat="wall")
            t=(-dir[1],dir[0])
            cc=(c[0]+dir[0]*0.1,c[1]+dir[1]*0.1)
            s.box(min(cc[0]-t[0]*0.62,cc[0]+t[0]*0.62)-0.07,max(cc[0]-t[0]*0.62,cc[0]+t[0]*0.62)+0.07,
                  min(cc[1]-t[1]*0.62,cc[1]+t[1]*0.62)-0.07,max(cc[1]-t[1]*0.62,cc[1]+t[1]*0.62)+0.07,
                  h0-0.16,h0-0.05,mat="wall")
    for u in (-4,-1,2):
        boarded((u,-0.8),(0,-1)); boarded((u,6.8),(0,1))
    boarded((3.7,3.0),(1,0))
    for v in (2,4.7,7.4):
        boarded((-11,v),(-1,0)); boarded((-5.7,v),(1,0))
    boarded((-8.35,9.4),(0,1))
    _door(s,(-1,-0.8),(0,-1),1.15,0.3,2.85,mat="wall")
    _door(s,(-8.35,0),(0,-1),1.15,0.3,2.85,mat="wall")
    _win(s,(6.4,-1.5),(1,0),0.8,1.2,2.8,cols=1,rows=2,mat="wall")
    s.chimney(-1,3,7.8,9.6,w=0.8,mat="wall"); s.chimney(-8.35,4.7,7.8,9.6,w=0.8,mat="wall")
    s.band(-5.7,3.7,-0.8,6.8,0,0.6,mat="wall",off=0.1)
    s.band(-11,-5.7,0,9.4,0,0.6,mat="wall",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tower shaft 12.4 m, lantern top 15.4 m (documented 10 ft square plan; height inferred for 1856 coastal tower, flagged); keeper eave 6.2 m two storeys.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
