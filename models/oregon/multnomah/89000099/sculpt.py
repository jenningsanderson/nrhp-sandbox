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
REF='89000099'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# Bagdad Theatre Mission/Spanish Colonial stucco, lot-filling varied heights N 3.5st/mid 3/S 5, truncated hip red tile roof N half, flat theatre/S roofs, N storefronts tile hoods, casements blind arches balconets, vertical sign; photos viewed
b=B(REF,wall=(0.86, 0.8, 0.68),roof=(0.62, 0.36, 0.26),trim=(0.94, 0.92, 0.88),accent=(0.5, 0.36, 0.26))
b.colors['brick']=(0.86, 0.8, 0.68)
EAVE=13; TOTAL=20; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE)
hip_prism(b,b.cx,b.cy+8,30,19,EAVE,16.5,over=0.5)
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.2,arch=True,storefront=True,win_h=1.6)
awning_front(b,FRONT,4.4,0.9,3.2); balconies_front(b,FRONT,3,EAVE,3)
a,c=b.edges()[FRONT]; mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; n,L=b.outward(a,c)
b.box('accent',mx+n[0]*1.2,my+n[1]*1.2,3,20,1.6,0.6)
# Independent review (separate agent, did not sculpt): vertical sign raised/enlarged (TOTAL 16.5->20), marquee awning deepened per historic photo
finish(b,EAVE,TOTAL,['Bagdad Theatre Mission/Spanish Colonial stucco, lot-filling varied heights N 3.5st/mid 3/S 5, truncated hip red tile roof N half, flat theatre/S roofs, N storefronts tile hoods, casements blind arches balconets, vertical sign; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
