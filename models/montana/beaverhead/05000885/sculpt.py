#!/usr/bin/env python3
"""MANUAL bespoke: Hecla House / Hecla Residence (05000885), Beaverhead Co.
Read S7 + Photos pp.1,3 viewed (captions 2,4: view to north; to southeast).
Evidence: 18x28ft one-story rectangular log building, side-gable roof,
dry-laid fieldstone foundation, squared logs dovetail notching + daub
chinking, vertical milled planks in gable ends, cedar shingles, interior
fieldstone chimney pierces ridgeline just off-center east, vertical log
posts near center of south/north elevations, doors/windows removed
(openings trimmed narrow milled lumber). South facade centered door, two
windows west, one east; west door at south side + gable window; east
window at south side + gable window; north three windows. Removed shed
roof over entrance and west lean-to NOT modeled (gone at nomination).
FOOTPRINT FLAG: Overture ML polygon 11.1x8.0m vs text 8.53x5.49m -
model built to text dimensions, centered on footprint centroid.
Eave 3.0m/ridge 4.95m by photo proportion. No generator/photo textures."""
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
REF,GERS="05000885","607c677b-aea8-4ce2-a596-be708335e1cb"
EAVE,RIDGE=3.0,4.95
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    x0,x1,y0,y1=-4.27,4.27,-2.75,2.75; ref=[0,0]  # 28x18 ft, south front y0
    faces={"south":([x0,y0],[x1,y0]),"east":([x1,y0],[x1,y1]),
           "north":([x1,y1],[x0,y1]),"west":([x0,y1],[x0,y0])}
    for a,b in faces.values():
        B.wall(a,b,0.45,"trim",0,0.06,ref)          # fieldstone foundation (pale)
        B.wall(a,b,EAVE,"wall",0.45,0,ref)          # log wall base
        # squared-log courses: protruding horizontal strips + chink lines
        h=0.62
        while h<EAVE-0.1:
            B.strip(a,b,h,h+0.17,"roof",0.045,ref); h+=0.29
    # dovetail corner notches: alternating protruding log ends
    for cx,cy in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]:
        for i in range(8):
            hh=0.62+i*0.29; ext=0.16 if i%2==0 else 0.05
            g.box("roof",[cx,hh,-cy],[0.34+ext,0.2,0.34+ext])
    # vertical log posts near center south/north
    for a,b in [faces["south"],faces["north"]]:
        B.rect(a,b,0.44 if a[1]<0 else 0.5,0.30,0.45,EAVE,"roof",0.10,ref)
    # side-gable roof, wide overhangs, vertical-plank gables
    g.quad("roof",P([x0-0.38,y0-0.42],EAVE),P([x1+0.38,y0-0.42],EAVE),P([x1+0.38,0],RIDGE),P([x0-0.38,0],RIDGE),u=5,v=2)
    g.quad("roof",P([x1+0.38,y1+0.42],EAVE),P([x0-0.38,y1+0.42],EAVE),P([x0-0.38,0],RIDGE),P([x1+0.38,0],RIDGE),u=5,v=2)
    for x in (x0,x1):
        g.triangle("trim",P([x,y0],EAVE),P([x,y1],EAVE),P([x,0],RIDGE))
        # vertical plank seams on gable
        a,b=([x,y0],[x,y1]) if x==x1 else ([x,y1],[x,y0])
        for t in (0.25,0.4,0.6,0.75):
            B.rect(a,b,t,0.06,EAVE+0.15,RIDGE-0.55,"roof",0.04,ref)
    # empty openings (doors/windows removed): dark voids, narrow trim
    def opening(face,t,w,h0,h1):
        a,b=faces[face]; B.window(a,b,t,w,h0,h1,mat="accent",ref=ref)
    opening("south",0.5,0.95,0.45,2.45)            # centered door opening
    for t in (0.16,0.33,0.75): opening("south",t,0.95,1.0,2.35)
    for t in (0.25,0.42,0.75): opening("north",t,0.95,1.0,2.35)
    opening("west",0.82,0.9,0.45,2.4)              # west door, south side
    opening("east",0.18,0.9,1.0,2.35)              # east window, south side
    for face in ("west","east"):                   # gable windows
        a,b=faces[face]; B.window(a,b,0.5,0.7,3.55,4.45,ref=ref)
    # interior fieldstone chimney just east of center on ridge
    g.box("trim",[0.75,5.15,0],[0.68,1.6,0.68]); g.box("roof",[0.75,5.98,0],[0.82,0.14,0.82])
    for hh in (4.75,5.2,5.65):
        g.box("roof",[0.75,hh,0],[0.75,0.08,0.75])
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Hecla House",GERS,B,[0.45,0.36,0.27,1],[0.34,0.27,0.20,1],
      [0.08,0.07,0.06,1],EAVE,6.05,
      "Manual bespoke from S7 + Photos pp.1,3. One-story squared-log residence 18x28ft (text) - Overture ML footprint 11.1x8.0m rejected as oversize, flagged; fieldstone foundation/chimney, dovetail notching, chinking, vertical posts, plank gables, cedar-shingle side-gable roof, empty door/window openings as photographed. Eave 3.0m ridge 4.95m photo proportion. No generator, no photo textures.",
      texture="clapboard")
    import os
    if os.environ.get("RENDER"):
        n=os.environ["RENDER"]; d=ROOT/"public/data/nrhp-enrich/manual-review"
        cols={"wall":(0.45,0.36,0.27),"roof":(0.34,0.27,0.20),"trim":(0.72,0.68,0.60),"accent":(0.08,0.07,0.06)}
        render(ROOT/f"public/models/montana/{REF}.gltf",d/f"{REF}-render{n}.png",72,12,26,(0,2.4,0),cols)
        render(ROOT/f"public/models/montana/{REF}.gltf",d/f"{REF}-render{n}-west.png",160,14,26,(0,2.4,0),cols)
