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
 {'gersId':'1b3b718d-ce3f-4d55-b2e2-5e1564ad354f','version':1,
  'outline':[[-122.6502241,45.5360276],[-122.6502973,45.5360284],[-122.6503007,45.5358708],[-122.6501857,45.5358695],[-122.6501855,45.535883],[-122.6501052,45.5358822],[-122.650105,45.5358917],[-122.6500205,45.5358908],[-122.6500178,45.5360194],[-122.6500769,45.53602],[-122.6500766,45.5360327],[-122.6502239,45.5360343],[-122.6502241,45.5360276]]},
]
footprints.use(FOOTPRINTS, name='Freiwald, Gustav, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='93000454'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Queen Anne 55x77ft hip 4 bellcast gable dormers, encircling porch twin Ionic columns Roman brick, polygonal corner cupola tent roof, S 2st polygonal bay balcony dormer, drop siding shingle dormers, photos W/S
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.78, 0.7, 0.6),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.48, 0.4, 0.32))
EAVE=7.2; TOTAL=12.7; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,1,3.6,9.8,3.0,mat='wall',octagon=True)
porch_front(b,FRONT,0.95,2.9,3.6,9)
dormers_front(b,FRONT,3,EAVE,TOTAL)
bay_front(b,FRONT,2,EAVE,0.2,2.8)
# Independent review (separate agent, did not sculpt): encircling porch deepened with twin-column rhythm, bellcast dormers increased per Sec7/W-S photos
balconies_front(b,FRONT,2,3.6,3)
finish(b,EAVE,TOTAL,['2.5st Queen Anne 55x77ft hip 4 bellcast gable dormers, encircling porch twin Ionic columns Roman brick, polygonal corner cupola tent roof, S 2st polygonal bay balcony dormer, drop siding shingle dormers, photos W/S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
