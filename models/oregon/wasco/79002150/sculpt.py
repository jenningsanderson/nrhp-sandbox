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
 {'gersId':'74b91205-5c87-4794-a183-c7545b8f63e9','version':2,
  'outline':[[-120.7528022,45.0037359],[-120.7530627,45.0037342],[-120.7530614,45.0036357],[-120.7526562,45.0036383],[-120.7526599,45.0039205],[-120.7528046,45.0039196],[-120.7528022,45.0037359]]},
]
footprints.use(FOOTPRINTS, name='Columbia Southern Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="79002150"; AZ=35
# Text/photos: 1900-02 late commercial Italianate, L-shaped 2-story brick,
# equal wings 30x100ft on 4th/E Sts (footprint L: east wing 11.7x31.2,
# south wing 32x10.8), round-arch transomed ground openings, segmental-arch
# 2nd windows 1/1 sash, main double-leaf entry in truncated SE corner,
# wrap-around wood porch w/ deck+railing sheltering entry+first 2 bays each
# facade, chamfered posts/brackets, brick quoins, corbelled belt courses at
# top of each story, patterned corbelled parapet, brick stove flues on
# parapet, built-up flat roof, 13ft ceilings.
b=B(REF, wall=(0.58,0.34,0.26), roof=(0.38,0.34,0.30), trim=(0.72,0.50,0.40), accent=(0.50,0.29,0.22))
b.colors["brick"]=(0.55,0.32,0.25)
b.walls(8.4,mat="wall")
band(b,4.05,4.4,"trim",0.12)            # corbelled belt, story 1
band(b,8.05,8.45,"trim",0.14)           # corbelled belt, story 2
band(b,8.45,9.05,"accent",0.10)         # patterned parapet
b.flat_roof(8.55,overhang=0.05)
# quoins at outer corners
for x,y in [(14.0,-13.4),(13.9,17.6),(-17.7,-13.6),(-17.8,-2.9),(2.5,17.6)]:
    b.box("trim",x,y,0,8.4,0.65,0.65)
# openings: south e2 + east e3 principal; others regular
panels(b,2,10,0.75,3.55,w=1.25,arch=True)
panels(b,2,10,5.0,7.55,w=1.05,arch=True)
panels(b,3,10,0.75,3.55,w=1.25,arch=True)
panels(b,3,10,5.0,7.55,w=1.05,arch=True)
panels(b,0,7,0.9,3.4,w=1.1,arch=True); panels(b,0,7,5.0,7.5,w=1.0,arch=True)
panels(b,5,7,0.9,3.4,w=1.1,arch=True); panels(b,5,7,5.0,7.5,w=1.0,arch=True)
panels(b,4,4,5.0,7.5,w=1.0,arch=True); panels(b,1,4,5.0,7.5,w=1.0,arch=True)
# wrap porch SE: deck slab at 3.75 + posts + railing, south run x1..14.2,
# east run y-13.5..-1.5 (entry + first two bays each facade, photo)
b.colors["porch"]=(0.88,0.85,0.80)
b.box("porch",7.6,-14.55,3.32,3.80,13.4,2.1)   # indep review: deep white deck fascia (photos 1,3)
b.box("porch",15.15,-7.5,3.32,3.80,2.1,12.4)
b.box("porch",7.6,-15.55,4.42,4.58,13.4,0.10)   # deck top rail south
b.box("porch",16.15,-7.5,4.42,4.58,0.10,12.4)   # deck top rail east
b.box("porch",7.6,-15.55,3.95,4.05,13.4,0.07); b.box("porch",16.15,-7.5,3.95,4.05,0.07,12.4)  # mid rails
for _x in [1.2+i*0.92 for i in range(15)]: b.box("porch",_x,-15.55,3.80,4.42,0.07,0.07)  # balusters
for _y in [-13.2+i*0.92 for i in range(14)]: b.box("porch",16.15,_y,3.80,4.42,0.07,0.07)
for x in [1.2,4.4,7.6,10.8,14.0]:
    b.box("porch",x,-15.45,0,3.55,0.34,0.34)  # indep review: stouter chamfered posts
    b.box("porch",x,-15.45,3.05,3.55,0.55,0.14)  # bracket capital
for y in [-13.2,-10.0,-6.8,-3.6,-1.6]:
    b.box("porch",16.05,y,0,3.55,0.34,0.34)
    b.box("porch",16.05,y,3.05,3.55,0.14,0.55)
# truncated-corner main entry: diagonal double door at SE corner
b.box("door",14.25,-13.65,0.05,3.3,1.9,0.18,yaw=math.pi/4)
b.box("glass",14.32,-13.72,2.55,3.45,1.7,0.16,yaw=math.pi/4)  # fanlight transom
# brick stove flues along parapet (photo row of small stacks)
for x in range(-14,14,6): b.box("brick",x,-13.15,8.7,9.55,0.58,0.58)  # indep review: photo flue count/height
for y in range(-9,17,6): b.box("brick",13.65,y,8.7,9.55,0.58,0.58)
finish(b,8.4,9.55,
 ["Text: L-shaped 2-story brick Italianate, 30x100ft wings, round-arch ground/segmental 2nd openings, truncated-corner entry, wrap porch w/ deck+railing over entry+2 bays each facade, quoins, corbelled belts+parapet, stove flues, flat built-up roof, 13ft ceilings",
  "Photos 1-3 viewed: SE corner porch/deck, regular arched bays south+east, parapet flues, painted sign gable end"],
 ["Footprint wings ~11m wide vs text 9.1m (30ft) - rooted in Overture footprint as-is; corner truncation small in footprint, entry modelled diagonal at corner",
  "Later south shopfront (post-1920) not separately modelled"],
 az=AZ, height_note="Overture heightM 7.22 low vs 2x13ft ceilings+parapet; eave 8.4/parapet 9.05/flues 9.85 from text+photos")
