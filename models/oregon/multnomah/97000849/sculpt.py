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
 {'gersId':'cf0ab485-85a1-41ff-b5b6-4a6ffe57c538','version':1,
  'outline':[[-122.6445307,45.537804],[-122.6445319,45.5378897],[-122.6445931,45.5378893],[-122.6445926,45.5378536],[-122.6447166,45.5378527],[-122.6447159,45.5378028],[-122.6445307,45.537804]]},
]
footprints.use(FOOTPRINTS, name='Dickson, Henry B., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='97000849'; AZ=55
# Dickson, Henry B., House, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: eclectic Arts&Crafts/Colonial Revival 2.5st faces north, steep gable roof classical cornice close verges, roughcast stucco ground/painted wood shingles upper flared over belt cornice, gabled wall dormer asymmetric street facade, veranda shed roof clustered piers/columns flat deck balustrade, pedimented Tuscan portico Adamesque fanlight, large brick end chimney; photos north facade veranda above street garage
b=B(REF,wall=(0.72, 0.64, 0.54),roof=(0.34, 0.31, 0.29),trim=(0.92, 0.89, 0.82),accent=(0.5, 0.32, 0.24))
EAVE=6.8; TOTAL=11.0; FRONT=3  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[-1.000,-0.010])  # footprint-following gable, ridge parallel front
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.45,depth=1.9,h=2.75,cols=4)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL+0.55)
band(b,3.54,3.86,'trim',0.13)  # belt course between stories
# low portico hood, not eave pediment (Sec7)
# Independent review fix (separate reviewer, did not sculpt): pediment was at eave height; Sec7/photo portico is a low pedimented hood and veranda has flat deck with balustrade - eave pediment removed, veranda deck/balustrade and gabled wall dormer added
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
_gablet(b,FRONT,t=0.68,w=2.6,h0=EAVE-0.3,h=TOTAL-0.6)
_x,_y=_front_pt(0.45,1.0); b.box('trim',_x,_y,2.95,3.12,4.6,2.0,yaw=_yaw); b.box('trim',_x+_n[0]*0.92,_y+_n[1]*0.92,3.12,3.95,4.6,0.1,yaw=_yaw)
AZ=146  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: eclectic Arts&Crafts/Colonial Revival 2.5st faces north, steep gable roof classical cornice close verges, roughcast stucco ground/painted wood shingles upper flared over belt cornice, gabled wall dormer asymmetric street facade, veranda shed roof clustered piers/columns flat deck balustrade, pedimented Tuscan portico Adamesque fanlight, large brick end chimney; photos north facade veranda above street garage', 'Queue footprint 99m2 height 11.0 score 72.3 front edge 3 (az 0)'],['Stucco/shingle storey split schematic band', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
