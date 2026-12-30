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
 {'gersId':'45866905-37ff-40ab-b090-e882a1cda71d','version':2,
  'outline':[[-123.0928764,44.0546372],[-123.0932036,44.0546377],[-123.0932042,44.0544325],[-123.0928771,44.054432],[-123.0928764,44.0546372]]},
]
footprints.use(FOOTPRINTS, name='Palace Hotel')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='77001105'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1903 3st frame Palace Hotel, rectangular+W wings in footprint, hip roof bracketed eaves, veranda roof/columns wrapping S/E/N (balustrade removed 1929-34), 1/1 sash shiplap; photos viewed
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.42, 0.39, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.82, 0.78, 0.7)
EAVE=10; TOTAL=13; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.05,win_h=1.6)
porch_front(b,FRONT,0.96,2.6,3.7,7); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): central 2nd-level balcony + bracketed eave band + vertical sign added per photo (veranda retained)
balconies_front(b,FRONT,3,EAVE,1)
band(b,9.4,10.0,'trim',0.2)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c)
b.box('accent',_c[0]+_n[0]*0.8,_c[1]+_n[1]*0.8,3.5,9.5,1.0,0.4,yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]))
finish(b,EAVE,TOTAL,['1903 3st frame Palace Hotel, rectangular+W wings in footprint, hip roof bracketed eaves, veranda roof/columns wrapping S/E/N (balustrade removed 1929-34), 1/1 sash shiplap; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
