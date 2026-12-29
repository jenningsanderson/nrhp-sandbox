#!/usr/bin/env python3
"""MANUAL bespoke: Harris House (87002310), Bozeman.
Read nomination text + Photos p.1 viewed (caption p.2, looking SW).
Evidence: 1.5-story cast concrete block, basically square plan, engaged
porch recessed into front NE corner w/ gable overdoor + Doric columns,
half-hexagonal bay first story east, north gable triplet 1/1 windows w/
small wooden half-circle above center (Palladian impression), decorative
wood shingles in gable ends, gable-hipped asphalt roof, axis perpendicular
to street (ridge N-S), interior brick chimney, concrete block foundation.
Footprint Overture 11.5x15.5m used; depth longer than 'basically square'
(flagged). Overture height 7.9m = ridge (lidar), eave 3.7m by photo.
Plan x=east y=north (front), glTF [x,h,-y]. No generator/photo textures."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual'))); sys.path.insert(0,str((_REPO / 'pipeline')))
from manual_lib import footprint, write_model, P
from manual_common import Builder, render
ROOT=_REPO
REF,GERS="87002310","09bd7002-e4db-4064-8928-7606eca3b33e"
EAVE,RIDGE=3.7,7.9
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    x0,x1,y0,y1=-5.75,5.75,-7.75,7.75; ref=[0,0]
    # foundation + walls; NE porch recess x>2.2,y>4.6 cut from main block
    segs=[([x0,y0],[x1,y0]),([x1,y0],[x1,4.6]),([x1,4.6],[2.2,4.6]),
          ([2.2,4.6],[2.2,y1]),([2.2,y1],[x0,y1]),([x0,y1],[x0,y0])]
    for a,b in segs:
        B.wall(a,b,0.55,"roof",0,0.03,ref); B.wall(a,b,EAVE,"wall",0.55,0,ref)
        B.strip(a,b,EAVE-0.22,EAVE,"trim",0.12,ref)
    # engaged porch: floor, Doric columns at NE corner + east edge, low hip roof
    g.box("trim",[3.98,0.28,-6.18],[3.55,0.56,3.15])
    for cx,cy in [(5.45,7.45),(5.45,5.0),(2.55,7.45)]:
        B.column([cx,cy],0.16,0.55,2.95,"trim",seg=14)
        g.box("trim",[cx,3.02,-cy],[0.46,0.16,0.46]); g.box("trim",[cx,0.62,-cy],[0.44,0.16,0.44])
    # porch hip roof slab sloping to walls
    g.quad("roof",P([2.0,8.05],3.05),P([6.05,8.05],3.05),P([5.2,6.2],3.55),P([2.6,6.2],3.55),u=3,v=1)
    g.quad("roof",P([6.05,8.05],3.05),P([6.05,4.4],3.05),P([5.2,6.2],3.55),P([5.2,6.2],3.55),u=3,v=1)
    g.triangle("roof",P([6.05,4.4],3.05),P([2.0,4.4],3.05),P([4.0,6.2],3.55))
    # gable overdoor on north porch edge
    g.triangle("trim",P([3.1,8.02],3.05),P([4.9,8.02],3.05),P([4.0,8.02],3.75))
    g.quad("roof",P([3.1,8.02],3.05),P([4.0,8.02],3.75),P([4.0,6.4],3.6),P([3.1,6.4],3.2),u=1,v=1)
    g.quad("roof",P([4.0,8.02],3.75),P([4.9,8.02],3.05),P([4.9,6.4],3.2),P([4.0,6.4],3.6),u=1,v=1)
    # main roof: gable-hipped combination - hip ends, ridge N-S (photo p.1)
    g.quad("roof",P([6.15,y0-0.35],EAVE),P([6.15,y1+0.35],EAVE),P([0,4.4],RIDGE),P([0,-4.6],RIDGE),u=5,v=3)
    g.quad("roof",P([-6.15,y1+0.35],EAVE),P([-6.15,y0-0.35],EAVE),P([0,-4.6],RIDGE),P([0,4.4],RIDGE),u=5,v=3)
    g.triangle("roof",P([-6.15,y0-0.35],EAVE),P([6.15,y0-0.35],EAVE),P([0,-4.6],RIDGE))
    g.triangle("roof",P([6.15,y1+0.35],EAVE),P([-6.15,y1+0.35],EAVE),P([0,4.4],RIDGE))
    # front cross-gable (decorative shingles) projecting on north facade,
    # triplet + half-circle; cheeks return into main hip slope
    cg0,cg1,cgx=-3.7,0.9,-1.4
    B.wall([cg0,y1],[cg1,y1],5.1,"trim",EAVE-0.1,0.10,ref)
    g.triangle("trim",P([cg0,y1+0.1],5.1),P([cg1,y1+0.1],5.1),P([cgx,y1+0.1],7.35))
    g.quad("roof",P([cg1+0.25,y1+0.4],5.0),P([cg1+0.25,3.4],5.6),P([cgx,3.4],7.35),P([cgx,y1+0.4],7.35),u=3,v=2)
    g.quad("roof",P([cg0-0.25,3.4],5.6),P([cg0-0.25,y1+0.4],5.0),P([cgx,y1+0.4],7.35),P([cgx,3.4],7.35),u=3,v=2)
    north=([x0,y1],[x1,y1]); cg=([cg0,y1+0.1],[cg1,y1+0.1])
    for t,w in [(0.30,0.68),(0.5,0.82),(0.70,0.68)]:
        B.window(cg[0],cg[1],t,w,4.35,5.95,ref=ref)
    B.disc(cg[0],cg[1],0.5,0.8,6.38,"accent",0.09,ref=ref)
    B.rect(cg[0],cg[1],0.5,0.95,6.33,6.41,"trim",0.11,ref)
    # half-hexagonal bay, east first story
    bay=[(x1,-0.1),(6.45,0.75),(6.65,2.35),(x1,3.2)]
    for a,b in zip(bay,bay[1:]):
        B.wall(list(a),list(b),0.55,"roof",0,0.03,[0,1.5]); B.wall(list(a),list(b),3.0,"wall",0.55,0,[0,1.5])
        B.window(list(a),list(b),0.5,0.75,1.05,2.65,ref=[0,1.5])
    g.quad("roof",P([x1-0.1,-0.35],3.0),P([6.9,2.35],3.0),P([x1,1.55],3.65),P([x1,1.55],3.65),u=2,v=1)
    g.quad("roof",P([6.9,0.75],3.0),P([6.9,2.35],3.0),P([x1,1.55],3.65),P([x1,1.55],3.65),u=1,v=1)
    g.triangle("roof",P([x1-0.1,3.45],3.0),P([6.9,2.35],3.0),P([x1,1.55],3.65))
    # fenestration: north ground 2, porch door in back wall, east/west/south
    for t in (0.22,0.55): B.window(north[0],north[1],t,0.95,1.05,2.75,ref=ref)
    B.door([x1,4.6],[2.2,4.6],0.45,w=1.0,h0=0.55,h1=2.7,ref=ref,transom_h=0.3)
    B.window([2.2,4.6],[2.2,y1],0.5,0.85,1.1,2.7,ref=ref)
    B.steps(north[0],north[1],0.85,w=1.6,top=0.55,nsteps=3,ref=ref)
    east=([x1,y0],[x1,4.6]); west=([x0,y1],[x0,y0]); south=([x1,y0],[x0,y0])
    for t in (0.18,0.82): B.window(east[0],east[1],t,0.95,1.05,2.75,ref=ref)
    for t in (0.25,0.55,0.82): B.window(west[0],west[1],t,0.95,1.05,2.75,ref=ref)
    for t in (0.3,0.7): B.window(south[0],south[1],t,0.95,1.05,2.75,ref=ref)
    B.door(south[0],south[1],0.5,w=0.95,h0=0.35,h1=2.5,ref=ref)
    # interior brick chimney toward rear (photo)
    g.box("roof",[-1.2,7.6,4.8],[0.75,2.4,0.75]); g.box("trim",[-1.2,8.85,4.8],[0.92,0.16,0.92])
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Harris House",GERS,B,[0.60,0.56,0.50,1],[0.28,0.26,0.24,1],
      [0.15,0.18,0.20,1],EAVE,8.9,
      "Manual bespoke from nomination text + Photos p.1 (looking SW). Cast concrete block 1.5-story, engaged NE porch w/ Doric columns + gable overdoor, half-hex east bay, north gable triplet + half-circle, shingle gables, gable-hip roof ridge N-S. Overture footprint 11.5x15.5m (deeper than 'basically square', flagged); lidar height 7.9m taken as ridge, eave 3.7m photo proportion. No generator, no photo textures.",
      texture="ashlar")
    import os
    if os.environ.get("RENDER"):
        n=os.environ["RENDER"]; d=ROOT/"public/data/nrhp-enrich/manual-review"
        render(ROOT/f"public/models/montana/{REF}.gltf",d/f"{REF}-render{n}.png",-48,13,34,(0,3.2,0),
               {"wall":(0.60,0.56,0.50),"roof":(0.28,0.26,0.24),"trim":(0.88,0.83,0.72),"accent":(0.15,0.18,0.20)})
        render(ROOT/f"public/models/montana/{REF}.gltf",d/f"{REF}-render{n}-north.png",-90,10,34,(0,3.2,0),
               {"wall":(0.60,0.56,0.50),"roof":(0.28,0.26,0.24),"trim":(0.88,0.83,0.72),"accent":(0.15,0.18,0.20)})
