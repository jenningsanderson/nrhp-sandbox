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
 {'gersId':'8c721a96-83a4-4146-a0b2-08d9dcc184d7','version':4,
  'outline':[[-118.384083,45.9302461],[-118.3842116,45.9302043],[-118.3841726,45.9301461],[-118.3840439,45.9301879],[-118.384083,45.9302461]]},
]
footprints.use(FOOTPRINTS, name='Still--Perkins House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='93000925'; AZ=145
# Still--Perkins House, Milton-Freewater — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Eastlake Stick Queen Anne 1.5st, gable roof + rear hip, two setting porches, polygonal bays both sides+front, fishscale/diamond/rectangular patterned shingles below gables, hexagon portal window east; photos tall front gable, patterned shingles, porch
b=B(REF,wall=(0.55, 0.48, 0.4),roof=(0.32, 0.3, 0.29),trim=(0.88, 0.84, 0.74),accent=(0.38, 0.28, 0.2))
EAVE=4.2; TOTAL=7.6; FRONT=3  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.905,0.426])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.5,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
band(b,2.18,2.50,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): held confirmed (footprint fragment); patterned-shingle band below front gable and hexagonal portal window added per Sec7/photo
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
band(b,EAVE-0.7,EAVE-0.25,'accent',0.15)
_x,_y=_front_pt(0.5,0.18); b.box('glass',_x,_y,EAVE+0.7,EAVE+1.7,0.9,0.14,yaw=_yaw)
AZ=80  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Eastlake Stick Queen Anne 1.5st, gable roof + rear hip, two setting porches, polygonal bays both sides+front, fishscale/diamond/rectangular patterned shingles below gables, hexagon portal window east; photos tall front gable, patterned shingles, porch', 'Queue footprint 79m2 height 4.533020973205566 score 73.0 front edge 3 (az 90)'],['Patterned shingle bands schematic', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 79m2/11x7.1m fragment vs nomination 34x60ft (10.4x18.3m,190m2) first floor; only part of house, needs rematch',mismatch='footprint-fragment',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
