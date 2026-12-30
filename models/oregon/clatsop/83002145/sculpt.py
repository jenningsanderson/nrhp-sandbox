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
 {'gersId':'226a9db6-ea95-49a7-8513-2fc1b709da88','version':2,
  'outline':[[-123.8353922,46.1885997],[-123.8356076,46.1886031],[-123.835611,46.1884972],[-123.8353956,46.1884939],[-123.8353922,46.1885997]]},
]
footprints.use(FOOTPRINTS, name='Clatsop County Jail (Old)')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='83002145'; AZ=145
# Clatsop County Jail (Old), Astoria — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Classical 2st reinforced concrete stucco 35x51ft axis E-W, east front 3 bays centre entrance, side elevations 5 bays, 29 barred 6-over-6 double-hung, corner pilasters block capitals, full Roman Doric entablature false pediment entrance, dentil cornice stepped parapet; photos south+east stucco temple-form barred windows
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.4, 0.38, 0.35),trim=(0.9, 0.87, 0.8),accent=(0.45, 0.42, 0.38))
EAVE=7.4; TOTAL=8.3; FRONT=3  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.9)
pediment_front(b,FRONT,EAVE,TOTAL,width_frac=0.34)
band(b,3.85,4.17,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): false pediment is only over centre entrance bay with stepped parapet behind (Sec7/photo); pediment narrowed, parapet raised, corner pilasters added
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
for _t in (0.04,0.96):
 _x,_y=_front_pt(_t,0.16); b.box('trim',_x,_y,0,EAVE,0.65,0.22,yaw=_yaw)
AZ=54  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Classical 2st reinforced concrete stucco 35x51ft axis E-W, east front 3 bays centre entrance, side elevations 5 bays, 29 barred 6-over-6 double-hung, corner pilasters block capitals, full Roman Doric entablature false pediment entrance, dentil cornice stepped parapet; photos south+east stucco temple-form barred windows', 'Queue footprint 196m2 height 7.115413665771484 score 72.2 front edge 3 (az 90)'],['Bars/pilasters schematic', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
