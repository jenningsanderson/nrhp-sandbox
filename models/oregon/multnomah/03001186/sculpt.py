# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e6413ca8-3310-420a-a360-1d492db0de27','version':1,
  'outline':[[-122.7523042,45.589216],[-122.7523755,45.5892391],[-122.7524183,45.5891743],[-122.7523349,45.5891473],[-122.7523009,45.5891989],[-122.7522848,45.5891888],[-122.7522609,45.5891912],[-122.7521959,45.5892424],[-122.7522378,45.5892684],[-122.7523042,45.589216]]},
]
footprints.use(FOOTPRINTS, name='St. Johns Signal Tower Gas Station')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="03001186"; AZ=125  # indep: N+E front (photos 1/3), office/canopy corner
# Text S7 detailed: 1939 Art Moderne steel/sheet-metal, cream, Signal green doors,
# black+orange stripes; 22x25ft lubrication garage ~14ft, octagon office sides5ft
# glass over 30in metal, 18in band, canopy 20x12ft to pump island on single pole,
# stepped octagon tiers, octagonal tower +13ft w/ SIGNAL vertical letters,
# ziggurat 5 stepped rings orange/black, garage door 12x10ft SE, plate glass NE.
# Photos: cream volumes, glass octagon, flat canopy, tall narrow tower.
b=B(REF, wall=(0.93,0.90,0.82), roof=(0.82,0.80,0.74), trim=(0.96,0.94,0.88), accent=(0.85,0.42,0.12))
b.colors["door"]=(0.35,0.62,0.38)
b.walls(4.27,mat="wall")                 # lubrication 14ft, footprint-rooted
band(b,0.0,0.28,"accent",0.05)           # black/orange base stripe read as orange
band(b,4.27,4.55,"trim",0.10)
b.flat_roof(4.27,mat="roof",overhang=0.02)  # indep: close open flat roof
# octagon office at east footprint bulge ~(4.5,2.5): glass over metal base
ox,oy=4.6,2.6
prism(b,ox,oy,2.55,0,0.76,mat="wall",n=8,phase=0.39)
prism(b,ox,oy,2.55,0.76,3.05,mat="glass",n=8,phase=0.39)
prism(b,ox,oy,2.68,3.05,3.55,mat="trim",n=8,phase=0.39)   # 18in band
b.box("door",ox+1.9,oy+1.9,0,2.4,1.5,0.14,yaw=0.785)
# stepped tiers + tower
prism(b,ox,oy,2.45,3.55,4.45,mat="wall",n=8,phase=0.39)
prism(b,ox,oy,1.65,4.45,5.35,mat="wall",n=8,phase=0.39)
prism(b,ox,oy,0.95,5.35,9.3,mat="wall",n=8,phase=0.39)    # tower +13ft over office approx
# INDEP REVIEW FIX: photos show a dark SIGNAL panel on the tower front facet
# (render2: orange blocks on side edge), dark canopy fascia, glass garage door.
b.colors["sign"]=(0.12,0.14,0.13)
b.box("sign",ox+0.82,oy+0.82,5.45,9.25,0.85,0.16,yaw=0.785)
for k in range(6):
    b.box("accent",ox+0.92,oy+0.92,5.7+k*0.58,6.12+k*0.58,0.55,0.14,yaw=0.785)
for k,r in enumerate([0.95,0.82,0.68,0.54,0.40]):          # ziggurat rings alt orange/black(accent/roof)
    prism(b,ox,oy,r,9.3+k*0.17,9.47+k*0.17,mat=("accent" if k%2==0 else "roof"),n=16)
# canopy to pump island NE, single pole (text 20x12ft; not in footprint)
cx,cy=ox+3.4,oy+3.4
b.box("sign",cx,cy,3.05,3.55,6.1,3.7,yaw=0.785)  # dark canopy fascia/slab (photo1)
b.box("trim",cx,cy,3.55,3.68,6.1,3.7,yaw=0.785)
b.box("accent",cx+1.55,cy+1.55,0,3.05,0.30,0.30)
b.box("stone",cx+1.55,cy+1.55,0,0.35,2.6,0.9,yaw=0.785)      # pump island
# lubrication glass NE edges 0/8, garage door SE edge3, small windows SW edge2
panels(b,0,3,0.8,3.2,w=1.4); panels(b,8,3,0.8,3.2,w=1.4)
panels(b,3,1,0.05,3.05,w=3.4,mat="glass")  # glass garage door (photo1)
panels(b,3,3,0.4,2.9,w=0.55,mat="trim")
panels(b,2,3,1.6,2.3,w=0.65)
panels(b,1,2,0.8,3.0,w=1.5)
finish(b,4.27,10.15,
 ["Text S7: Art Moderne cream sheet-metal, lube 22x25ft 14ft, octagon office 5ft sides glass/30in metal, canopy 20x12ft single pole pump island, stepped tiers, tower+13ft SIGNAL letters, ziggurat 5 rings orange/black, garage 12x10 SE, green doors, orange/black stripes",
  "Photos viewed: cream glass octagon, flat canopy, narrow tower, garage door left"],
 ["Canopy/pump island added from text dims (absent footprint); tower total estimated office+tiers+13ft; Overture height4.0 is lube roof only",
  "SIGNAL lettering as orange blocks, no text geometry"],
 az=AZ,height_note="Lube 14ft text; tower top ~10.2 estimated; Overture4.0")
