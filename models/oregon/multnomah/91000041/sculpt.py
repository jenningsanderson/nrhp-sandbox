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
 {'gersId':'7f4d2f47-8168-452f-8b69-217d53559846','version':1,
  'outline':[[-122.6928607,45.5262561],[-122.6930585,45.5262527],[-122.6930581,45.5262417],[-122.6930537,45.5261162],[-122.6930494,45.5259951],[-122.6929655,45.5259965],[-122.692966,45.5260115],[-122.6926293,45.5260173],[-122.6926282,45.5259856],[-122.6925081,45.5259876],[-122.6925127,45.5261181],[-122.6925177,45.5262592],[-122.6927068,45.5262559],[-122.6927045,45.5261886],[-122.6926903,45.5261888],[-122.6926891,45.5261553],[-122.6927806,45.5261537],[-122.6928722,45.5261521],[-122.6928733,45.5261831],[-122.6928582,45.5261833],[-122.6928607,45.5262561]]},
]
footprints.use(FOOTPRINTS, name='Biltmore Apartments')
from _oregon_helpers import T
from _oregon_tranche1_helpers import panels
from _oregon_finish import finish
REF="91000041"; AZ=185
# Evidence: Text Sec.7 read + Photos viewed (NE corner, east, north court,
# cornice detail). Biltmore Apartments 1924 Mediterranean, stuccoed concrete
# light gray, 100x150ft site long on Glisan (north), entry court 40x40ft
# north centre, narrower rear court, base medallions, belt course every
# floor with medallions, cast-stone panels corner bays + entry court,
# bracketed cornice + red metal tile roof below parapet, wood 6-over-1
# sash groups of 2-3 (centre 10-over-1), entrance 6 brick steps to 1-story
# vestibule projection metal tile roof arched glazed door. Footprint U
# court north exactly; 5 floors.
b=B(REF, wall=(0.80,0.79,0.75), roof=(0.58,0.30,0.22), trim=(0.90,0.88,0.82),
    accent=(0.62,0.55,0.45))
b.colors.update({"glass":(0.32,0.40,0.44),"brick":(0.55,0.37,0.30)})
EAVE=16.8
b.walls(EAVE,mat="wall")
b.walls(1.0,0.0,mat="accent")                         # projecting base
t0=T(b,0,0,0)  # segmented red-tile roof: south block + wings, court open
t0.slab(1.5,-7.6,42.5,14.6,EAVE-0.45,mat="roof")
t0.slab(-12.4,6.2,15.2,13.4,EAVE-0.45,mat="roof")
t0.slab(15.0,6.2,15.4,13.6,EAVE-0.45,mat="roof")
b.walls(EAVE+0.05,EAVE-0.55,mat="wall",pts=b._offset(0.18))  # parapet
for fl in range(1,5):                                 # belt course every floor
    h=1.0+fl*3.15
    b.walls(h+0.30,h,mat="trim",pts=b._offset(0.10))
b.walls(EAVE+0.15,EAVE-0.75,mat="trim",pts=b._offset(0.22))  # bracketed cornice
# windows by edge: south long edge7, east edge10/11, west edge3, court edges
for fl in range(5):
    h0=1.55+fl*3.15; h1=h0+1.85
    if fl==4: h0,h1=14.35,16.05
    panels(b,6,9,h0,h1,w=1.15); panels(b,8,3,h0,h1,w=1.15)    # south
    panels(b,9,5,h0,h1,w=1.15); panels(b,10,5,h0,h1,w=1.15)   # east
    panels(b,2,5,h0,h1,w=1.15); panels(b,3,5,h0,h1,w=1.15)    # west
    panels(b,0,5,h0,h1,w=1.15)        # north-west wing front
    panels(b,11,5,h0,h1,w=1.15)       # north-east wing front
    panels(b,15,3,h0,h1,w=1.1); panels(b,16,3,h0,h1,w=1.1)    # court back
    panels(b,19,3,h0,h1,w=1.1)        # court west inner
    panels(b,12,3,h0,h1,w=1.1)        # court east inner
# cast-stone vertical panels at corner bays + court corners
t=T(b,0,0,0)
for x,y in [(-19.7,12.2),(22.4,12.9),(-19.5,-15.8),(22.7,-16.7),(-5.4,4.6),(7.7,5.2)]:
    t.box(x,y,1.0,EAVE-0.8,1.1,1.1,"trim")
# entrance vestibule centre court back (y~1.35): 1-story, tile roof, arch door
t.box(1.0,2.6,0,3.6,4.6,2.6,"wall")
t.hip(1.0,2.6,5.0,3.0,3.6,4.7,over=0.3)
t.panel(1.0,3.92,0,1,0.35,3.15,w=1.9,arch=True,mat="door")
for dx in (-1.7,1.7): t.panel(1.0+dx,3.92,0,1,0.9,3.0,w=0.8,arch=True)
for k in range(3): t.slab(1.0,4.6+k*0.55,3.6-k*0.5,0.6,0.42-k*0.13,mat="brick")
finish(b,EAVE,EAVE+0.15,
 ["Text Sec.7: 1924 Mediterranean stucco apartments 100x150ft, 40x40ft north entry court + rear court, base/belt-course medallions every floor, cast-stone corner/court panels, bracketed cornice red metal tile roof, 6-over-1 sash groups 2-3, 1-story vestibule arched glazed door up brick steps",
  "Photos viewed: light stucco 5-story U block, regular grouped sash, deep cornice, court entrance"],
 ["Medallions/brackets simplified to belt/cornice bands; sash muntins not modelled; rear court simplified to south facade rhythm",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 16.8m 5 floors from photos/text; no Overture height")
