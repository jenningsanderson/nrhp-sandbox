# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100002598 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: Dutch/New England barn c1895 54x52ft steep metal gable, red drop siding/shiplap shingle lower fieldstone foundation boxed eaves, end sliding doors hayloft doors peak/second level, 501 doors; embedded colour photos (Photos PDF stub)
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="100002598"
NAME='Wennerberg, John B., Barn'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'e9de7ae2-7cde-48f4-af5f-996bfaa2c59b','version':2,
  'outline':[[-123.178309,45.290948],[-123.17831,45.290925],[-123.178087,45.290923],[-123.178084,45.291076],[-123.178306,45.291078],[-123.178307,45.29104],[-123.17842,45.291041],[-123.178422,45.290949],[-123.178309,45.290948]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.6, 0.28, 0.22),roof=(0.68, 0.64, 0.58),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(6.93,0.979,17.4,17.1))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(180)
b.walls(5.4,mat="wall")
b.gable_roof(5.4,11.0,axis=[1,0])
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.face_openings(0,3,0.2,3.8,w=2.4); b.face_openings(0,1,5.9,8.3,w=1.7)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('stone',b.cx,b.cy,0,0.8,17.4,17.1)  # JUDGE r1: fieldstone foundation under-read
finish(b,'yamhill')
