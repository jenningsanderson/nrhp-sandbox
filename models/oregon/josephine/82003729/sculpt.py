# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f6e93704-2a0b-4331-8241-5301edce235f','version':1,
  'outline':[[-123.3284128,42.4389459],[-123.328264,42.4391946],[-123.3283516,42.4392232],[-123.3285004,42.4389744],[-123.3284128,42.4389459]]},
]
footprints.use(FOOTPRINTS, name='Kienlen-Harbeck Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='82003729'; AZ=55
# Kienlen-Harbeck Building, Grants Pass — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination Sec7 + Photos viewed (initial 500, retry succeeded): rectangular 24x100ft brick common-bond, principal minor facade north G St cast-iron/galvanized sheet-metal front, square-domed tower curved slopes+iron cresting NW corner, 4 upper bays elongated sash, bracketed cornice/parapet swag, display windows centre entrance, west 5th St facade pilasters/belt courses 8 panels; photos north facade 4 bays storefront square-domed tower NW corner, west elevation pilaster panels
b=B(REF,wall=(0.52, 0.3, 0.23),roof=(0.36, 0.34, 0.33),trim=(0.78, 0.74, 0.66),accent=(0.42, 0.4, 0.38))
EAVE=7.6; TOTAL=8.1; FRONT=1  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,2,EAVE,spacing=2.6,w=0.95,arch=False,storefront=True,win_h=1.55)
tower_corner(b,FRONT,side=1,size=3.0,h=9.6,roof_h=2.4,octagon=False)
# cresting is on tower, not front parapet
# Independent review fix (separate reviewer, did not sculpt): floating front cresting removed; west 5th-St pilaster panels and parapet raised to total height per Sec7/photo (square-domed NW tower retained)
from _oregon_review_helpers import gablet as _gablet, arch_front as _arch, bay as _bay2
def _edge_az(_target):
 _best=None
 for _i,(_a,_c) in enumerate(b.edges()):
  _nn,_L=b.outward(_a,_c); _eaz=math.degrees(math.atan2(_nn[0],_nn[1]))%360
  _d=min(abs(_eaz-_target),360-abs(_eaz-_target))
  if _best is None or _d<_best[0]: _best=(_d,_i)
 return _best[1]
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _front_pt(_t,_off=0):
 return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,EAVE+0.3,TOTAL,'wall',0.22)
for _k in range(8):
 _e=_edge_az(294); _a,_c=b.edges()[_e]; _nn,_L=b.outward(_a,_c); _t=(_k+0.5)/8; b.box('trim',_a[0]+(_c[0]-_a[0])*_t+_nn[0]*0.14,_a[1]+(_c[1]-_a[1])*_t+_nn[1]*0.14,0,EAVE,0.45,0.18,yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]))
AZ=121  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination Sec7 + Photos viewed (initial 500, retry succeeded): rectangular 24x100ft brick common-bond, principal minor facade north G St cast-iron/galvanized sheet-metal front, square-domed tower curved slopes+iron cresting NW corner, 4 upper bays elongated sash, bracketed cornice/parapet swag, display windows centre entrance, west 5th St facade pilasters/belt courses 8 panels; photos north facade 4 bays storefront square-domed tower NW corner, west elevation pilaster panels', 'Queue footprint 238m2 height None score 72.8 front edge 1 (az 0)'],['Cast-iron front ornament schematic; tower dome approximated pyramidal', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
