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
 {'gersId':'f4b6eb0f-4929-4ff9-a849-a64f0a119c4c','version':1,
  'outline':[[-122.6672999,45.5659481],[-122.6671194,45.5659475],[-122.6671189,45.5660373],[-122.6672994,45.5660379],[-122.6672999,45.5659481]]},
]
footprints.use(FOOTPRINTS, name='Bruening, Henry C. and Wilhemina, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="04001264"; AZ=125
# Evidence: Text Sec.7 read + Photos viewed (east front, entry steps, south,
# west sleeping porch). Bruening House Craftsman foursquare 2 stories +
# basement/half attic, 28ft front x 38ft side excl porch, lap siding,
# hip roof 2 hipped dormers E/W extensive eaves rafter tails, front porch
# full width 8ft deep shed roof end gable over steps, square columns stone
# bases turned balusters lattice, leaded windows, broad south pressed-brick
# chimney + narrow north chimney, sleeping porch 2nd, N/S projections shed.
# Footprint rect 14.1x10 includes porch east strip.
b=B(REF, wall=(0.74,0.68,0.57), roof=(0.42,0.40,0.37), trim=(0.92,0.89,0.82),
    accent=(0.50,0.40,0.30))
b.colors.update({"brick":(0.68,0.55,0.44),"glass":(0.36,0.44,0.45),
                 "stone":(0.70,0.66,0.58)})
t=T(b,-0.6,1.0,0)
SU,SV=11.4,8.6; EAVE,RIDGE=7.1,10.3
t.walls(0,0,SU,SV,0.85,mat="stone")
t.walls(0,0,SU,SV,EAVE,0.85,mat="wall")
t.hip(0,0,SU,SV,EAVE,RIDGE,over=0.8)
for sgn in (1,-1):  # hipped dormers east/west
    t.box(sgn*(SU/2-0.75),0,EAVE+0.35,EAVE+1.85,1.7,2.6,"wall")
    t.panel(sgn*(SU/2+0.12),0,sgn,0,EAVE+0.6,EAVE+1.65,w=1.5)
    t.hip(sgn*(SU/2-0.75),0,2.0,3.0,EAVE+1.85,EAVE+2.65,over=0.25)
for x in range(-52,53,8):  # rafter tails east/west eaves
    t.box(SU/2+0.72,x/10,EAVE-0.32,EAVE-0.05,0.55,0.16,"accent")
    t.box(-SU/2-0.72,x/10,EAVE-0.32,EAVE-0.05,0.55,0.16,"accent")
# front porch east full width, shed roof + end gable over steps
px=SU/2+1.25
t.slab(px,0,2.7,SV+0.5,0.8,mat="stone")
t.slab(px,0,2.95,SV+0.8,3.95,mat="roof",thick=0.18)
t.gable(px,0,2.9,3.4,3.95,5.05,axis="u",over=0.25,gable_mat="wall")
for y in (-4.1,0,4.1):
    t.box(px+1.15,y,0.8,1.65,0.72,0.72,"stone")
    t.box(px+1.15,y,1.65,3.9,0.42,0.42,"trim")
t.box(px+1.15,-2.05,1.0,1.85,0.12,3.6,"trim"); t.box(px+1.15,2.05,1.0,1.85,0.12,3.6,"trim")
for k in range(3): t.slab(px+1.85+k*0.5,0,0.55,2.6,0.68-k*0.22,mat="stone")
t.panel(SU/2,0,1,0,0.8,3.65,w=1.25,mat="door")
for dy in (-1.0,1.0): t.panel(SU/2,dy,1,0,1.15,3.5,w=0.48)
for y in (-3.1,3.1):
    t.panel(SU/2,y,1,0,1.25,3.5,w=1.35); t.panel(SU/2,y,1,0,4.7,6.7,w=1.2)
t.panel(SU/2,0,1,0,4.7,6.7,w=1.2)
# N/S projections shed roofs + windows; sleeping porch west 2nd
for sgn in (1,-1):
    t.box(0.6,sgn*(SV/2+0.55),0.85,4.4,4.6,1.3,"wall")
    t.slab(0.6,sgn*(SV/2+0.65),5.0,1.7,4.65,mat="roof",thick=0.16)
    t.panel(0.6,sgn*(SV/2+1.22),0,sgn,1.25,3.6,w=2.2)
    for x in (-3.8,4.2):
        t.panel(x,sgn*SV/2,0,sgn,1.25,3.5,w=1.1); t.panel(x,sgn*SV/2,0,sgn,4.7,6.7,w=1.1)
t.box(-SU/2-0.85,1.2,4.35,7.0,1.9,4.0,"wall")          # sleeping porch
t.panel(-SU/2-1.82,1.2,-1,0,4.9,6.75,w=3.0)
t.slab(-SU/2-0.85,1.2,2.3,4.4,7.25,mat="roof",thick=0.16)
t.panel(-SU/2,-2.8,-1,0,1.25,3.5,w=1.1); t.panel(-SU/2,-2.8,-1,0,0.85,3.4,w=1.05,mat="door")
# chimneys: broad south end-wall beveled + narrow north
t.box(-1.8,-SV/2-0.4,0,9.9,1.55,0.9,"brick")
t.box(-1.8,-SV/2-0.32,7.4,9.9,1.2,0.72,"brick")
t.box(2.6,SV/2-0.7,8.4,10.9,0.62,0.62,"brick")
finish(b,EAVE,11.2,
 ["Text Sec.7: Craftsman foursquare 2st 28x38ft lap siding, hip roof hipped dormers E/W rafter tails, full-width east porch shed+end gable square columns stone bases, leaded windows, broad south/narrow north brick chimneys, sleeping porch",
  "Photos viewed: hip-roof lap house, deep front porch, entry steps, west sleeping porch"],
 ["Garage SW lot excluded (separate, not in footprint); balusters as rail bands",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 7.1m/ridge 10.3m; Overture heightM 9.9")
