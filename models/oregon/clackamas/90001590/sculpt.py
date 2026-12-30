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
 {'gersId':'0d31292b-5f3b-4d30-abc8-c1f14e745a57','version':1,
  'outline':[[-122.6028728,45.3568168],[-122.6029401,45.356849],[-122.6029645,45.3568239],[-122.6030041,45.3568429],[-122.6031184,45.3567248],[-122.6030234,45.3566794],[-122.6030833,45.3566157],[-122.6030338,45.3565923],[-122.6029814,45.3566483],[-122.6030012,45.3566582],[-122.6029768,45.3566837],[-122.6029946,45.3566914],[-122.6028728,45.3568168]]},
]
footprints.use(FOOTPRINTS, name='Clark, Elizabeth, House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='90001590'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Georgian-modern red brick broadly pitched intersecting gable slate close eaves, W recessed entrance colossal moderne arch, N/S exterior chimneys N shed porch, garage wing, photos W/S
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.58, 0.36, 0.3),roof=(0.3, 0.3, 0.32),trim=(0.9, 0.87, 0.8),accent=(0.45, 0.34, 0.28))
EAVE=6.4; TOTAL=10.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.34,1.7,3.4,2)
chimneys(b,2,TOTAL+1.4)
# Independent review (separate agent, did not sculpt): colossal moderne entrance arch added, rectangular sash (arch=False), exterior chimneys enlarged per Sec7/W photo
arch_front(b,FRONT,0.5,3.8,0.1,6.2); band(b,3.55,3.8,'trim',0.15)
finish(b,EAVE,TOTAL,['2st Georgian-modern red brick broadly pitched intersecting gable slate close eaves, W recessed entrance colossal moderne arch, N/S exterior chimneys N shed porch, garage wing, photos W/S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
