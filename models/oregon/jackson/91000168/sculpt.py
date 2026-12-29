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
REF='91000168'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st wood-frame ranger office,shiplap,medium wood-shingle gable,projecting centre gable porch timber posts,6/1 sash; residence/garage in station complex,photo office
b=B(REF,wall=(0.5, 0.42, 0.32),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=3.6; TOTAL=6.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.4,1.8,2.9,2)
# Independent review (separate agent, did not sculpt): held confirmed (office+residence/other buildings merged in cross footprint); projecting centre gable porch enlarged per office photo/Sec7
porch_front(b,FRONT,0.52,2.2,3.3,2)
pediment_front(b,FRONT,3.3,5.0,0.4,1.8)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st wood-frame ranger office,shiplap,medium wood-shingle gable,projecting centre gable porch timber posts,6/1 sash; residence/garage in station complex,photo office','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 27x37m cross merges office+residence/other station buildings; one gabled volume misrepresents separate buildings',mismatch='HELD footprint 27x37m cross merges office+residence/other station buildings; one gabled volume misrepresents separate buildings',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
