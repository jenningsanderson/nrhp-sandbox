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
 {'gersId':'88ae6bea-8dbe-4d60-898c-c270a86ad850','version':2,
  'outline':[[-123.3300395,42.4372127],[-123.3300996,42.4370811],[-123.3299973,42.4370557],[-123.3299884,42.4370753],[-123.3299196,42.4370582],[-123.3298685,42.4371702],[-123.3300395,42.4372127]]},
]
footprints.use(FOOTPRINTS, name='Schmidt, Claus and Hannchen, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='03001478'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Craftsman vernacular brick 1st (1901 30ft square hip originally) wood-shingle 2nd added 1910,wide front porch exposed rafters low gable wide eaves,bay window,multi-pane,photo front/brick detail
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=6.6; TOTAL=9.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.8,2.4,3.4,5);bay_front(b,FRONT,1,3.4,0.28,3.1);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): wood-shingle upper storey band over brick ground floor added (render all-brick); porch/bay enlarged
band(b,3.5,EAVE,'roof',0.13)
finish(b,EAVE,TOTAL,['2st Craftsman vernacular brick 1st (1901 30ft square hip originally) wood-shingle 2nd added 1910,wide front porch exposed rafters low gable wide eaves,bay window,multi-pane,photo front/brick detail','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
