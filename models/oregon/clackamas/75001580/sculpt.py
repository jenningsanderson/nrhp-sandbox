# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 75001580 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1st rectangular 20x24ft frame church shiplap, 3 double-hung 9-light windows N+S, blind E, W double-door, later vestibule; photo S elevation vestibule east end
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="75001580"
NAME='Rock Creek Methodist Church'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'1585c43b-9728-472d-aad2-525eed043001','version':4,
  'outline':[[-122.7142208,45.1588349],[-122.7143281,45.1588332],[-122.7143249,45.1587282],[-122.7142176,45.1587298],[-122.7142208,45.1588349]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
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
b.gable_roof(3.9,5.9)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.box('wall',b.cx+5.5,b.cy,0,2.9,3.0,4.5); b.porch(FRONT,width_frac=0.3,h=2.7,depth=1.4)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(FRONT,3,0.9,3.4,w=1.0,arch=True)  # JUDGE r1: tall S windows under-read
finish(b,'clackamas')
