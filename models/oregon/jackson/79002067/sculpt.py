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
 {'gersId':'156ff154-1fbc-4010-8e34-aa2331856d3b','version':3,
  'outline':[[-122.7173782,42.1992933],[-122.7172851,42.1993309],[-122.7172558,42.199291],[-122.7171566,42.1993311],[-122.7172445,42.1994506],[-122.7173582,42.1994047],[-122.7173368,42.1993756],[-122.7174154,42.1993438],[-122.7173782,42.1992933]]},
]
footprints.use(FOOTPRINTS, name='Woolen, Isaac, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='79002067'; AZ=145
# Woolen, Isaac, House, Ashland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Italianate 1.5st L-shaped wood frame 8in channel siding ~46ft front x33ft + rear addition, three primary gables pitched roof boxed cornices large brackets panelled frieze, projecting bays east(front)+south segmental-arch sash, entry porch in L corner, balcony above; photos east/south elevations bays+porch+balcony
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.48, 0.4, 0.32))
EAVE=4.6; TOTAL=7.4; FRONT=3  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.877,0.481])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.45,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
# single bay balcony in independent review
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): balcony is above the east bay only (Sec7/photo), not three balconies across front; replaced with single bay balcony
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
_x,_y=_front_pt(0.74,1.05); b.box('accent',_x,_y,3.35,3.5,2.4,1.1,yaw=_yaw); b.box('accent',_x+_n[0]*0.5,_y+_n[1]*0.5,3.5,4.35,2.4,0.08,yaw=_yaw)
AZ=84  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Italianate 1.5st L-shaped wood frame 8in channel siding ~46ft front x33ft + rear addition, three primary gables pitched roof boxed cornices large brackets panelled frieze, projecting bays east(front)+south segmental-arch sash, entry porch in L corner, balcony above; photos east/south elevations bays+porch+balcony', 'Queue footprint 202m2 height 5.751166820526123 score 72.8 front edge 3 (az 90)'],['Bracket ornament schematic; rear addition in footprint', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
