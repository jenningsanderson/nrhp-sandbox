#!/usr/bin/env python3
"""Commandant's Residence, Quarters Number One, Fort Adams (74000043), Newport, Newport County, RI.
Evidence: 1872-73 two-storey clapboard house, high mansard roof, mansarded rear ell; main block three bays wide, two deep; semi-octagonal bay full height on west side; piazza on three principal elevations, chamfered/braced posts, flat roof, east end enclosed as glassed sun porch; modillioned/dentillated cornice at mansard skirt, heavy moulded curb at deck, Stick Style bargeboards on dormers; three brick chimneys with raised panels/corbel belts plus ell chimney; symmetrical three-bay south elevation, central entrance, hooded central second-storey window, central cross-gable; regular fenestration, equal openings, 2/2 sash dormer/second floor, tall first-floor windows to floor, some French doors. Photo 1 south facade viewed and matched.
Match: Chosen candidate score 25.1 at 14.9 m, area 367 m2, name 'Eisenhower House' (the nomination's common name for the Commandant's Residence); nearest<=25 m convergence, assumptive flagged in held_reason. 52 m2 candidate rejected as outbuilding.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge-fix round (candidate)."""
import json, math, sys
from pathlib import Path
REF="74000043"; NAME="Commandant's Residence, Quarters Number One, Fort Adams"; GERS="858c7c95-8c82-4dc4-90c1-5a7bd83d4d2f"
ANG=0; EAVE=7.2; TOTAL=10.9
WALL=[0.94,0.92,0.86]; ROOF=[0.36,0.38,0.42]; ACCENT=[0.52,0.30,0.24]; TRIM=[0.97,0.96,0.93]; TEXTURE="clapboard"  # accent brick chimneys; roof slot glazing
ANCHOR=(-71.34193945, 41.47148665)
FOOTPRINTS=[
 {'gersId': '858c7c95-8c82-4dc4-90c1-5a7bd83d4d2f', 'version': 2, 'outline': [[-71.3418425, 41.4713484], [-71.3417862, 41.4714605], [-71.3418396, 41.4714756], [-71.3418085, 41.4715376], [-71.3418277, 41.471543], [-71.3418037, 41.4715908], [-71.341872, 41.47161], [-71.3419235, 41.4715073], [-71.3419849, 41.4715247], [-71.342006, 41.4715306], [-71.3420223, 41.4714983], [-71.3420493, 41.4714904], [-71.3420594, 41.471471], [-71.3420669, 41.4714564], [-71.3420544, 41.4714359], [-71.3420665, 41.4714117], [-71.3419572, 41.4713808], [-71.3418425, 41.4713484]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001200000081785dbfe0d551c0ce82f52455bc444058ce39d3dfd551c08b6d52d158bc4440939e33b3e0d551c0556efd4f59bc4440ab3fc230e0d551c0cb6a15585bbc44407b174a81e0d551c030d461855bbc4440b749a01ce0d551c0188c5b165dbc4440c2da183be1d551c0b83b6bb75dbc4440f78e1a13e2d551c0a2a9e8595abc4440744ea214e3d551c0cce0deeb5abc44404a42226de3d551c019085d1d5bbc44402c4080b1e3d551c04f4f690e5abc4440a947bf22e4d551c0613024cc59bc444085121c4de4d551c09701672959bc4440d322916ce4d551c0b5beedae58bc4440fc5c2338e4d551c08654f60258bc4440a9a3e36ae4d551c0d339f53757bc44406ea873a0e2d551c02dfbbf3456bc444081785dbfe0d551c0ce82f52455bc4440",-71.34193945,41.47148665)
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
    # Stage-5 (photo 1): east sun porch glazed in grid units, large central
    # cross-gable with arched window + Stick bargeboards, hooded centre
    # window, tall corbelled brick chimneys, rear ell fenestrated.
    s.walls(-8,8,-11,4,0,7.2)
    s.roof_hip(-8,8,-11,4,7.2,10.4,2.6)
    s.box(-5.6,5.6,-8.6,1.6,10.35,10.7,mat="roof")
    s.walls(2,11,4,13,0,6.6)
    s.roof_hip(2,11,4,13,6.6,9.4,2.2)
    s.box(4,9,6,11,9.35,9.65,mat="roof")
    s.prism([(-8,-4),(-9.7,-3),(-10.2,-1),(-9.7,1),(-8,2)],0,7.2,mat="wall",cap="roof")
    s.pyramid(-9.1,-1,1.25,3.1,7.2,8.5)
    # piazza three sides; east end enclosed sun porch, glazed not blank
    s.box(-10.6,12.4,-13.2,-10.8,3.55,3.85,mat="roof")
    s.box(-10.6,-8,-11,4,3.55,3.85,mat="roof"); s.box(8,12.4,-11,2,3.55,3.85,mat="roof")
    s.walls(8,12.4,-11,-3,0,3.55,mat="trim")
    for u in (9.0,10.2,11.4): _win(s,(u,-11),(0,-1),0.95,0.7,3.2,cols=2,rows=3)
    for v in (-9.5,-7.0,-4.5): _win(s,(12.4,v),(1,0),0.95,0.7,3.2,cols=2,rows=3)
    for u in (9.6,11.2): _win(s,(u,-3),(0,1),0.95,0.7,3.2,cols=2,rows=3)
    for u,v in ((8.15,-10.85),(12.25,-10.85),(12.25,-3.15)):
        s.column(u,v,0.3,3.55,r=0.13)
    # south front: tall first-floor, 2/2 second, hooded centre window
    for u in (-5.3,0,5.3):
        _win(s,(u,-11),(0,-1),1.15,0.45,3.3,cols=2,rows=2)
        _win(s,(u,-11),(0,-1),1.05,4.4,6.7,cols=2,rows=2)
        s.box(u-0.68,u+0.68,-11.2,-10.94,6.74,6.9,mat="trim")
    s.box(-0.88,0.88,-11.5,-10.92,6.82,7.0,mat="trim")  # hood
    for u in (-0.78,0.78): s.box(u-0.07,u+0.07,-11.42,-11.0,6.35,6.84,mat="trim")
    _door(s,(0,-11),(0,-1),1.6,0.35,3.25,double=True)
    s.steps(((-8,-11),(8,-11)),0.5,w=3.0,top=0.75,n=4)
    # central cross-gable (photo 1 signature centre) + flanking dormers
    s.walls(-1.9,1.9,-11.25,-8.0,7.15,9.55,sides="EWS")
    s.roof_gable(-1.9,1.9,-11.25,-8.0,9.55,10.9,axis="v",over=0.25)
    s.win(((-1.9,-11.25),(1.9,-11.25)),0.5,1.0,7.85,9.75,"arch",mat="roof")
    _strip(s,(-2.05,-11.3,9.5),(0,-11.3,10.95),(0,-1),w=0.24)
    _strip(s,(2.05,-11.3,9.5),(0,-11.3,10.95),(0,-1),w=0.24)
    for u in (-1.35,1.35): s.box(u-0.08,u+0.08,-11.42,-11.24,8.6,9.5,mat="trim")
    _dormer(s,-5.3,-10.3,"S",7.45,w=1.3,h=1.9,depth=1.5)
    _dormer(s,5.3,-10.3,"S",7.45,w=1.3,h=1.9,depth=1.5)
    _dormer(s,-8.85,-1,"W",7.45,w=1.1,h=1.7,depth=1.2)
    _dormer(s,8.85,-1,"E",7.45,w=1.1,h=1.7,depth=1.2)
    # side/rear fenestration at documented rhythm
    for v in (-7.5,-3.5,0.5):
        _win(s,(8,v),(1,0),1.05,4.4,6.7); _win(s,(-8,v),(-1,0),1.05,4.4,6.7)
    _win(s,(-10.2,-1),(-1,0),0.95,0.5,3.3); _win(s,(-10.2,-1),(-1,0),0.95,4.4,6.7)
    for u in (4.5,8.5):
        _win(s,(u,13),(0,1),1.0,1.1,3.15); _win(s,(u,13),(0,1),1.0,4.05,6.05)
    for v in (6.5,10.5):
        _win(s,(11,v),(1,0),1.0,1.1,3.15); _win(s,(11,v),(1,0),1.0,4.05,6.05)
        _win(s,(2,v),(-1,0),1.0,1.1,3.15); _win(s,(2,v),(-1,0),1.0,4.05,6.05)
    _win(s,(-3,4),(0,1),1.05,1.1,3.15); _win(s,(-3,4),(0,1),1.05,4.05,6.05)
    # piazza posts, brackets, rails
    for u in range(-10,8,3):
        s.column(u,-12.9,0.3,3.55,r=0.13)
        s.box(u-0.2,u+0.2,-13.08,-12.72,3.1,3.55,mat="trim")
    for v in range(-9,4,3): s.column(-10.3,v,0.3,3.55,r=0.13)
    s.rail(((-10.4,-12.9),(7.8,-12.9)),0.45,1.25,n=22)
    s.rail(((-10.3,-10.8),(-10.3,3.8)),0.45,1.25,n=16)
    for x,y in ((-4,-3.5),(0,-3.5),(4,-3.5)): _chim(s,x,y,9.6,12.25,w=0.95)
    _chim(s,6.5,8.5,8.9,11.2,w=0.85)
    s.band(-8,8,-11,4,6.88,7.26,mat="trim",off=0.17)
    _dentils(s,(-7.8,-11.16),(7.8,-11.16),6.88,34)
    s.band(-5.7,5.7,-8.7,1.7,10.22,10.55,mat="trim",off=0.13)
    s.band(-8,8,-11,4,0,0.55,mat="trim",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2 m / mansard top 10.9 m from documented two storeys plus high mansard; Overture height 6.8 m is eave-level.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
