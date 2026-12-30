#!/usr/bin/env python3
"""MANUAL bespoke: Big Hole Pumpstation (80002432), Divide, 1899+1906.
Read S7 (sparse: large brick building, concrete foundation/floor, original
1899 + equally large 1906 addition, 150ft riveted steel smokestack 1899,
coal ramp at back removed, boilers/stack extant unused) + Photos PDF
pp.1,3,5 (captions 2,4,6: historic c.1906 distant, from NE 1979, from
north 1980). Photos: long low brick block, flat/low parapet roof with roof
monitors/vents, arched openings along long north side (~6 readable p.5),
stack rising at east end, lower section behind. Employee houses, boarding
house, hose house, garage, dam/settling basin in nomination are separate
resources NOT modeled (flagged).
FOOTPRINT: Overture/OSM polygon irregular 48.9x52.1m concave - used as
massing outline (OSM-sourced) but shape likely merges pump hall + boiler/
addition wings; fenestration placed only on long north/south edges readable
in photos, other edges sparse inferred. Eave 7.55m Overture height kept;
total 45.7m = 150ft stack per text. Principal facade north (photo p.5,
highway side). No photo textures, no generator.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'39b10b9c-9978-4fa3-a2c5-1cfaf5015a11','version':2,
  'outline':[[-112.7880639,45.7640526],[-112.7882999,45.7640042],[-112.7882458,45.763876],[-112.7876706,45.7639941],[-112.7877222,45.7641165],[-112.787681,45.764125],[-112.787775,45.7643477],[-112.7881554,45.7642696],[-112.7880639,45.7640526]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
REF, GERS = "80002432", "39b10b9c-9978-4fa3-a2c5-1cfaf5015a11"
EAVE=7.55
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    # walls along OSM polygon, parapet band, concrete foundation
    n=len(pts)
    for i in range(n):
        a,c=pts[i],pts[(i+1)%n]
        B.wall(a,c,EAVE,"wall",0,0)
        B.strip(a,c,0,0.65,"trim",0.06)
        B.strip(a,c,EAVE-0.45,EAVE,"wall",0.16)   # corbelled parapet band
        B.strip(a,c,EAVE-0.08,EAVE+0.10,"trim",0.10)
    # flat roof via ear-clip at 7.25 (below parapet)
    for i,j,k in bm.ear_clip([list(p) for p in pts]):
        g.triangle("roof",P(pts[i],7.25),P(pts[j],7.25),P(pts[k],7.25),normal=[0,1,0])
    # long edges: south pts[2]->[3], north pts[6]->[7] (from footprint order)
    south=(pts[2],pts[3]); north=(pts[6],pts[7])
    # north arched windows (photo p.5 ~6) + large door
    for t in (0.14,0.30,0.46,0.62,0.78):
        B.arch(north[0],north[1],t,1.85,1.9,5.7)
    B.arch(north[0],north[1],0.92,2.2,0.2,4.6)
    # south arched windows (river side, inferred rhythm) + doors
    for t in (0.12,0.26,0.40,0.54,0.68,0.82):
        B.arch(south[0],south[1],t,1.85,1.9,5.7)
    B.door(south[0],south[1],0.94,w=1.6,h0=0.2,h1=3.4,double=True,transom=True)
    # east end wall pts[3]->[4], west pts[7]->[0]->[1]
    east=(pts[3],pts[4])
    B.arch(east[0],east[1],0.5,1.6,2.4,5.8)
    B.door(east[0],east[1],0.18,w=1.3,h0=0.2,h1=3.2,transom=False)
    west=(pts[7],pts[0])
    for t in (0.3,0.65):
        B.arch(west[0],west[1],t,1.4,2.4,5.4)
    # NE wing edges pts[4]->[5]->[6]: sparse windows
    for seg in [(pts[4],pts[5]),(pts[5],pts[6])]:
        B.arch(seg[0],seg[1],0.5,1.3,2.6,5.2)
    # roof monitors / vents (photos: low raised monitors along roof)
    for (x,y) in [(-14,-8),(-2,-4),(10,0),(-6,8),(6,12)]:
        g.box("roof",[x,7.65,-y],[5.2,0.8,2.2],yaw=math.radians(-16))
        g.box("wall",[x,7.45,-y],[5.4,0.45,2.4],yaw=math.radians(-16))
    for (x,y) in [(-18,2),(14,8),(0,-12)]:
        g.cylinder("accent",[x,7.25,-y],0.35,1.3,segments=10)
    # 150ft riveted steel smokestack at east end (photo p.5 right, p.1)
    sx,sy=18.5,-1.0
    g.cylinder("accent",[sx,0,-sy],1.55,45.7,segments=20,radius_top=1.05)
    # riveted band rings
    for h in (8,16,24,32,40):
        r=1.55-(1.55-1.05)*h/45.7+0.06
        g.cylinder("accent",[sx,h,-sy],r,0.28,segments=20)
    g.cylinder("trim",[sx,45.35,-sy],1.18,0.35,segments=20)
    # stack base plinth
    g.box("trim",[sx,0.8,-sy],[4.2,1.6,4.2])
    # fire siren on roof (1935, text) small
    g.box("accent",[-2,8.6,4],[0.5,0.7,0.5])
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Big Hole Pumpstation",GERS,B,
      [0.58,0.35,0.28,1],[0.34,0.33,0.31,1],[0.23,0.22,0.21,1],EAVE,45.7,
      "Manual bespoke from S7 + Photos PDF pp.1,3,5 viewed. Large brick pump hall on OSM footprint outline, concrete foundation, parapet flat roof with monitors/vents, arched north/south windows, 150ft (45.7m) riveted steel smokestack at east end. Eave 7.55m Overture height kept. Employee housing/hose house/garage/dam are separate nomination resources not modeled. Footprint irregular concave OSM polygon likely merges wings - flagged. No generator, no photo textures.",
      texture="brick")
