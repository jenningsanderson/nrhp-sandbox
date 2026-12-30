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
 {'gersId':'255bcbb5-b808-49e8-ba95-01a8f53b4d49','version':4,
  'outline':[[-124.1844043,43.1745685],[-124.1843355,43.1745677],[-124.1843335,43.174667],[-124.1844595,43.1746683],[-124.1844593,43.1746807],[-124.1845068,43.1746812],[-124.1845262,43.1746797],[-124.1845436,43.1746719],[-124.1845524,43.1746562],[-124.1845548,43.1746401],[-124.184556,43.1745824],[-124.184532,43.1745821],[-124.1845322,43.1745698],[-124.1844783,43.1745693],[-124.1844786,43.174555],[-124.1844046,43.1745542],[-124.1844043,43.1745685]]},
]
footprints.use(FOOTPRINTS, name='Paulson, John E. and Christina, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='83002147'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st+basement/attic Queen Anne 30x49ft steep gable cross-gables, rounded bay conical tower spire, wrap veranda NW Doric bowed corner, shiplap+patterned shingle gables/tower, faces W, photos W/NW
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.34, 0.32, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.45, 0.4, 0.34))
EAVE=6.6; TOTAL=12.1; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,-1,3.8,11.0,3.8,mat='wall',octagon=True)
porch_front(b,FRONT,0.95,2.6,3.4,7)
bay_front(b,FRONT,2,EAVE,0.2,2.6)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): rounded corner tower moved to NW veranda corner and enlarged, wrap veranda deepened per Sec7/photos
balconies_front(b,FRONT,2,EAVE,3)
finish(b,EAVE,TOTAL,['2st+basement/attic Queen Anne 30x49ft steep gable cross-gables, rounded bay conical tower spire, wrap veranda NW Doric bowed corner, shiplap+patterned shingle gables/tower, faces W, photos W/NW','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
