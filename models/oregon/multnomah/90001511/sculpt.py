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
 {'gersId':'046cd196-6b3c-4975-bd09-151a6d9c2f06','version':1,
  'outline':[[-122.7056866,45.5284504],[-122.7055502,45.5284531],[-122.7055525,45.5285108],[-122.7055344,45.5285111],[-122.7055367,45.528608],[-122.7056425,45.528606],[-122.7056403,45.528514],[-122.7056877,45.5285131],[-122.7056866,45.5284504]]},
]
footprints.use(FOOTPRINTS, name='Nicolai, Harry T., House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='90001511'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Colonial Revival irregular multi-gable comp roof, painted wood shingles dark trim, E recessed porch swept gable, sun porch N, 2 stucco chimneys, multi-pane sash, photos E/front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.7, 0.64, 0.56),roof=(0.36, 0.34, 0.32),trim=(0.32, 0.3, 0.28),accent=(0.3, 0.28, 0.26))
EAVE=6.4; TOTAL=11.3; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.55,2.2,3.4,4)
chimneys(b,2,TOTAL)
bay_front(b,FRONT,2,EAVE,0.8,2.6)
# Independent review (separate agent, did not sculpt): swept front cross-gable + recessed porch enlarged per Sec7/E photo
gablet(b,FRONT,0.5,4.2,3.2,10.6)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival irregular multi-gable comp roof, painted wood shingles dark trim, E recessed porch swept gable, sun porch N, 2 stucco chimneys, multi-pane sash, photos E/front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
