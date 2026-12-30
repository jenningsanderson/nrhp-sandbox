#!/usr/bin/env python3
"""1600 East John Street Apartments / Anhalt Building (1930-31) — manual sculpt.
Evidence: S7 read (U plan 120x72ft around 46x42ft south entry courtyard,
3 stories, clinker brick + stucco/half-timber, cast-stone trim, leaded
multipane casements, soldier-brick headers, steep variable gable/hip roofs,
3-story conical-roof entry turret at west courtyard corner with Gothic
pointed-arch door + 3-unit pointed-arch window above, half-timbered 3rd
story on courtyard north wing, west wing symmetric 38ft hip-roof facade,
east wing tall gabled bay with bowed bargeboards + 2nd-floor wood balcony +
recessed 3rd story under shed roof, central chimney on courtyard axis)
+ Text-PDF Figs viewed (1949 photo, courtyard/turret, all elevations,
elevation drawings p.55). Separate Photos PDF not digitized (placeholder).
Footprint outer 36.6x22.5m matches 120x72ft but fills courtyard: U sculpted
inside it, court empty (mismatch flagged). Local x E, y N; south y=-15.5."""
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
 {'gersId':'5e518202-d10c-4cef-8ab6-9a9742d85f2d','version':2,
  'outline':[[-122.312554,47.62166],[-122.3125497,47.6215652],[-122.312062,47.6215668],[-122.3120639,47.6217707],[-122.3121027,47.6217705],[-122.312103,47.6217932],[-122.312194,47.6217928],[-122.3121935,47.6217424],[-122.3125351,47.6217409],[-122.3125344,47.6216601],[-122.312554,47.62166]]},
]
footprints.use(FOOTPRINTS)
REF="13000278"; GERS="5e518202-d10c-4cef-8ab6-9a9742d85f2d"
f=Frame(GERS,90)
EAVE=9.3
f.walls_rect(-19.5,-7,-15.5,6.5,EAVE)       # west wing
f.walls_rect(7,17,-15.5,6.5,EAVE)           # east wing
f.walls_rect(-7,7,-2.7,6.5,EAVE,sides=("s","n"))  # north wing (court face s)
f.hip_roof(-19.5,-7,-15.5,6.5,EAVE,13.9,5.5)      # west Norman hip
f.gable_roof(-7,7,-2.7,6.5,EAVE,13.3,axis="x")    # north wing
f.gable_roof(7,11.6,-15.5,6.5,9.9,13.7,axis="y")  # east tall gabled bay
f.hip_roof(11.6,17,-15.5,6.5,8.6,12.2,4.0)        # east recessed/shed mass
f.chimney(0,1.9,11.5,14.6,w=1.1,d=0.8)            # courtyard-axis chimney
floors=[(1.1,2.8),(4.1,5.8),(7.1,8.8)]
def wins(a,b,ts,w=1.5):
    for t in ts:
        for h0,h1 in floors: f.rect(a,b,t,w,h0,h1,mullions=2)
# south facades: west wing double/single/double; east wing tall bay + balcony bay
wins([-19.5,-15.5],[-7,-15.5],[0.14,0.30,0.50,0.70,0.86],1.4)
for h0,h1 in floors: f.rect([7,-15.5],[17,-15.5],0.23,1.9,h0,h1+ (0.9 if h0>7 else 0),mullions=2)
wins([7,-15.5],[17,-15.5],[0.62,0.86],1.6)
f.box("accent",12.2,15.8,-16.5,-15.4,3.9,4.15)   # Tudor wood balcony slab
f.box("accent",12.2,15.8,-16.5,-16.3,4.15,5.1)   # balcony rail
# courtyard: north wing half-timber 3rd story + two 4-division groups/floor
f.strip([-7,-2.7],[7,-2.7],6.9,9.3,"trim",0.10)
for x in range(-6,7,2): f.strip([x,-2.7],[x+0.28,-2.7],6.9,9.3,"accent",0.16)
wins([-7,-2.7],[7,-2.7],[0.25,0.75],3.2)
wins([-7,-15.5],[-7,-2.7],[0.25,0.55,0.85],1.7)   # west court face (east-facing)
wins([7,-2.7],[7,-15.5],[0.2,0.55,0.85],1.7)      # east court face
# outer west / east / north elevations
wins([-19.5,6.5],[-19.5,-15.5],[0.18,0.42,0.66,0.88],1.8)
wins([17,-15.5],[17,6.5],[0.16,0.40,0.64,0.86],1.8)
wins([17,6.5],[-19.5,6.5],[0.08,0.22,0.36,0.50,0.64,0.78,0.92],1.7)
f.door([17,6.5],[-19.5,6.5],0.95,1.0,0.0,2.3,transom=False)  # north egress
# secondary stair door, east courtyard re-entrant corner
f.door([-7,-15.5],[-7,-2.7],0.93,1.1,0.0,2.5,transom=False)
# entry turret at west courtyard corner: cylinder, stucco eave band, cone roof
f.cylinder(-7,-2.7,0,9.7,2.35,mat="wall",seg=18)
f.cylinder(-7,-2.7,8.9,9.7,2.45,mat="trim",seg=18)
f.cylinder(-7,-2.7,9.7,14.2,2.65,mat="roof",seg=18,r_top=0.08)
T=[[-8.6,-4.6],[-5.4,-4.6]]  # south face plane of turret for openings
f.arch(T[0],T[1],0.5,1.5,0.35,3.1)                 # Gothic entry
f.door(T[0],T[1],0.5,1.15,0.35,2.6,transom=False)
for t in (0.28,0.5,0.72): f.arch(T[0],T[1],t,0.55,4.3,6.1)  # 3-unit pointed arch
f.rect(T[0],T[1],0.5,0.8,7.3,8.7)                  # diamond-leaded casement
f.steps(T[0],T[1],0.5,2.6,0.35,3)
# brick eave brackets suggestion: dark strip under eaves south
f.strip([-19.5,-15.5],[17,-15.5],8.95,9.3,"accent",0.12)
f.finish(REF,"1600 East John Street Apartments",GERS,(0.48,0.26,0.20),(0.36,0.31,0.27),
         (0.12,0.10,0.09),9.3,14.2,
         "3 stories at 8ft4 + steep roofs from S7/photos; Overture ML height 5.77m rejected as below eave",
         texture="brick")
