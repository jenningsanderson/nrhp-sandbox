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
 {'gersId':'24d2aaef-eae1-40aa-a058-0c8a57cc679e','version':2,
  'outline':[[-123.8285733,46.1868432],[-123.8286752,46.1868395],[-123.8286712,46.1867105],[-123.8285693,46.1867133],[-123.8285733,46.1868432]]},
]
footprints.use(FOOTPRINTS, name='Page, Judge C. H., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='85001177'; AZ=55
# Page, Judge C. H., House, Astoria — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Italianate 2st oriented north, low-profile hip roof overhanging eaves decorative brackets horizontal shiplap, two-story bay north front segmental-arched windows, one-story bay east, small flat-roof entrance porch balcony decorated columns, dining porch east hipped turned columns; photos NE/NW bays bracketed eaves porch balcony
b=B(REF,wall=(0.87, 0.84, 0.76),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.43, 0.35))
EAVE=6.8; TOTAL=8.2; FRONT=0  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[-0.999,-0.052])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
porch_front(b,FRONT,width_frac=0.4,depth=1.9,h=2.75,cols=4)
balconies_front(b,FRONT,2,EAVE,count=3)
band(b,3.54,3.86,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): one-story bay on east side and entrance porch balcony (Sec7/photo) were missing; east bay added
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
_bay2(b,_edge_az(89),t=0.45,w=2.7,depth=0.9,h0=0.3,h1=3.4)
band(b,EAVE-0.45,EAVE-0.1,'accent',0.17)
AZ=148  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Italianate 2st oriented north, low-profile hip roof overhanging eaves decorative brackets horizontal shiplap, two-story bay north front segmental-arched windows, one-story bay east, small flat-roof entrance porch balcony decorated columns, dining porch east hipped turned columns; photos NE/NW bays bracketed eaves porch balcony', 'Queue footprint 113m2 height 5.954644203186035 score 71.2 front edge 0 (az 0)'],['Bracket ornament schematic', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
