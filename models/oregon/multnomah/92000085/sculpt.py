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
 {'gersId':'0f6044a5-3359-4592-90b7-8831a2c5e04a','version':2,
  'outline':[[-122.6482409,45.5276052],[-122.6482411,45.527581],[-122.6482418,45.5274991],[-122.6482434,45.5273189],[-122.648244,45.527244],[-122.6482442,45.5272171],[-122.6481413,45.5272167],[-122.648138,45.5276048],[-122.6482409,45.5276052]]},
]
footprints.use(FOOTPRINTS, name='Parkview Apartments')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='92000085'; AZ=145
# Parkview Apartments, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Georgian Revival apartment complex nine 2st buildings groups sally ports courtyard, red oversized wire-cut brick veneer whitewash traces, belt course 2nd floor + frieze course, hipped roofs 10/12 wood shakes, entrances metal canopy trellis or arched tympanum sidelights; photos brick hip-roof blocks entrance detail courtyard
b=B(REF,wall=(0.56, 0.34, 0.27),roof=(0.38, 0.34, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.45, 0.4, 0.36))
EAVE=6.4; TOTAL=9.2; FRONT=6  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.006,1.000])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.22,depth=1.9,h=2.9,cols=4)
band(b,3.33,3.65,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): held confirmed (nine-building complex, single footprint fragment); frieze course under gutter and entrance canopy added per Sec7, held flag retained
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
band(b,EAVE-0.55,EAVE-0.2,'trim',0.16)
_x,_y=_front_pt(0.5,1.1); b.box('accent',_x,_y,2.9,3.15,3.2,2.2,yaw=_yaw)
AZ=55  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Georgian Revival apartment complex nine 2st buildings groups sally ports courtyard, red oversized wire-cut brick veneer whitewash traces, belt course 2nd floor + frieze course, hipped roofs 10/12 wood shakes, entrances metal canopy trellis or arched tympanum sidelights; photos brick hip-roof blocks entrance detail courtyard', 'Queue footprint 347m2 height None score 71.9 front edge 6 (az 90)'],['Eight other buildings/garages absent', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Listing is nine 2st apartment buildings on 4.5 acres courtyard complex; single 347m2 long footprint is one building fragment of complex, needs multi-packet',mismatch='footprint-complex-fragment',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
