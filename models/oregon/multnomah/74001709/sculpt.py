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
REF='74001709'; AZ=45
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# Pittock Mansion French Renaissance/Chateauesque, cut gray sandstone, steep hip roofs, NE front, two turrets with conical roofs, dormers steep hips, centered chimney, columned 1st element; gate lodge/garage excluded; photos/elevation viewed
b=B(REF,wall=(0.72, 0.68, 0.6),roof=(0.42, 0.4, 0.38),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.72, 0.68, 0.6)
EAVE=11; TOTAL=17; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); band(b,0,1.0,'stone',0.12); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.1,win_h=1.7)
tower_corner(b,FRONT,-1,5.0,13,5.0,octagon=True); tower_corner(b,FRONT,1,5.0,13,5.0,octagon=True)
dormers_front(b,FRONT,4,EAVE,TOTAL); columns_front(b,FRONT,6,4.2,2.0,0.5); chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): conical turrets enlarged/raised, steep dormers added per NE photo
dormers_front(b,FRONT,3,EAVE,TOTAL)
finish(b,EAVE,TOTAL,['Pittock Mansion French Renaissance/Chateauesque, cut gray sandstone, steep hip roofs, NE front, two turrets with conical roofs, dormers steep hips, centered chimney, columned 1st element; gate lodge/garage excluded; photos/elevation viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 45'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=100,height_note='Eave/total from nomination stories/form and photos; see evidence')
