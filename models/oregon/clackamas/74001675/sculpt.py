# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001675 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1859 saltbox 2st east front 1st rear lean-to, lapped siding, large brick chimney west slope, box cornice returns, small front porch; photo SE saltbox form. REASSIGNED 23cf0b21 Dibble Museum places inside
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import math
from _oregon_rematch_builder import B,finish
REF="74001675"
NAME='Dibble, Horace L., House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194','version':2,
  'outline':[[-122.579967,45.1424197],[-122.5800865,45.1424498],[-122.5801244,45.1423744],[-122.5800049,45.1423443],[-122.579967,45.1424197]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.55, 0.53, 0.48),roof=(0.25, 0.23, 0.21),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(110)
b.walls(5.2,mat="wall")
b.gable_roof(5.2,8.2)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.3,h=2.8,depth=1.6); b.chimney(-2,0,8.8)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('brick',b.cx-2,b.cy,7.8,8.9,0.9,0.9)  # JUDGE r1: large brick chimney under-scale vs photo
finish(b,'clackamas')
