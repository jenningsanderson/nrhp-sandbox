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
 {'gersId':'34afd02a-e515-44ed-a878-daec012b89dc','version':2,
  'outline':[[-121.7877941,42.2230346],[-121.7876281,42.2229526],[-121.7875491,42.2230406],[-121.7877151,42.2231226],[-121.7877941,42.2230346]]},
]
footprints.use(FOOTPRINTS, name='Benson, Judge Henry L., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='81000496'; AZ=135
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1892 2st T-plan frame house, SE facade of two symmetrical octagonal towers with conical bell-cast witches-cap roofs/spires, center porch between towers, drop siding/weatherboard, elongated 1/1 sash; photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.4, 0.36, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=7; TOTAL=11.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=2.9,w=1.0,win_h=1.6)
tower_corner(b,FRONT,-1,5.4,9,4.4,octagon=True); tower_corner(b,FRONT,1,5.4,9,4.4,octagon=True)
porch_front(b,FRONT,0.66,2.4,3.4,4); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): octagonal witches-cap towers enlarged/raised, centre porch widened per SE photo
finish(b,EAVE,TOTAL,['1892 2st T-plan frame house, SE facade of two symmetrical octagonal towers with conical bell-cast witches-cap roofs/spires, center porch between towers, drop siding/weatherboard, elongated 1/1 sash; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 135'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=10,height_note='Eave/total from nomination stories/form and photos; see evidence')
