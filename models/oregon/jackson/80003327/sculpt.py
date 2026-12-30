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
 {'gersId':'7bb10d92-e21c-49bf-9b78-2441195217b7','version':1,
  'outline':[[-122.4877012,42.7507934],[-122.487701,42.7508727],[-122.4881368,42.7508732],[-122.4881369,42.7507939],[-122.4877012,42.7507934]]},
]
footprints.use(FOOTPRINTS, name='Prospect Hotel')
from _t10_helpers import *
from _oregon_finish import finish
REF='80003327'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st L-plan frame channel/lap siding several gables,34ft front 50ft side,wide veranda E/N/S,rear shed addition,4/4 windows W front,photo historic W
b=B(REF,wall=(0.62, 0.55, 0.45),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=6.4; TOTAL=9.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.96,2.8,3.3,7);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): held confirmed (35.6x8.8m rectangle contradicts 34x50ft L-plan); veranda widened/deepened with upper balcony
balconies_front(b,FRONT,2,EAVE,4)
finish(b,EAVE,TOTAL,['2st L-plan frame channel/lap siding several gables,34ft front 50ft side,wide veranda E/N/S,rear shed addition,4/4 windows W front,photo historic W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed; long narrow polygon is wrong/merged building',mismatch='HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed; long narrow polygon is wrong/merged building',az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
