#!/usr/bin/env python3
"""Friends Meetinghouse (73000276), Jamestown, Newport County, RI.
Evidence: c.1786 severely plain one-storey timber-framed gable-roofed structure on low fieldstone foundation, cedar shingles, white trim limited to corner/eaves/sill boards and simply framed openings; two entries on south long front (men/women) with four-panel doors, plain angular cappings; two high south windows right of each entry, eaves-board as upper enframement; high windows east/west ends, two smaller north windows above raised seating, very small window in east gable peak, stone chimney at east end; all 6/6 sash with single-leaf battened exterior shutters. Photos viewed are interior; exterior from Section 7.
Match: PROVISIONAL reassignment: top candidate score 4.9 at 35.1 m, area 59 m2, 9.2x6.5 m rectangle south of NRHP point, exactly the documented small one-storey meetinghouse plan; windmill-area candidates 114-123 m north (38/97 m2) rejected as the neighbouring Jamestown Windmill complex, not this building. No name/address convergence, hence unsure-match flag.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge-fix round (candidate)."""
import json, math, sys
from pathlib import Path
REF="73000276"; NAME='Friends Meetinghouse'; GERS="1279b19a-5c1a-4da6-be84-a882a8387cbe"
ANG=0; EAVE=3.2; TOTAL=5.4
WALL=[0.62,0.54,0.45]; ROOF=[0.34,0.31,0.28]; ACCENT=[0.50,0.48,0.44]; TRIM=[0.96,0.95,0.92]; TEXTURE="shingle"  # cedar shingle; accent stone/shutters, roof slot glazing/doors
ANCHOR=(-71.37454517, 41.51422940)
FOOTPRINTS=[
 {'gersId': '1279b19a-5c1a-4da6-be84-a882a8387cbe', 'version': 4, 'outline': [[-71.3745996, 41.5141992], [-71.3744897, 41.5142003], [-71.3744907, 41.5142596], [-71.3746007, 41.5142585], [-71.3745996, 41.5141992]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000050000000fc69970f9d751c08fd08547d1c14440168ca5a3f7d751c0f40bc050d1c14440fe49d7a7f7d751c0b8d33142d3c14440c2e33675f9d751c05298f738d3c144400fc69970f9d751c08fd08547d1c14440",-71.37454517,41.51422940)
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
    # Stage-5: plan trimmed to documented 9.2x6.5 m; two high 6/6 south
    # windows RIGHT of each entry at documented size; severe plain trim
    # (thin boards only, no picture frames); identity probable, not proven.
    s.walls(-4.6,4.6,-3.25,3.25,0,3.2)
    s.roof_gable(-4.6,4.6,-3.25,3.25,3.2,5.4,axis="u",over=0.18)
    def shutter_win(c,dir,w=0.72,h0=1.85,h1=3.02):
        _win(s,c,dir,w,h0,h1,cols=2,rows=3,frame=0.045)
        t=(-dir[1],dir[0])
        for sgn in (-1,1):
            cc=(c[0]+t[0]*sgn*(w/2+0.21),c[1]+t[1]*sgn*(w/2+0.21))
            _fquad(s,cc,dir,0.34,h0,h1,0.07,"accent")
            for hh in (h0+0.3,(h0+h1)/2,h1-0.3):
                _fquad(s,cc,dir,0.34,hh-0.035,hh+0.035,0.095,"wall")
        # plain sill board only
        _fquad(s,c,dir,w+0.16,h0-0.09,h0-0.02,0.07,"trim")
    # south: door, then two windows to its right; repeated
    for du in (-3.6,0.9):
        _door(s,(du,-3.25),(0,-1),0.9,0.25,2.3,panels=4)
        _eyebrow(s,(du,-3.25),(0,-1),1.25,2.38,2.72)  # plain angular capping, flat
        for wu in (du+1.4,du+2.7): shutter_win((wu,-3.25),(0,-1))
    # north: two smaller high windows
    for u in (-2.2,2.2): shutter_win((u,3.25),(0,1),w=0.62,h0=2.05,h1=3.02)
    # ends: high window each; tiny east gable window clear of stone chimney
    shutter_win((4.6,0),(1,0)); shutter_win((-4.6,0),(-1,0))
    _win(s,(4.6,-1.05),(1,0),0.42,3.95,4.5,cols=1,rows=2,frame=0.04)
    s.chimney(4.3,0.95,3.2,5.9,w=0.65,mat="accent")
    # limited white trim: thin corner/eaves boards, fieldstone base
    s.band(-4.6,4.6,-3.25,3.25,0,0.4,mat="accent",off=0.06)
    s.band(-4.6,4.6,-3.25,3.25,3.06,3.22,mat="trim",off=0.05)
    for u in (-4.6,4.6):
        for v in (-3.25,3.25): s.box(u-0.08,u+0.08,v-0.08,v+0.08,0,3.2,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2 m / ridge 5.4 m from documented one storey with high-placed windows.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
