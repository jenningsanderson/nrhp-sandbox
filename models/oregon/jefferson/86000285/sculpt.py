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
 {'gersId':'a918b34b-761e-4a80-9cdd-1496a5815291','version':1,
  'outline':[[-121.1786108,44.5875368],[-121.178746,44.5875933],[-121.1789896,44.5872978],[-121.1788543,44.5872412],[-121.1786108,44.5875368]]},
]
footprints.use(FOOTPRINTS, name='Oregon Trunk Passenger and Freight Station')
from _t10_helpers import *
from _oregon_finish import finish
REF='86000285'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 1st wood frame 30x115ft shiplap+vertical base,shingle hipped roof broad eaves,2 brick chimneys,sliding freight doors S,4/4 windows,shallow telegraph bay W,photo long elevations
b=B(REF,wall=(0.88, 0.82, 0.7),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=4.6; TOTAL=9.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
chimneys(b,2,TOTAL);bay_front(b,FRONT,1,EAVE,0.82,2.4)
# Independent review (tranche13, separate agent, did not sculpt): hip roof steepened (EAVE 4.2->4.6, TOTAL 7.6->9.2) and non-historic porch canopy removed; string-course band added
band(b,2.9,3.15,'trim',0.1);band(b,0.55,1.15,'accent',0.09)
finish(b,EAVE,TOTAL,['1st wood frame 30x115ft shiplap+vertical base,shingle hipped roof broad eaves,2 brick chimneys,sliding freight doors S,4/4 windows,shallow telegraph bay W,photo long elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
