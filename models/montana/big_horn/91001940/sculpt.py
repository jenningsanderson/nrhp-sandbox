#!/usr/bin/env python3
"""MANUAL bespoke: Camp Four (91001940) - COOKHOUSE only, the matched building.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12). Complex of 14
contributing buildings around courtyard; matched ML footprint 15.4x9.3m E-W is
interpreted as the cookhouse (largest building, north end; south photo p.3 long
6-window dining elevation fits footprint length) - identity inference flagged,
other 13 contributing buildings + water tank NOT modeled.
Evidence: wood frame single story painted white weatherboard, concrete
foundation, L-shaped massing long dining room + kitchen across rear, south main
entrance in small mudroom at west end, symmetrically spaced row of south
double-hung 2-over-2 windows (photo p.3: six), second entrance east through
small projecting mudroom (p.5: shed awning, door, tall chimney behind), shingle
gable roof, porches face courtyard (south). Eave 3.2m, ridge 5.3m by photo
proportion (Overture ML height 3.73m is between, not eave or ridge).
Plan x=east y=north, south=courtyard front."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'b19c43ad-2a21-4699-bfd0-6a38e02b8555','version':4,
  'outline':[[-107.8950025,45.4138964],[-107.8949996,45.4138155],[-107.8948049,45.413819],[-107.8948078,45.4138999],[-107.8950025,45.4138964]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91001940", "b19c43ad-2a21-4699-bfd0-6a38e02b8555"
EAVE, RIDGE = 3.2, 4.95
def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def walls(x0,x1,y0,y1,h,mat="wall",h0=0.0):
        B.c = ((x0+x1)/2,(y0+y1)/2)
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h,mat,h0,0.0)
        return B.c
    # dining block south half, full footprint width
    walls(-7.7,7.7,-4.65,0.9,0.45,"trim")            # concrete foundation
    cD = walls(-7.7,7.7,-4.65,0.9,EAVE,"wall",0.45)
    B.gable(-7.7,7.7,-4.65,0.9,EAVE,RIDGE,axis="x",over=0.35)
    # kitchen block across rear (north), east portion -> L plan in footprint bbox
    walls(-1.0,7.7,0.9,4.65,0.45,"trim")
    cK = walls(-1.0,7.7,0.9,4.65,EAVE,"wall",0.45)
    B.gable(-1.0,7.7,0.9,4.65,EAVE,4.75,axis="x",over=0.35)
    # west mudroom projecting south at west end (p.3 left, p.7)
    walls(-7.7,-5.9,-5.45,-4.65,2.55)
    B.c = (-6.8,-5.0)
    g.quad("roof",P([-8.0,-5.65],2.55),P([-5.6,-5.65],2.55),P([-5.6,-4.5],2.95),P([-8.0,-4.5],2.95),u=2,v=1)
    B.door([-7.7,-5.45],[-5.9,-5.45],0.5,w=0.95,h0=0.15,h1=2.15,transom=False)
    B.steps([-7.7,-5.45],[-5.9,-5.45],0.5,w=1.4,top=0.18,n=2)
    # east mudroom projecting east (p.5) with shed awning on posts
    walls(7.7,8.7,0.6,2.8,2.5)
    B.c = (8.2,1.7)
    g.quad("roof",P([7.55,0.35],2.95),P([9.15,0.35],2.55),P([9.15,3.05],2.55),P([7.55,3.05],2.95),u=2,v=1)
    B.door([8.7,0.6],[8.7,2.8],0.5,w=0.95,h0=0.15,h1=2.15,transom=False)
    B.rect([8.7,0.6],[8.7,2.8],0.16,0.65,1.25,2.05,mullions=0)
    for y in (0.45,2.95): B.column(9.0,y,0.0,2.55,r=0.06,square=True)
    # south dining windows: six 2/2 evenly spaced (p.3), east of mudroom
    B.c = cD; south=([-5.9,-4.65],[7.7,-4.65])
    for i in range(6):
        B.rect(south[0],south[1],(i+0.72)/6.6,0.92,1.05,2.65,mullions=1)
    # west gable end window, east gable end window (p.5 right)
    B.rect([-7.7,0.9],[-7.7,-4.65],0.5,0.9,1.15,2.45,mullions=1)
    B.c = cK
    B.rect([7.7,4.65],[7.7,0.9],0.35,0.9,1.15,2.45,mullions=1)
    # north kitchen windows (inferred row) + west kitchen window
    for t in (0.18,0.42,0.66,0.88):
        B.rect([7.7,4.65],[-1.0,4.65],t,0.95,1.15,2.5,mullions=1)
    B.rect([-1.0,4.65],[-1.0,0.9],0.5,0.9,1.15,2.45,mullions=1)
    # exposed north wall of dining block west of kitchen
    B.c = cD
    for t in (0.25,0.6):
        B.rect([ -1.0,0.9],[-7.7,0.9],t,0.9,1.15,2.45,mullions=1)
    # chimneys: tall brick stack near east ridge (p.3/p.5), small vent west
    B.chimney(5.6,-1.85,4.0,6.35,w=0.55,mat="trim")
    g.box("accent",[-3.6,5.25,1.85],[0.22,0.9,0.22])
    # corner boards (dark in photos) as thin accent strips at main corners
    B.c = cD
    for a,b in [([-7.7,-4.65],[7.7,-4.65])]:
        for t in (0.004,0.996): B.rect(a,b,t,0.16,0.45,EAVE,mat="accent",trim=False,mullions=0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF,"Camp Four",GERS,B,[0.97,0.95,0.90,1],[0.50,0.46,0.42,1],
      [0.16,0.19,0.22,1],EAVE,6.35,
      "Manual bespoke cookhouse only from S7+Photos pp.1,3,5,7,9,11 viewed. White weatherboard L-plan dining+kitchen, 6 south 2/2 windows, west+east mudrooms, shingle gables eave 3.2 ridge 4.95 chimney 6.35 by photo proportion (Overture ML 3.73 flagged). Complex: 13 other contributing buildings not modeled; footprint identity as cookhouse inferred. No generator, no photo textures.",
      texture="clapboard")
