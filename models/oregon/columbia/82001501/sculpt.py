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
REF='82001501'; AZ=270
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 2st Italianate frame house, low hip roof, W front, 6ft verandah wrapping W/S/E with turned columns, shiplap, 1/1 sash with shutters, rear kitchen wing in footprint; photos viewed
b=B(REF,wall=(0.55, 0.48, 0.4),roof=(0.38, 0.34, 0.3),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.38, 0.34))
b.colors['brick']=(0.55, 0.48, 0.4)
EAVE=7; TOTAL=9.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); band(b,0,1.0,'stone',0.1); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=2.8,w=1.0,win_h=1.6)
porch_front(b,FRONT,0.98,2.7,3.5,7); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): hip lowered (TOTAL 10.5->9.4), verandah deepened to 2.7m, spurious bay removed, bracketed eave band
band(b,6.5,7.0,'trim',0.18)
finish(b,EAVE,TOTAL,['2st Italianate frame house, low hip roof, W front, 6ft verandah wrapping W/S/E with turned columns, shiplap, 1/1 sash with shutters, rear kitchen wing in footprint; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-125,height_note='Eave/total from nomination stories/form and photos; see evidence')
