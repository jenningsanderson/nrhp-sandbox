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
 {'gersId':'2534f82e-a018-418e-9120-f1f3fda3b220','version':1,
  'outline':[[-122.6589316,45.508758],[-122.6589315,45.5087789],[-122.6589148,45.5087789],[-122.6589147,45.5087969],[-122.6588983,45.5087968],[-122.6588981,45.5088326],[-122.6589125,45.5088327],[-122.6589122,45.5088698],[-122.6589994,45.5088701],[-122.6590002,45.5087583],[-122.6589316,45.508758]]},
]
footprints.use(FOOTPRINTS, name='Lent, George P., Investment Properties')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='89000082'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 627 Harrison house 20x40ft 1.5st S gable polygonal bay hip/jerkinhead rear, SW shed porch turned column, fishscale/diamond shingles, 2 brick chimneys; HELD listing is multiple investment properties, footprint 85m2 one house only, photos S
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.76, 0.68, 0.58),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.48, 0.4, 0.32))
EAVE=5.8; TOTAL=9.9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
bay_front(b,FRONT,2,EAVE,0.62,3.2)
porch_front(b,FRONT,0.42,2.2,3.1,3)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): HELD confirmed: polygonal bay + shed porch + front gable pediment enlarged per Sec7/photos; multi-property held stands
gablet(b,FRONT,0.62,3.4,4.4,9.2)
finish(b,EAVE,TOTAL,['627 Harrison house 20x40ft 1.5st S gable polygonal bay hip/jerkinhead rear, SW shed porch turned column, fishscale/diamond shingles, 2 brick chimneys; HELD listing is multiple investment properties, footprint 85m2 one house only, photos S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties at two address ranges, single packet cannot represent listing',mismatch='HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties at two address ranges, single packet cannot represent listing',az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
