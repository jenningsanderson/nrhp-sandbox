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
 {'gersId':'217f99aa-d405-4c9b-b40b-5730e7bb0d58','version':2,
  'outline':[[-123.2040218,44.219668],[-123.2041003,44.2196666],[-123.2040977,44.2195904],[-123.2038203,44.2195952],[-123.2038227,44.2196669],[-123.2039771,44.2196643],[-123.2039769,44.2196576],[-123.2040214,44.2196568],[-123.2040218,44.219668]]},
]
footprints.use(FOOTPRINTS, name='Lee, Dr. Norman L., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='77001108'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1878 2st clapboard house, E gable front with entrance porch and upper balcony, 1st rear kitchen shed in long footprint, double-hung sash, ridge chimney; photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.29, 0.26),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=6.0; TOTAL=9.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); band(b,0,0.5,'stone',0.1); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.0,win_h=1.5)
porch_front(b,FRONT,0.95,2.4,3.4,6); balconies_front(b,FRONT,2,EAVE,1); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): E entrance porch widened/deepened with balcony retained, frieze band added per photo
band(b,5.6,6.0,'trim',0.14)
finish(b,EAVE,TOTAL,['1878 2st clapboard house, E gable front with entrance porch and upper balcony, 1st rear kitchen shed in long footprint, double-hung sash, ridge chimney; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
