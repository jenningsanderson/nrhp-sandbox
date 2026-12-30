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
 {'gersId':'8236f020-25bd-42bf-a612-0b0f33a43a87','version':2,
  'outline':[[-117.8495052,44.7773891],[-117.8495077,44.777684],[-117.8487904,44.777687],[-117.848792,44.7778907],[-117.8491184,44.7778894],[-117.8491176,44.7778032],[-117.8491893,44.7778029],[-117.8491897,44.777854],[-117.8493199,44.7778535],[-117.8493194,44.7777999],[-117.8493844,44.7777996],[-117.8493851,44.7778848],[-117.8496762,44.7778835],[-117.8496755,44.7778012],[-117.8497555,44.7778008],[-117.8497521,44.7773881],[-117.8495052,44.7773891]]},
]
footprints.use(FOOTPRINTS, name='Churchill School')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='08000182'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1926 Georgian Revival brick school, 1st over basement, hip shingle roof, pedimented columned S entrance, central cupola; 1963 W and 1972 E additions inside footprint; photos viewed
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.42, 0.38, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=5.0; TOTAL=8.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.2,win_h=1.4)
pediment_front(b,FRONT,EAVE,7.2,0.28,0.7); columns_front(b,FRONT,4,4.4,1.8,0.24)
prism(b,b.cx,b.cy,1.8,TOTAL-0.4,TOTAL+1.4,'trim',n=8); cone(b,b.cx,b.cy,2.1,TOTAL+1.4,TOTAL+3.2,'roof',n=8)
# Independent review (separate agent, did not sculpt): central cupola enlarged (r1.3->1.8, cap r2.1) per S elevation photo
band(b,0,1.2,'stone',0.12)
finish(b,EAVE,TOTAL,['1926 Georgian Revival brick school, 1st over basement, hip shingle roof, pedimented columned S entrance, central cupola; 1963 W and 1972 E additions inside footprint; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
