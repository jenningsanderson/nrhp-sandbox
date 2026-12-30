# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 98000206 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1904 Queen Anne 1.5st hip, octagonal SE turret conical bellcast cap+finial, cutaway wrap veranda S+E Tuscan columns, cant bays E, steep S gable dormer, patterned shingle frieze; photos S/E
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="98000206"
NAME='Shinn, Horace J. and Ann S., Cottage'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'3071015b-2e36-4da7-a180-ce5013f64b71','version':2,
  'outline':[[-123.0706979,43.798777],[-123.0706984,43.798632],[-123.0705369,43.7986317],[-123.0705364,43.7987709],[-123.0706367,43.798771],[-123.0706364,43.798858],[-123.0707797,43.7988583],[-123.0707799,43.7987771],[-123.0706979,43.798777]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.84, 0.8, 0.71),roof=(0.33, 0.3, 0.27),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(4.018,-6.656,13.0,15.4))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(180)
b.walls(3.9,mat="wall")
b.gable_roof(3.9,7.4,hip=True)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.tower(5.2,-6.2,4.4,6.2,roof_h=3.6); b.porch(0,width_frac=0.85,h=3.35,depth=1.9); b.porch(1,width_frac=0.8,h=3.35,depth=1.9)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx+5.2,b.cy-6.2,9.8,10.7,0.18,0.18)  # JUDGE r1: turret finial missing
finish(b,'lane')
