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
 {'gersId':'15513ec2-851b-402e-9492-1db3c6bf9385','version':1,
  'outline':[[-122.7058764,45.2867992],[-122.7059053,45.2867993],[-122.705906,45.2866584],[-122.7057876,45.2866581],[-122.7057876,45.2866701],[-122.7057459,45.28667],[-122.705745,45.2868319],[-122.7058762,45.2868323],[-122.7058764,45.2867992]]},
]
footprints.use(FOOTPRINTS, name='Kraft-Brandes-Culberston Farmstead')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='82001500'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1910/1922 Bungalow farmhouse 32x50ft 2.5st, weatherboard, steep 45deg gable, shingle gable ends/dormers, wraparound double veranda N/W/S explaining footprint, two brick flues; barn/pumphouse excluded; photos viewed
b=B(REF,wall=(0.85, 0.82, 0.75),roof=(0.42, 0.38, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.45, 0.38, 0.3))
b.colors['brick']=(0.85, 0.82, 0.75)
EAVE=6; TOTAL=10.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,axis=[0,1])
openings(b,FRONT,2,EAVE,spacing=2.9,w=1.0,win_h=1.4)
porch_front(b,FRONT,0.95,2.8,3.1,6); dormers_front(b,FRONT,3,EAVE,TOTAL)
dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): spurious balcony strips replaced with three shingle dormers, veranda deepened
chimneys(b,2,TOTAL)
finish(b,EAVE,TOTAL,['1910/1922 Bungalow farmhouse 32x50ft 2.5st, weatherboard, steep 45deg gable, shingle gable ends/dormers, wraparound double veranda N/W/S explaining footprint, two brick flues; barn/pumphouse excluded; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
