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
from _oregon_builder import B,record
from _t10_helpers import *
from _oregon_finish import finish
REF='85003075'; AZ=90
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 2st+basement Eastlake T-plan drop siding steep cedar gable diamond shingles E verandah corner-angle,2st rectangular bay gable end,segmental-arch 1/1 sash,vergeboard quatrefoil/kingpost,photo E facade bay detail
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.35, 0.3, 0.26),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.8; TOTAL=10.8; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.62,2.2,3.3,4)
bay_front(b,FRONT,2,EAVE,0.78,3.2)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): steepened gable (TOTAL 9.6->10.8), widened E verandah and 2st bay per photo
finish(b,EAVE,TOTAL,['2st+basement Eastlake T-plan drop siding steep cedar gable diamond shingles E verandah corner-angle,2st rectangular bay gable end,segmental-arch 1/1 sash,vergeboard quatrefoil/kingpost,photo E facade bay detail','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
