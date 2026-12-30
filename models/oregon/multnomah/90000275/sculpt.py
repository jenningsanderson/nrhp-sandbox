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
 {'gersId':'b8bbfd56-eed5-4837-9b2c-52d27ea8ea70','version':1,
  'outline':[[-122.7105875,45.528664],[-122.7105999,45.5286961],[-122.710653,45.5287724],[-122.7107608,45.5287508],[-122.7107284,45.5286701],[-122.710763,45.5286636],[-122.7107013,45.5285101],[-122.7106667,45.5285166],[-122.7106497,45.5284719],[-122.7105404,45.5284907],[-122.7105727,45.5285694],[-122.7105464,45.5285738],[-122.7105602,45.5286068],[-122.7105104,45.5286166],[-122.7105336,45.5286749],[-122.7105875,45.528664]]},
]
footprints.use(FOOTPRINTS, name='Inman, Clarissa McKeyes, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='90000275'; AZ=145
# Inman, Clarissa McKeyes, House, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Mediterranean/Beaux Arts 2.5st stucco, hipped red clay tile roof central+north/south wings, bilateral plan elegant front portico six fluted Ionic columns two stories entablature/balustrade, balcony above entrance + bowed west balcony, double casements, stair east elevation; photos east portico columns, long stucco wings tile hip
b=B(REF,wall=(0.88, 0.84, 0.74),roof=(0.58, 0.3, 0.22),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.42, 0.34))
EAVE=7.6; TOTAL=9.8; FRONT=9  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[-0.278,0.961])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
columns_front(b,13,6,7.2,depth=1.5,width_frac=0.85)  # portico centred on east facade (independent review; was south wing)
balconies_front(b,FRONT,2,EAVE,count=3)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): render2 showed rear elevation; render azimuth corrected to east portico front and portico moved from south wing to centre of east facade (edge 13) with entablature/balustrade slab per Sec7/photo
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
_ea,_ec=b.edges()[13]; _en,_eL=b.outward(_ea,_ec); _eyaw=math.atan2(_ec[1]-_ea[1],_ec[0]-_ea[0]); _x=(_ea[0]+_ec[0])/2+_en[0]*1.55; _y=(_ea[1]+_ec[1])/2+_en[1]*1.55; b.box('trim',_x,_y,7.2,7.75,6.4,2.4,yaw=_eyaw); b.box('trim',_x+_en[0]*1.05,_y+_en[1]*1.05,7.75,8.35,6.4,0.14,yaw=_eyaw)
AZ=71  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Mediterranean/Beaux Arts 2.5st stucco, hipped red clay tile roof central+north/south wings, bilateral plan elegant front portico six fluted Ionic columns two stories entablature/balustrade, balcony above entrance + bowed west balcony, double casements, stair east elevation; photos east portico columns, long stucco wings tile hip', 'Queue footprint 394m2 height 8.0 score 72.6 front edge 9 (az 90)'],['Wing hip roofs simplified one hip mass', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
