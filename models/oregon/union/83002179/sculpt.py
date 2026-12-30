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
 {'gersId':'105037a5-7789-4b05-b6e8-e47890b7550f','version':2,
  'outline':[[-118.092912,45.32824],[-118.092098,45.327746],[-118.091811,45.32798],[-118.092626,45.328474],[-118.092912,45.32824]]},
]
footprints.use(FOOTPRINTS, name='Slater Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='83002179'; AZ=100
# Slater Building, La Grande — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: rectangular 2st commercial brick full basement 54ft Mesker Brothers metal front flat roof Romanesque/Italianate-Eastlake, NE Jefferson facade ground square iron columns extensive glazing bracketed cavetto cornice, row eight double-hung windows paired pilasters Corinthian dwarf columns, entablature paneled; photos historic SE/NE corner Mesker front arched upper windows
b=B(REF,wall=(0.54, 0.36, 0.29),roof=(0.36, 0.34, 0.33),trim=(0.8, 0.76, 0.68),accent=(0.42, 0.4, 0.38))
EAVE=8.0; TOTAL=8.7; FRONT=2  # front edge outward azimuth ~45deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,2,EAVE,spacing=3.6,w=0.95,arch=True,storefront=True,win_h=1.55)
# no floating cresting
band(b,4.16,4.48,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): held confirmed (merged block footprint); floating cresting removed, Mesker-front pilasters added on Jefferson facade, parapet raised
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
for _k in range(9):
 _x,_y=_front_pt((_k+0.5)/9,0.16); b.box('trim',_x,_y,3.6,EAVE,0.5,0.2,yaw=_yaw)
AZ=104  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: rectangular 2st commercial brick full basement 54ft Mesker Brothers metal front flat roof Romanesque/Italianate-Eastlake, NE Jefferson facade ground square iron columns extensive glazing bracketed cavetto cornice, row eight double-hung windows paired pilasters Corinthian dwarf columns, entablature paneled; photos historic SE/NE corner Mesker front arched upper windows', 'Queue footprint 2902m2 height 5.3944807052612305 score 71.9 front edge 2 (az 45)'],['Mesker ornament schematic', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 2902m2/84x34m merges Slater Building (54ft Mesker front) with adjoining Jefferson/Fir buildings and 1924-25 addition; modelled on footprint, needs rematch/split',mismatch='footprint-merged-block',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
