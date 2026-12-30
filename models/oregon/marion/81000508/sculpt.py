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
 {'gersId':'c860ff57-ea00-4a26-9244-21f3398d0e29','version':2,
  'outline':[[-123.027255,44.9471243],[-123.027176,44.9471049],[-123.0271242,44.9472084],[-123.0272689,44.947245],[-123.027316,44.9471522],[-123.0272492,44.9471358],[-123.027255,44.9471243]]},
]
footprints.use(FOOTPRINTS, name='Jones-Sherman House')
from _t10_helpers import *
from _oregon_finish import finish
REF='81000508'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2.5st Craftsman bungalow frame gable overhang exposed rafters triangle brackets,gabled projection E facade over porch brick posts,weatherboard/shingle,coupled sash,photo S front
b=B(REF,wall=(0.8, 0.76, 0.66),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=6.6; TOTAL=10.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=4.0,w=0.95,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.78,2.4,3.3,5);dormers_front(b,FRONT,1,EAVE,TOTAL);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): gabled facade projection pediment added, porch widened, oversize windows reduced to coupled-sash scale
pediment_front(b,FRONT,EAVE,TOTAL,0.52,1.2)
finish(b,EAVE,TOTAL,['2.5st Craftsman bungalow frame gable overhang exposed rafters triangle brackets,gabled projection E facade over porch brick posts,weatherboard/shingle,coupled sash,photo S front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
