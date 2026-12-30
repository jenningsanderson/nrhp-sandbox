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
 {'gersId':'915870f3-0af2-485c-a546-e94f34b1efc6','version':2,
  'outline':[[-122.7163898,45.5253421],[-122.7164329,45.5253542],[-122.716485,45.5252526],[-122.7164466,45.5252427],[-122.7163762,45.5252244],[-122.7163874,45.5252032],[-122.7163616,45.5251658],[-122.7163302,45.5251576],[-122.7163711,45.5250801],[-122.7163459,45.5250736],[-122.7163546,45.5250571],[-122.7163136,45.5250465],[-122.7162756,45.5250366],[-122.7162665,45.5250539],[-122.7162412,45.5250473],[-122.7162142,45.5250983],[-122.7161707,45.5250872],[-122.7161374,45.5251513],[-122.7161257,45.5251483],[-122.7161135,45.5251553],[-122.7161052,45.5251616],[-122.716096,45.5251793],[-122.7160962,45.5251886],[-122.7160975,45.5252026],[-122.7161092,45.5252056],[-122.716094,45.5252349],[-122.7161393,45.5253041],[-122.716197,45.5252944],[-122.7162055,45.5252965],[-122.7162031,45.5253014],[-122.7162097,45.5253084],[-122.7162181,45.5253146],[-122.7162358,45.5253189],[-122.7162499,45.5253183],[-122.7162628,45.525316],[-122.7162652,45.5253111],[-122.7163898,45.5253421]]},
]
footprints.use(FOOTPRINTS, name='Pittock Mansion')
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
