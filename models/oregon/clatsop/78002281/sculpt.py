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
 {'gersId':'9050bd19-8958-4131-9096-af78b090880e','version':1,
  'outline':[[-123.8378959,46.1896639],[-123.8381077,46.189666],[-123.8381099,46.1895611],[-123.8378981,46.189559],[-123.8378959,46.1896639]]},
]
footprints.use(FOOTPRINTS, name='Hobson, John, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='78002281'; AZ=55
# Hobson, John, House, Astoria — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Stick Style 2st frame modified T-plan gabled roofs clapboard, veranda encompassing three sides original wing, superimposed projecting bays end north wing, chequered/Stick decoration gable, tall 1-over-1 sash, raised basement; photos east/north veranda bays patterned gable
b=B(REF,wall=(0.66, 0.6, 0.52),roof=(0.34, 0.32, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.48, 0.4, 0.32))
EAVE=6.6; TOTAL=9.2; FRONT=0  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.014,1.000])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.78,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
band(b,3.43,3.75,'trim',0.13)  # belt course between stories
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): veranda encompasses three sides of original wing (Sec7/photo), only north porch was modelled; east and west verandas added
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
porch_front(b,_edge_az(91),width_frac=0.85,depth=1.9,h=2.75,cols=5)
porch_front(b,_edge_az(271),width_frac=0.85,depth=1.9,h=2.75,cols=5)
AZ=144  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Stick Style 2st frame modified T-plan gabled roofs clapboard, veranda encompassing three sides original wing, superimposed projecting bays end north wing, chequered/Stick decoration gable, tall 1-over-1 sash, raised basement; photos east/north veranda bays patterned gable', 'Queue footprint 191m2 height None score 71.8 front edge 0 (az 0)'],['Stickwork schematic band', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
