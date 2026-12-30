#!/usr/bin/env python3
"""Admiral's House, 13th Naval District (1944) — manual bespoke sculpt.
Evidence: S7 read (2.5-story white stucco Colonial Revival, side-gable roof
with returns, symmetrical SE main facade, projecting entry vestibule with
pilasters/sidelights/transom/oval side windows/flat copper roof + balustrade,
8/8 windows with black louvered shutters, single-story flat-roof sunroom
wings at both ends with 18-light windows + blue awnings + roof porches,
exterior brick chimneys at both gable ends with quarter-round windows,
rear shed dormer half the length, rear formal + service entries, east
kitchen wing with small sunrooms) + Text-PDF photos viewed (SE front, entry,
west/east sunrooms, rear dormer elevation, garage separate).
Local x SW->NE along SE facade (az43), y SE->NW; main facade y=-3.6."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys; from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'1d5580d7-6286-435c-b161-0cc337eed1f7','version':2,
  'outline':[[-122.3886861,47.6318788],[-122.3886791,47.6318743],[-122.3885925,47.6319368],[-122.388578,47.6319276],[-122.38856,47.6319403],[-122.3885433,47.6319526],[-122.3885569,47.6319612],[-122.3884722,47.6320222],[-122.3884823,47.6320286],[-122.3884465,47.6320545],[-122.3884523,47.6320582],[-122.3885561,47.6321236],[-122.3886018,47.6320906],[-122.3885824,47.6320784],[-122.3887758,47.6319389],[-122.3887686,47.6319343],[-122.3887992,47.6319122],[-122.3887141,47.6318586],[-122.3886861,47.6318788]]},
]
footprints.use(FOOTPRINTS)
REF="13000016"; GERS="1d5580d7-6286-435c-b161-0cc337eed1f7"
f=Frame(GERS,43)
EAVE=6.9; PEAK=10.3
f.walls_rect(-11.9,10.4,-3.6,6.7,EAVE)                       # main block
f.gable_roof(-11.9,10.4,-3.6,6.7,EAVE,PEAK,axis="x",over=0.35)
# west sunroom wing + east kitchen/sunroom wing, flat roofs with balustrade
f.walls_rect(-15.2,-11.9,-2.7,5.9,3.9)
f.walls_rect(10.4,14.4,-2.6,8.6,3.9)
for x0,x1,y0,y1 in ((-15.2,-11.9,-2.7,5.9),(10.4,14.4,-2.6,8.6)):
    f.flat_roof(x0-0.15,x1+0.15,y0-0.15,y1+0.15,4.05)
    f.box("accent",x0,x1,y0-0.05,y0+0.05,4.05,4.6)         # balustrade rail
    f.shed_roof(x0,x1,y0-0.85,y0,2.95,3.45,low_side="y0",over=0.05,mat="accent")  # awning
# entry vestibule, centre SE, flat copper roof + balustrade + oval windows
f.walls_rect(-1.1,1.6,-5.1,-3.6,3.5,sides=("s","w","e"))
f.flat_roof(-0.95,1.45,-5.25,-3.5,3.5,mat="roof")
f.box("accent",-0.8,1.3,-5.15,-5.05,3.5,4.05)
f.door([-0.8,-5.1],[1.3,-5.1],0.5,1.25,0.35,2.75,transom=True)
for x in (-0.55,1.05): f.column(x,-5.25,0.35,3.3,r=0.13,square=True)  # pilasters
f.disc([-0.8,-5.1],[-0.8,-3.6],0.5,0.62,2.0,ring=True)   # oval side windows
f.disc([1.3,-3.6],[1.3,-5.1],0.5,0.62,2.0,ring=True)
f.steps([-0.8,-5.1],[1.3,-5.1],0.5,2.4,0.35,3)
# SE facade 8/8 windows + black shutters, two floors, flanking entry
for x in (-9.2,-6.0,4.2,7.4):
    for h0,h1 in ((0.95,2.85),(4.15,6.05)):
        f.rect([-11.9,-3.6],[10.4,-3.6],(x+11.9)/22.3,1.25,h0,h1,mullions=2)
        for sx in (x-0.95,x+0.95):
            f.rect([-11.9,-3.6],[10.4,-3.6],(sx+11.9)/22.3,0.5,h0,h1,mat="accent",trim=False,mullions=0)
f.rect([-11.9,-3.6],[10.4,-3.6],(0.25+11.9)/22.3,1.9,4.15,6.05,mullions=3)  # 3-part above entry
# sunroom tall windows: west wing south + west, east wing south + east
for x in (-14.4,-13.5,-12.6):
    f.rect([-15.2,-2.7],[-11.9,-2.7],(x+15.2)/3.3,0.75,0.45,3.15,mullions=1)
for y in (-1.2,1.4,4.0):
    f.rect([-15.2,5.9],[-15.2,-2.7],(5.9-y)/8.6,1.5,0.45,3.15,mullions=2)
for x in (11.2,12.4,13.6):
    f.rect([10.4,-2.6],[14.4,-2.6],(x-10.4)/4,0.85,0.45,3.15,mullions=1)
for y in (0.5,3.5,6.8):
    f.rect([14.4,-2.6],[14.4,8.6],(y+2.6)/11.2,1.4,0.7,2.9,mullions=2)
# gable-end brick chimneys + quarter-round windows + shutters
f.chimney(-12.35,1.55,0,11.1,w=0.8,d=1.5,mat="roof")
f.chimney(10.85,1.55,0,11.1,w=0.8,d=1.5,mat="roof")
for y in (-0.6,3.7):
    f.disc([-11.9,6.7],[-11.9,-3.6],(6.7-y)/10.3,0.95,7.9,ring=True)
    f.disc([10.4,-3.6],[10.4,6.7],(y+3.6)/10.3,0.95,7.9,ring=True)
for y in (-1.8,4.9):
    for h0,h1 in ((0.95,2.85),(4.15,6.05)):
        f.rect([-11.9,6.7],[-11.9,-3.6],(6.7-y)/10.3,1.15,h0,h1,mullions=2)
# rear NW: shed dormer, formal + service entries, windows
f.wall([4.0,6.55],[-6.0,6.55],9.15,h0=6.9)
f.shed_roof(-6.0,4.0,2.2,6.55,9.75,9.15,low_side="y1",over=0.2)
for x in (-4.2,-1.0,2.2):
    f.rect([4.0,6.55],[-6.0,6.55],(4.0-x)/10,1.5,7.35,8.75,mullions=2)
f.door([10.4,6.7],[-11.9,6.7],(10.4-0.25)/22.3,1.25,0.3,2.7,transom=False)
f.steps([10.4,6.7],[-11.9,6.7],(10.4-0.25)/22.3,2.2,0.3,3)
f.door([10.4,6.7],[-11.9,6.7],(10.4-3.4)/22.3,1.0,0.3,2.5,transom=False)
for x in (-9.2,-6.0,6.2,8.8):
    for h0,h1 in ((0.95,2.85),(4.15,6.05)):
        f.rect([10.4,6.7],[-11.9,6.7],(10.4-x)/22.3,1.2,h0,h1,mullions=2)
f.finish(REF,"Admiral's House, 13th Naval District",GERS,(0.92,0.90,0.86),
         (0.30,0.30,0.31),(0.08,0.08,0.09),6.9,10.3,
         "2.5 stories; eave/peak from S7 floors + photo proportion, Overture ML height 6.11m near eave",
         texture="stucco")
