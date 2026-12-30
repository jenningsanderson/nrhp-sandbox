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
 {'gersId':'0e58bf37-20b5-48a1-9085-204eaa6642af','version':2,
  'outline':[[-118.7875945,45.6725026],[-118.7876352,45.6725681],[-118.7879877,45.6724612],[-118.7879469,45.6723956],[-118.7875945,45.6725026]]},
]
footprints.use(FOOTPRINTS, name='Milarkey Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='82003753'; AZ=120
# Milarkey Building, Pendleton — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: commercial Italianate 2st brick 26x100ft, Main St facade east-northeast 3 bays recessed entrance display storefront cast-iron columns, Court St side 7 upper windows, segmental-arch 1-over-1 sash corbelled string course, panelled parapet corbelled cap/dentil cornice, striped canvas awnings historic; photos in PDF include historic views
b=B(REF,wall=(0.56, 0.34, 0.27),roof=(0.36, 0.34, 0.33),trim=(0.82, 0.78, 0.7),accent=(0.45, 0.4, 0.36))
EAVE=7.8; TOTAL=8.3; FRONT=0  # front edge outward azimuth ~65deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,2,EAVE,spacing=3.4,w=0.95,arch=True,storefront=True,win_h=1.55)
awning_front(b,FRONT)
band(b,4.06,4.38,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): panelled parapet raised to total height and Main-St storefront pilasters added; 3-bay front / 7-window Court side per Sec7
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
for _t in (0.08,0.5,0.92):
 _x,_y=_front_pt(_t,0.16); b.box('trim',_x,_y,0,EAVE,0.5,0.2,yaw=_yaw)
AZ=79  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: commercial Italianate 2st brick 26x100ft, Main St facade east-northeast 3 bays recessed entrance display storefront cast-iron columns, Court St side 7 upper windows, segmental-arch 1-over-1 sash corbelled string course, panelled parapet corbelled cap/dentil cornice, striped canvas awnings historic; photos in PDF include historic views', 'Queue footprint 238m2 height None score 72.8 front edge 0 (az 65)'],['Painted brick colour from B&W/text uncertain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
