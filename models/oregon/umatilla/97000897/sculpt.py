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
 {'gersId':'8a2b7418-cb13-41d5-962e-2a23a4447f6e','version':5,
  'outline':[[-119.196498,45.7425516],[-119.1966323,45.7425493],[-119.1966288,45.7424519],[-119.1963483,45.7424569],[-119.1963536,45.742605],[-119.1964998,45.7426024],[-119.196498,45.7425516]]},
]
footprints.use(FOOTPRINTS, name='Arlington Hotel')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='97000897'; AZ=135
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# c1882 2.5st Arlington Hotel 28x66ft, gable roof, shiplap/board-batten additions in L footprint, recessed corner entrance, 4/4+1/1 sash projecting cornices, brick chimney; photos viewed
b=B(REF,wall=(0.48, 0.4, 0.34),roof=(0.55, 0.52, 0.48),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.48, 0.4, 0.34)
EAVE=7; TOTAL=11.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=2.9,w=1.0,win_h=1.5)
porch_front(b,FRONT,0.5,2.0,3.2,3); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): gable steepened (TOTAL 10.5->11.6), wide frieze band, corner entrance porch widened
band(b,6.4,7.0,'trim',0.18)
finish(b,EAVE,TOTAL,['c1882 2.5st Arlington Hotel 28x66ft, gable roof, shiplap/board-batten additions in L footprint, recessed corner entrance, 4/4+1/1 sash projecting cornices, brick chimney; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 135'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=10,height_note='Eave/total from nomination stories/form and photos; see evidence')
