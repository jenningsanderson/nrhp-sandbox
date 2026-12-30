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
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'1298fe0a-a24a-4a49-bf42-55d990b87fe9','version':1,
  'outline':[[-122.6977173,45.5095727],[-122.6977998,45.5095943],[-122.6978032,45.509582],[-122.6978208,45.509583],[-122.6978488,45.5095538],[-122.6978311,45.5095486],[-122.6978607,45.5095084],[-122.697847,45.5095059],[-122.697858,45.5094907],[-122.6977439,45.5094559],[-122.6977222,45.5094468],[-122.6976615,45.5094357],[-122.6976563,45.5094535],[-122.6976347,45.5094471],[-122.6976133,45.5094967],[-122.6976191,45.5094966],[-122.6975957,45.5095449],[-122.6977175,45.5095768],[-122.6977173,45.5095727]]},
]
footprints.use(FOOTPRINTS, name='Bishopcroft of the Episcopal Diocese of Oregon')
from _t10_helpers import *
from _oregon_finish import finish
REF='00000061'; AZ=0
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# Tudor Revival brick main floor half-timber 2nd/attic intersecting gables bargeboards,double gabled dormers,entrance portico brick buttresses,photo front gables
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=7.2; TOTAL=10.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.52,2.2,3.6,4);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,2,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): half-timber stucco upper storey band added over brick main floor (render was all-brick); entrance portico widened
band(b,3.8,EAVE,'trim',0.13)
finish(b,EAVE,TOTAL,['Tudor Revival brick main floor half-timber 2nd/attic intersecting gables bargeboards,double gabled dormers,entrance portico brick buttresses,photo front gables','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
