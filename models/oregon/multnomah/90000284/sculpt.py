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
 {'gersId':'9fc33d07-91a0-42b2-9039-93a95ea87dcd','version':1,
  'outline':[[-122.7264679,45.504658],[-122.7264695,45.5046972],[-122.7265516,45.5046965],[-122.7265478,45.5045635],[-122.7264754,45.5045649],[-122.726475,45.5045531],[-122.7264541,45.5045535],[-122.7264534,45.5045369],[-122.7264033,45.5045379],[-122.7264018,45.5044987],[-122.7263865,45.504499],[-122.7263855,45.5044374],[-122.7263756,45.5044346],[-122.7263749,45.504417],[-122.7263415,45.5044177],[-122.7263421,45.5044323],[-122.7262851,45.5044334],[-122.7262927,45.5046624],[-122.7263427,45.5046614],[-122.7263434,45.5046771],[-122.7264185,45.5046756],[-122.7264178,45.504659],[-122.7264679,45.504658]]},
]
footprints.use(FOOTPRINTS, name='Gangware, Roy and Leola, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='90000284'; AZ=0
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2.5st English Tudor thin red Roman brick half-timber entries,multiple gable roof dormers all elevations,double-gabled front portico,bowed bays N/S,fluted chimneys,photo S/W
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=6.8; TOTAL=11.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.36,1.8,3.4,4);dormers_front(b,FRONT,3,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.74,3.0);chimneys(b,2,TOTAL+1.3)
# Independent review (tranche13, separate agent, did not sculpt): main roof corrected gable->steep hip with intersecting gables (Section 7), TOTAL 10.8->11.6, fluted chimneys taller
finish(b,EAVE,TOTAL,['2.5st English Tudor thin red Roman brick half-timber entries,multiple gable roof dormers all elevations,double-gabled front portico,bowed bays N/S,fluted chimneys,photo S/W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
