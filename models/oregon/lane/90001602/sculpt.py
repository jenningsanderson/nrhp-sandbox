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
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='90001602'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1924 2st stucco/concrete junior high, square plan, flat roof, full entablature, rounded-pediment parapets, expansive windows between pilaster strips, arched N entry portico; photos viewed
b=B(REF,wall=(0.85, 0.82, 0.75),roof=(0.5, 0.48, 0.44),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.85, 0.82, 0.75)
EAVE=9; TOTAL=10.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,8.1,9.0,'trim',0.15)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.7,win_h=2.2)
pediment_front(b,FRONT,EAVE,10.2,0.30,0.6); crests(b,FRONT,EAVE,4)
# Independent review (separate agent, did not sculpt): arched N entry portico added (was pediment only), columns flanking
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,5.0,0.2,7.0)
columns_front(b,FRONT,4,7.0,2.0,0.34)
finish(b,EAVE,TOTAL,['1924 2st stucco/concrete junior high, square plan, flat roof, full entablature, rounded-pediment parapets, expansive windows between pilaster strips, arched N entry portico; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
