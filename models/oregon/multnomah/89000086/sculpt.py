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
 {'gersId':'7d510011-2f13-472a-8639-835284294e1b','version':1,
  'outline':[[-122.6306726,45.5163721],[-122.6308507,45.5163734],[-122.6308487,45.5162356],[-122.6306748,45.5162344],[-122.6306726,45.5163721]]},
]
footprints.use(FOOTPRINTS, name='Knight, F. M., Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='89000086'; AZ=55
# Knight, F. M., Building, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Italianate wood-frame commercial 2st ~50x60ft brick foundation, 3ft parapet flat roof ornament north front only, bevel-channelled shiplap cornerboards, three doorways recessed entrances display windows, 2nd pair 1-over-1 sash flanked polygonal projecting bays, cornice scrolled brackets dentils sawtooth; photo west/north shiplap parapet bays
b=B(REF,wall=(0.8, 0.76, 0.68),roof=(0.38, 0.36, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.5, 0.44, 0.38))
EAVE=7.4; TOTAL=8.4; FRONT=0  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,2,EAVE,spacing=3.0,w=0.95,arch=False,storefront=True,win_h=1.55)
bay_front(b,FRONT,2,EAVE,side=0.22,size=2.5)
bay_front(b,FRONT,2,EAVE,side=0.78,size=2.5)
band(b,3.85,4.17,'trim',0.13)  # belt course between stories
# parapet/cornice, no cresting (Sec7)
# Independent review fix (separate reviewer, did not sculpt): three-foot parapet and bracketed cornice on north front only (Sec7/photo); parapet raised, floating cresting removed, cornice brackets added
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
band(b,EAVE+0.3,EAVE+0.95,'wall',0.22)
for _k in range(9):
 _x,_y=_front_pt((_k+0.5)/9,0.22); b.box('trim',_x,_y,EAVE-0.75,EAVE-0.15,0.32,0.3,yaw=_yaw)
AZ=144  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Italianate wood-frame commercial 2st ~50x60ft brick foundation, 3ft parapet flat roof ornament north front only, bevel-channelled shiplap cornerboards, three doorways recessed entrances display windows, 2nd pair 1-over-1 sash flanked polygonal projecting bays, cornice scrolled brackets dentils sawtooth; photo west/north shiplap parapet bays', 'Queue footprint 210m2 height 7.8 score 71.1 front edge 0 (az 0)'],['Bracket/dentil cornice schematic crest', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
