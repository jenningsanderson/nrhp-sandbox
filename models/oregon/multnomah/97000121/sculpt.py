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
 {'gersId':'e6b9990b-85f3-427c-8334-3722875e48e3','version':1,
  'outline':[[-122.6542851,45.5392005],[-122.6542854,45.539234],[-122.6542288,45.5392343],[-122.6542296,45.5393433],[-122.6543997,45.5393427],[-122.6543993,45.5392985],[-122.6543695,45.5392986],[-122.6543693,45.5392717],[-122.6544072,45.5392715],[-122.6544066,45.5391908],[-122.6543791,45.5391909],[-122.6543789,45.5391687],[-122.6544006,45.5391686],[-122.6544002,45.5391117],[-122.6542965,45.5391121],[-122.6542966,45.5391271],[-122.6542586,45.5391273],[-122.6542584,45.5391079],[-122.6541323,45.5391084],[-122.6541324,45.5391199],[-122.6540329,45.5391203],[-122.6540332,45.5391589],[-122.6540433,45.5391589],[-122.6540439,45.539234],[-122.6541158,45.5392337],[-122.6541155,45.5392014],[-122.6542047,45.539201],[-122.6542046,45.5391891],[-122.6542549,45.5391889],[-122.6542547,45.539174],[-122.6543087,45.5391738],[-122.6543089,45.5392004],[-122.6542851,45.5392005]]},
]
footprints.use(FOOTPRINTS, name='Thompson Court Apartments')
from _t10_helpers import *
from _oregon_finish import finish
REF='97000121'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st L-plan Modernistic dark red brick,mission stepped curvilinear parapets central pavilions blind lunettes,red tile shed pent roofs,arched portal,irregular fenestration,photo street/court
b=B(REF,wall=(0.45, 0.26, 0.2),roof=(0.55, 0.3, 0.22),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=7.0; TOTAL=8.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
crests(b,FRONT,EAVE,7);awning_front(b,FRONT,6.55,0.97,1.85);pediment_front(b,FRONT,EAVE,EAVE+1.5,0.3,0.4)
# Independent review (tranche13, separate agent, did not sculpt): clay-tile pent roof colour/depth and stepped parapet crests strengthened (render flat dark roof, mission detail lost)
band(b,EAVE-0.4,EAVE,'trim',0.13)
finish(b,EAVE,TOTAL,['2st L-plan Modernistic dark red brick,mission stepped curvilinear parapets central pavilions blind lunettes,red tile shed pent roofs,arched portal,irregular fenestration,photo street/court','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
