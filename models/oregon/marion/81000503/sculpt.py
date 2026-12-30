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
 {'gersId':'0153f2ff-6412-495d-bbf7-208272a72217','version':1,
  'outline':[[-122.8434216,45.2621325],[-122.8435037,45.2621686],[-122.8435253,45.2621441],[-122.8435498,45.2621549],[-122.8435759,45.2621253],[-122.8435958,45.2621341],[-122.8436324,45.2620926],[-122.843464,45.2620185],[-122.8434126,45.2620768],[-122.8434545,45.2620952],[-122.8434216,45.2621325]]},
]
footprints.use(FOOTPRINTS, name='Scheurer, William Riley, House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='81000503'; AZ=0
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Queen Anne asymmetrical 47x24ft hip main crested, gabled bays W/N 2st, shiplap, N entrance truncated porch, E dormer/Craftsman porch, brick chimney W, photos river/distant
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.45, 0.38, 0.3))
EAVE=6.6; TOTAL=12.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.65,2.4,3.4,5)
bay_front(b,FRONT,2,EAVE,0.75,3.4)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): hip roof steepened, N entrance porch + 2st gabled bay enlarged per Sec7
gablet(b,FRONT,0.75,3.0,5.2,11.0)
finish(b,EAVE,TOTAL,['2st Queen Anne asymmetrical 47x24ft hip main crested, gabled bays W/N 2st, shiplap, N entrance truncated porch, E dormer/Craftsman porch, brick chimney W, photos river/distant','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
