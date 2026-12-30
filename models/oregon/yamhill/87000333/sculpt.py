# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000333 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: T-plan 1st 26x32ft tongue-groove siding gable wood shingles boxed eaves hip-roof front porch 4 turned posts 3 bays; photo small cottage porch + plat
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="87000333"
NAME='Cain House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'afeaa9cc-799f-4de0-9c18-d487d44d3f68','version':4,
  'outline':[[-123.0738879,45.2202046],[-123.0739945,45.2202885],[-123.0741076,45.2202171],[-123.073945,45.2200892],[-123.0738616,45.2201418],[-123.0739176,45.2201858],[-123.0738879,45.2202046]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.36, 0.3),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(318)
b.walls(3.4,mat="wall")
b.gable_roof(3.4,5.6)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.55,h=2.8,depth=2.2); b.chimney(0,0,6.2)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,3.4,3.65,10,12)  # JUDGE r1: boxed eave band missing
finish(b,'yamhill')
