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
 {'gersId':'8cd0deca-60fa-4964-8fcd-faa4918d3e28','version':1,
  'outline':[[-123.3289298,42.4376886],[-123.3291569,42.4377591],[-123.3292097,42.4376663],[-123.3289825,42.4375959],[-123.3289298,42.4376886]]},
]
footprints.use(FOOTPRINTS, name='Smith, Herbert and Katherine, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='83002156'; AZ=55
# Smith, Herbert and Katherine, House, Grants Pass — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: English Arts&Crafts 1.5st brick common bond 35x62ft facade north I St, paired cross gables north/south, polygonal bay offset centre facade, veranda NW wrap Tuscan columns turned balusters classical entablature, segmental brick arch heads cement sills staggered quoins corbelled string course, 2 brick chimneys; photos north/west veranda cross gables bay
b=B(REF,wall=(0.54, 0.32, 0.25),roof=(0.36, 0.33, 0.3),trim=(0.9, 0.87, 0.8),accent=(0.44, 0.36, 0.3))
EAVE=5.2; TOTAL=8.8; FRONT=0  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[-0.923,0.385])  # footprint-following gable, ridge parallel front
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=True,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.72,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,1,EAVE,side=0.74,size=2.7)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): paired cross gables on north facade and veranda wrapping NW corner (Sec7/photo) were missing; twin gablets and west veranda added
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
_gablet(b,FRONT,t=0.3,w=3.2,h0=EAVE-0.4,h=TOTAL-0.4)
_gablet(b,FRONT,t=0.72,w=3.2,h0=EAVE-0.4,h=TOTAL-0.4)
porch_front(b,_edge_az(293),width_frac=0.75,depth=1.9,h=2.75,cols=4)
AZ=122  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: English Arts&Crafts 1.5st brick common bond 35x62ft facade north I St, paired cross gables north/south, polygonal bay offset centre facade, veranda NW wrap Tuscan columns turned balusters classical entablature, segmental brick arch heads cement sills staggered quoins corbelled string course, 2 brick chimneys; photos north/west veranda cross gables bay', 'Queue footprint 226m2 height None score 71.9 front edge 0 (az 0)'],['Cross gables as dormers', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
