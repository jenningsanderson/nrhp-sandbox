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
 {'gersId':'4bd0eb6e-6030-403c-86be-7bf9789944bb','version':1,
  'outline':[[-122.6414566,45.5377061],[-122.6415547,45.5377058],[-122.6415551,45.537766],[-122.6416844,45.5377656],[-122.6416843,45.5377452],[-122.6417841,45.5377449],[-122.6417833,45.5376388],[-122.6415375,45.5376396],[-122.6415377,45.5376665],[-122.6414564,45.5376667],[-122.6414566,45.5377061]]},
]
footprints.use(FOOTPRINTS, name='Doernbecher, Frank Silas, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='78002311'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# c1903 Tudor Revival 2.5st mansion, cedar shingle walls, stucco/half-timber gables, hip roof with gablets/dormers bell-cast eaves, S main facade, porte-cochere/entrance porch, massive brick chimneys, leaded panes; photos viewed
b=B(REF,wall=(0.62, 0.52, 0.42),roof=(0.38, 0.34, 0.3),trim=(0.85, 0.8, 0.7),accent=(0.45, 0.32, 0.24))
b.colors['brick']=(0.62, 0.52, 0.42)
EAVE=7.5; TOTAL=11.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); band(b,0,1.1,'stone',0.12); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=2.8,w=1.0,arch=True,win_h=1.5)
porch_front(b,FRONT,0.75,3.2,3.8,6); dormers_front(b,FRONT,4,EAVE,TOTAL); chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): porte-cochere widened/deepened, fourth dormer, bay added per photo
bay_front(b,FRONT,2,EAVE,0.8,3.2)
finish(b,EAVE,TOTAL,['c1903 Tudor Revival 2.5st mansion, cedar shingle walls, stucco/half-timber gables, hip roof with gablets/dormers bell-cast eaves, S main facade, porte-cochere/entrance porch, massive brick chimneys, leaded panes; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
