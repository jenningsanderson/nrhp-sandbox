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
 {'gersId':'94fb7087-9ada-4d1e-995f-2fc5f9af671a','version':2,
  'outline':[[-121.1750284,44.2748742],[-121.1752057,44.2748724],[-121.1752017,44.2746675],[-121.1750245,44.2746692],[-121.1750284,44.2748742]]},
]
footprints.use(FOOTPRINTS, name='First Presbyterian Church of Redmond')
from _t10_helpers import *
from _oregon_finish import finish
REF='01000931'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 1st Gothic Revival/Queen Anne 40x72ft clapboard+shingle bands multi-gable,2st SW steeple steep bell-cast hip belfry,Gothic arch windows,octagonal E chancel bay,photo S/W facades
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=5.2; TOTAL=11.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=2.2)
tower_corner(b,FRONT,1,3.2,11.5,4.2,octagon=False);band(b,0,0.9,'stone',0.08)
# Independent review (tranche13, separate agent, did not sculpt): steeple tower raised/narrowed so bell-cast spire clears sanctuary roof (was floating tip behind roof); front gable pediment added
pediment_front(b,FRONT,EAVE,TOTAL,0.62,0.5);band(b,1.6,2.5,'accent',0.1)
finish(b,EAVE,TOTAL,['1st Gothic Revival/Queen Anne 40x72ft clapboard+shingle bands multi-gable,2st SW steeple steep bell-cast hip belfry,Gothic arch windows,octagonal E chancel bay,photo S/W facades','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
