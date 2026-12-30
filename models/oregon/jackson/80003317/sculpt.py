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
 {'gersId':'7b301a73-9a33-49d1-b1a8-c3d78e9c6302','version':3,
  'outline':[[-122.7173393,42.1996001],[-122.7175276,42.1995351],[-122.7174749,42.1994512],[-122.7172865,42.1995163],[-122.7173393,42.1996001]]},
]
footprints.use(FOOTPRINTS, name='Coolidge, Orlando, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='80003317'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# c1875 1.5st L Italianate, lap siding, bracketed cornice, three gables, E front door, 1929 bungalow porch with deck above, N/S bay windows, two brick chimneys; photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.4, 0.36, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.35, 0.4, 0.38))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=5.0; TOTAL=9.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=2.8,w=1.0,win_h=1.4)
porch_front(b,FRONT,0.9,2.6,3.4,6); balconies_front(b,FRONT,2,EAVE,1)
bay_front(b,FRONT,2,EAVE,0.22,3.4); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): steepened gables (TOTAL 8.5->9.8), bungalow porch widened, bay enlarged per photo
band(b,4.6,5.0,'trim',0.16)
finish(b,EAVE,TOTAL,['c1875 1.5st L Italianate, lap siding, bracketed cornice, three gables, E front door, 1929 bungalow porch with deck above, N/S bay windows, two brick chimneys; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
