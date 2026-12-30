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
 {'gersId':'21767d3a-73d6-46cb-a7a4-e3caacc46d9c','version':2,
  'outline':[[-123.1010051,44.0217326],[-123.1011148,44.0217942],[-123.1012139,44.0217029],[-123.1011043,44.0216413],[-123.1010051,44.0217326]]},
]
footprints.use(FOOTPRINTS, name='Morse, Wayne, Farm')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='99000066'; AZ=225
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1936 2st Colonial Revival wood-shingle house facing SW, simple gable roof green asphalt shingles, asymmetrical tiered plan, attached converted garage SE, central multi-flue chimney; auxiliary garage/stable excluded; photos viewed
b=B(REF,wall=(0.62, 0.55, 0.45),roof=(0.38, 0.42, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.62, 0.55, 0.45)
EAVE=6.5; TOTAL=10; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=2.9,w=1.0,win_h=1.4)
porch_front(b,FRONT,0.38,1.8,3.0,2); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): walls corrected white->wood-shingle tone, central multi-flue chimney enlarged
b.box('brick',b.cx,b.cy,7,11.2,1.6,1.6)
finish(b,EAVE,TOTAL,['1936 2st Colonial Revival wood-shingle house facing SW, simple gable roof green asphalt shingles, asymmetrical tiered plan, attached converted garage SE, central multi-flue chimney; auxiliary garage/stable excluded; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 225'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-80,height_note='Eave/total from nomination stories/form and photos; see evidence')
