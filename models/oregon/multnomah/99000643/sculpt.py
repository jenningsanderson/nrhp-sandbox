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
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'602ea638-1afb-4646-9dd7-79a98742e2b7','version':1,
  'outline':[[-122.6629591,45.5603211],[-122.6631089,45.5603215],[-122.6631094,45.5602325],[-122.6628956,45.5602319],[-122.6628952,45.560291],[-122.6629593,45.5602912],[-122.6629591,45.5603211]]},
]
footprints.use(FOOTPRINTS, name='Bramhall, Jennie, House')
from _oregon_helpers import T
from _oregon_tranche1_helpers import cone, prism
from _oregon_finish import finish
REF="99000643"; AZ=125
# Evidence: Text Sec.7 read + Photos viewed (east main facade, concrete bay
# detail, arched basement window, turret). Bramhall House 1908-09 Queen Anne
# cast concrete block 2.5 stories, natural gray block black window frames,
# bellcast crossed-gable steep roof cedar gables asphalt, dormers modillions
# dentils wreath course, 2-story bays N/S/E, east portico 6 Ionic pillars
# curved porch balustrade wrap N/E/S + 2nd porch French doors, 3-level
# turret NE 3 windows/level conical roof black pinnacle, concrete chimney.
# Footprint L main + NW block; turret at NE corner of east facade.
b=B(REF, wall=(0.62,0.60,0.57), roof=(0.36,0.33,0.30), trim=(0.78,0.76,0.72),
    accent=(0.16,0.16,0.16))
b.colors.update({"glass":(0.32,0.40,0.44),"shingle":(0.55,0.47,0.38)})
t=T(b,-1.4,-1.2,0)
SU,SV=16.4,9.8; EAVE,RIDGE=7.6,12.2
t.walls(0,0,SU,SV,EAVE,mat="wall")
t.walls(0,0,SU,SV,1.15,mat="trim")
# bellcast crossed gables: main E-W + cross N-S at east bay
t.gable(0,0,SU,SV,EAVE,RIDGE,axis="u",over=0.65,gable_mat="shingle")
t.box(4.6,0,EAVE-0.4,RIDGE-1.9,5.6,SV+0.4,"wall")
t.gable(4.6,0,5.6,SV+0.4,RIDGE-1.9,RIDGE+0.15,axis="v",over=0.55,gable_mat="wall")
t.box(0,SV/2+0.1,EAVE-0.55,EAVE-0.2,SU+0.3,0.26,"trim")   # dentil/crown course
t.box(0,-SV/2-0.1,EAVE-0.55,EAVE-0.2,SU+0.3,0.26,"trim")
t.box(SU/2+0.1,0,EAVE-0.55,EAVE-0.2,0.26,SV+0.3,"trim")
# NW footprint block lower
w=T(b,-5.9,2.1,0)
w.walls(0,0,7.6,3.4,6.6,mat="wall"); w.gable(0,0,7.6,3.4,6.6,9.2,axis="u",over=0.4,gable_mat="shingle")
# turret NE: 3 levels, conical roof, pinnacle, 3 windows/level
tx,ty=SU/2-0.4,SV/2-0.4
p=t.pt(tx,ty); prism(b,p[0],p[1],2.05,0,10.1,mat="wall",n=12)
cone(b,p[0],p[1],2.45,10.1,13.4,mat="roof",n=12)
t.box(tx,ty,13.2,14.25,0.16,0.16,"accent")
for h0,h1 in [(1.5,3.9),(4.9,7.3),(8.15,9.85)]:
    t.panel(tx+1.95,ty,1,0,h0,h1,w=0.85)
    t.panel(tx,ty+1.95,0,1,h0,h1,w=0.85)
    t.panel(tx+1.38,ty+1.38,1,1,h0,h1,w=0.8)
# east 2-story bay + entry + French doors above; portico curved wrap
t.box(SU/2+0.55,-1.2,1.15,7.2,1.3,5.6,"wall")
t.panel(SU/2+1.22,-1.2,1,0,1.15,4.1,w=1.5,mat="door")
for dy in (-2.05,2.05): t.panel(SU/2+1.22,-1.2+dy,1,0,1.6,4.0,w=1.05)
t.panel(SU/2+1.22,-1.2,1,0,4.85,7.05,w=1.6,mat="door")
for dy in (-2.05,2.05): t.panel(SU/2+1.22,-1.2+dy,1,0,4.95,7.0,w=1.05)
# portico deck east + wrap north/south, Ionic pillars, balustrade
t.slab(SU/2+1.7,-1.2,3.6,10.6,1.15,mat="trim")
t.slab(SU/2+1.7,-1.2,3.8,10.8,4.55,mat="roof",thick=0.2)
for dy in (-4.9,-3.0,-1.0,1.0,3.0,4.9):
    t.box(SU/2+3.25,-1.2+dy,1.15,4.55,0.34,0.34,"trim")
    t.box(SU/2+3.25,-1.2+dy,4.2,4.55,0.52,0.52,"trim")
t.box(SU/2+3.25,-1.2,1.3,2.05,0.14,10.4,"trim")
t.slab(2.0,SV/2+1.0,11.0,2.2,1.15,mat="trim"); t.slab(2.0,-SV/2-1.0,11.0,2.2,1.15,mat="trim")
# bays north/south + sash + arched basement windows east/north
for sgn in (1,-1):
    t.box(-1.5,sgn*(SV/2+0.55),1.15,7.2,4.6,1.3,"wall")
    t.panel(-1.5,sgn*(SV/2+1.22),0,sgn,1.6,4.0,w=2.6)
    t.panel(-1.5,sgn*(SV/2+1.22),0,sgn,4.95,7.0,w=2.6)
    for x in (-6.6,3.4,6.6):
        t.panel(x,sgn*SV/2,0,sgn,1.6,4.0,w=1.05); t.panel(x,sgn*SV/2,0,sgn,4.95,7.0,w=1.05)
    for x in (-5.5,-1.5,2.5): t.panel(x,sgn*SV/2,0,sgn,0.25,1.05,w=0.8,arch=True)
for y in (-3.4,0,3.4): t.panel(-SU/2,y,-1,0,1.6,4.0,w=1.05)
# dormers + chimney
for x in (-5.2,0.2):
    t.box(x,SV/2-0.9,EAVE+0.4,EAVE+2.0,1.6,1.8,"shingle")
    t.panel(x,SV/2+0.02,0,1,EAVE+0.65,EAVE+1.8,w=0.9)
    t.gable(x,SV/2-0.9,1.8,2.0,EAVE+2.0,EAVE+2.8,axis="v",over=0.18,gable_mat="shingle")
t.box(1.8,1.6,9.6,13.1,0.9,0.9,"wall")
finish(b,EAVE,14.25,
 ["Text Sec.7: 1908-09 Queen Anne cast concrete block 2.5st gray, bellcast crossed gable, 3-level turret conical black pinnacle, east portico 6 Ionic pillars curved wrap verandah, 2-story bays N/S/E, dentils/modillions, arched basement windows",
  "Photos viewed: gray block house, prominent turret, columned portico, polygonal bay"],
 ["Portico curve simplified to straight east run + wrap decks; wreath course as trim band",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 7.6m/ridge 12.2m steep bellcast; turret pinnacle 14.25m, Overture heightM 13.4")
