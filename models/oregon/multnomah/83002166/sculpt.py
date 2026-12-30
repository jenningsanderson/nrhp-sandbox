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
 {'gersId':'a564ac6a-6788-48ed-93c8-43b252db71f2','version':1,
  'outline':[[-122.6274864,45.5469726],[-122.6274862,45.5470092],[-122.6273819,45.5470089],[-122.6273812,45.5471169],[-122.6276992,45.547118],[-122.6276999,45.5470099],[-122.6275826,45.5470095],[-122.6275829,45.5469729],[-122.6274864,45.5469726]]},
]
footprints.use(FOOTPRINTS, name='Barnes, Frank C., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='83002166'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2.5st Jacobethan stucco parapet gables,S symmetrical facade colossal Composite portico+subordinate portico,3 brick chimneys,2st bay,photo S/W portico
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=7.4; TOTAL=11.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,7.2,2.7,0.54);pediment_front(b,FRONT,EAVE,TOTAL,0.46,0.7);chimneys(b,3,TOTAL+1.1);bay_front(b,FRONT,2,EAVE,0.8,2.8)
# Independent review (tranche13, separate agent, did not sculpt): colossal portico widened/deepened, parapet-gable pediment added, chimneys raised (render plain long block)
pediment_front(b,FRONT,EAVE,TOTAL,0.44,0.8)
finish(b,EAVE,TOTAL,['2.5st Jacobethan stucco parapet gables,S symmetrical facade colossal Composite portico+subordinate portico,3 brick chimneys,2st bay,photo S/W portico','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
