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
REF='78002278'; AZ=90
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# High Victorian Italianate H-plan courthouse 73x116ft,end blocks 3st+basement centre 2st,granite basement,brick/stucco,central clock tower,photo E front
b=B(REF,wall=(0.8, 0.72, 0.6),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=11.5; TOTAL=21.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,14.5,mat='roof',hip=True)
openings(b,FRONT,3,EAVE,spacing=3.6,w=1.1,arch=True,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy,2.8,11.5,17.0,'wall',n=8)
cone(b,b.cx,b.cy,3.4,17.0,21.0,'roof',n=8)
columns_front(b,FRONT,4,6.0,1.6,0.3)
band(b,0,1.4,'stone',0.14)
# Independent review (separate agent, did not sculpt): clock tower enlarged/heightened toward E entrance pavilion per E photo/Sec7 (tower over pediment, clock block, pyramidal roof)
prism(b,b.cx+8,b.cy,3.1,11.5,17.5,'wall',n=8)
cone(b,b.cx+8,b.cy,3.7,17.5,21.8,'roof',n=8)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['High Victorian Italianate H-plan courthouse 73x116ft,end blocks 3st+basement centre 2st,granite basement,brick/stucco,central clock tower,photo E front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
