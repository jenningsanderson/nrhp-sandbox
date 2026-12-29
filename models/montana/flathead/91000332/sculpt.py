#!/usr/bin/env python3
"""MANUAL bespoke: Heller Building (91000332), Kalispell.
Read S7 + Photos pp.1,3,5 viewed (captions 2 east elevation, 4 west
elevation, 6 interior). Evidence: 1898 two-story brick Commercial Style,
25ft-wide lot, white wire-cut brick running bond contrasted red rusticated
brick, pilastered bearing walls framing facade, recessed storefront entry
surrounded by storefront windows, recessed upstairs entrance to side,
glass-block clerestory, ceramic tile kickpanels, iron I-beam w/ three iron
rosettes spanning storefront, red rusticated belt course on beam echoed in
pilasters/window/cornice levels, four upper 1/1 double-hung windows w/
rusticated stone sills, red surrounds, flat brick arches w/ rusticated
shoulder, parapet panels of rusticated red brick edged diamond-point bond
centered above each window, corbelled brick dentils + red cornice.
Photo p.1: awnings over upper windows, sign band over clerestory.
Rear (west, p.3): concrete-block lower rear portion, external stair to
upper rear door. Footprint: Overture rotated rectangle 7.5m front (25ft,
matches text) x 34.4m deep used; south-edge notch simplified (flagged).
Parapet 8.4m by photo proportion vs Overture height 7.0m (flagged).
Local u along front S->N, v inward (west). No generator/photo textures."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual'))); sys.path.insert(0,str((_REPO / 'pipeline')))
from manual_lib import footprint, write_model, P
from manual_common import Builder, render
ROOT=_REPO
REF,GERS="91000332","888c999b-83ff-49fe-adc8-9ba8689ddce7"
EU=(-0.237,0.972); EV=(-0.972,-0.237); ORIGIN=(16.75,4.01)  # front centre
PARAPET=8.4
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0],ORIGIN[1]+u*EU[1]+v*EV[1]]
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    U0,U1=-3.75,3.75; V1=34.4; VM=25.5  # main 2-story to VM, rear lower beyond
    front=(T(U0,0),T(U1,0)); ref=T(0,10)
    # main mass: front parapet height, sides/rear slightly lower
    B.wall(T(U0,0),T(-0.55,0),PARAPET,"wall",0,0,ref)   # front split at recessed entry
    B.wall(T(0.95,0),T(U1,0),PARAPET,"wall",0,0,ref)
    B.wall(T(-0.55,0),T(0.95,0),PARAPET,"wall",3.2,0,ref)
    for a,b in [(T(U1,0),T(U1,VM)),(T(U1,VM),T(U0,VM)),(T(U0,VM),T(U0,0))]:
        B.wall(a,b,7.9,"wall",0,0,ref); B.strip(a,b,7.55,7.9,"roof",0.14,ref)
    a,b,c,d=T(U0,0),T(U1,0),T(U1,VM),T(U0,VM)
    g.quad("roof",P(a,7.75),P(b,7.75),P(c,7.75),P(d,7.75),u=3,v=8,normal=[0,1,0])
    # rear lower concrete-block portion + sloped flat roof (text/photo p.3)
    rref=T(0,30)
    for a,b in [(T(U1,VM),T(U1,V1)),(T(U1,V1),T(U0,V1)),(T(U0,V1),T(U0,VM))]:
        B.wall(a,b,3.6,"trim",0,0,rref)
    a,b,c,d=T(U0,VM),T(U1,VM),T(U1,V1),T(U0,V1)
    g.quad("roof",P(a,3.95),P(b,3.95),P(c,3.55),P(d,3.55),u=3,v=4)
    rear=(T(U1,V1),T(U0,V1))
    B.door(rear[0],rear[1],0.3,w=1.0,h0=0.15,h1=2.4,ref=rref)
    B.window(rear[0],rear[1],0.72,1.2,1.2,2.6,ref=rref)
    # upper rear door (to stair) on main rear wall above annex roof
    mrear=(T(U1,VM),T(U0,VM))
    B.door(mrear[0],mrear[1],0.72,w=1.0,h0=4.0,h1=6.2,ref=ref)
    B.window(mrear[0],mrear[1],0.3,1.0,4.9,6.5,ref=ref)
    # external stair along south side of rear annex (photo p.3)
    yaw=math.atan2(-EU[1],EU[0])
    for i in range(10):
        cc=T(U0-0.55,VM+1.0+i*0.78)
        g.box("accent",[cc[0],0.35+i*0.38,-cc[1]],[1.0,0.14,0.8],yaw=yaw)
    cc=T(U0-1.05,VM+4.5); g.box("accent",[cc[0],2.9,-cc[1]],[0.08,0.08,8.2],yaw=yaw)
    # --- front facade ornament
    a,b=front
    def at(u): return (u-U0)/(U1-U0)
    for u in (U0+0.35,U1-0.35):  # pilastered bearing walls, red sections
        B.pilaster(a,b,at(u),0.62,0,PARAPET-0.55,"wall",0.16,ref)
        for h0,h1 in [(3.95,4.55),(6.75,7.15)]:
            B.rect(a,b,at(u),0.66,h0,h1,"roof",0.20,ref)
    # corbelled dentils + red cornice
    B.strip(a,b,PARAPET-0.55,PARAPET-0.32,"roof",0.18,ref)
    B.dentils(a,b,PARAPET-0.95,ref,spacing=0.38)
    B.strip(a,b,PARAPET-0.32,PARAPET,"roof",0.24,ref)
    # upper windows, red surrounds, stone sills, awnings, parapet panels
    for u in (-2.62,-0.88,0.88,2.62):
        B.rect(a,b,at(u),1.22,4.72,6.78,"roof",0.04,ref)
        B.window(a,b,at(u),0.95,4.85,6.65,ref=ref)
        B.rect(a,b,at(u),1.25,4.58,4.74,"trim",0.14,ref)
        B.rect(a,b,at(u),1.15,7.05,7.62,"roof",0.12,ref)   # rusticated panel
        B.rect(a,b,at(u),0.9,7.16,7.51,"wall",0.15,ref)
        # awning: sloped quad proud of facade
        n,L=B.outward(a,b,ref); d=[(b[0]-a[0])/L,(b[1]-a[1])/L]
        cx=a[0]+(b[0]-a[0])*at(u); cy=a[1]+(b[1]-a[1])*at(u)
        p1=[cx-d[0]*0.62+n[0]*0.08,cy-d[1]*0.62+n[1]*0.08]; p2=[cx+d[0]*0.62+n[0]*0.08,cy+d[1]*0.62+n[1]*0.08]
        p3=[cx+d[0]*0.62+n[0]*0.85,cy+d[1]*0.62+n[1]*0.85]; p4=[cx-d[0]*0.62+n[0]*0.85,cy-d[1]*0.62+n[1]*0.85]
        g.quad("accent",P(p1,6.85),P(p2,6.85),P(p3,6.25),P(p4,6.25),u=1,v=1)
    # I-beam + rosettes + red belt course
    B.strip(a,b,3.92,4.18,"accent",0.20,ref)
    B.strip(a,b,4.18,4.5,"roof",0.14,ref)
    for u in (-2.4,0,2.4): B.disc(a,b,at(u),0.34,4.05,"trim",0.26,seg=12,ref=ref)
    # glass-block clerestory / sign band
    B.rect(a,b,0.5,6.6,3.28,3.88,"trim",0.10,ref)
    for i in range(13):
        B.rect(a,b,0.08+i*0.07,0.07,3.28,3.88,"accent",0.13,ref)
    # storefront: upstairs door south, displays, recessed center entry, kickpanels
    B.door(a,b,at(-3.05),w=0.9,h0=0.15,h1=2.85,ref=ref,transom_h=0.35)
    for u in (-1.75,1.95):
        B.window(a,b,at(u),2.15,0.75,3.15,mullions=1,ref=ref)
        B.rect(a,b,at(u),2.15,0.18,0.68,"trim",0.10,ref)  # ceramic kickpanel
    # recessed entry: inset back wall + cheeks + paired doors
    back=(T(-0.55,0.85),T(0.95,0.85))
    B.wall(back[0],back[1],3.2,"accent",0,0,T(0,3))
    B.door(back[0],back[1],0.5,w=1.25,h0=0.15,h1=2.85,ref=T(0,3),transom_h=0.3)
    for uu in (-0.55,0.95):
        seg=(T(uu,0),T(uu,0.85)); B.wall(seg[0],seg[1],3.2,"accent",0,0,T(0.2,0.4))
        B.window(seg[0],seg[1],0.5,0.7,0.8,3.0,ref=T(0.2,0.4))
    B.steps(a,b,at(0.2),w=1.7,top=0.18,nsteps=2,ref=ref)
    # side walls: party walls mostly blank; two high windows north side inferred
    north=(T(U1,0),T(U1,VM))
    for t in (0.35,0.65): B.window(north[0],north[1],t,0.95,4.9,6.5,ref=ref)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Heller Building",GERS,B,[0.82,0.78,0.70,1],[0.48,0.24,0.17,1],
      [0.16,0.20,0.19,1],PARAPET,PARAPET,
      "Manual bespoke from S7 + Photos pp.1,3,5. White wire-cut brick w/ red rusticated contrast (roof material = red brick), pilasters, 4 upper windows w/ awnings + parapet panels, corbelled dentils/red cornice, I-beam w/ rosettes, glass-block clerestory, recessed entry + upstairs door, kickpanels; rear concrete-block lower portion + external stair. Footprint 7.5x34.4m rotated rectangle (25ft front matches text), south notch simplified flagged. Parapet 8.4m photo proportion vs Overture 7.0m flagged. No generator, no photo textures.",
      texture="brick")
    import os
    if os.environ.get("RENDER"):
        n=os.environ["RENDER"]; d=ROOT/"public/data/nrhp-enrich/manual-review"
        cols={"wall":(0.82,0.78,0.70),"roof":(0.48,0.24,0.17),"trim":(0.88,0.85,0.78),"accent":(0.16,0.20,0.19)}
        render(ROOT/f"public/models/montana/{REF}.gltf",d/f"{REF}-render{n}.png",-14,9,34,(10,3.6,-2),cols)
        render(ROOT/f"public/models/montana/{REF}.gltf",d/f"{REF}-render{n}-rear.png",150,14,52,(0,3.4,0),cols)
