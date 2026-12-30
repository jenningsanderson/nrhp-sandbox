# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 06000662 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1.5st Craftsman square-plan weatherboard, side gable composition roof wide bargeboards brackets, large E gable dormer 6 casements, E entry porch grouped posts, N porch, 6/1 sash, brick chimneys; photos E/N/W + detached garage
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="06000662"
NAME='Marx--Schaefers House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'3227ba9f-3b87-40a1-a92e-6604ac83ecc6','version':2,
  'outline':[[-123.097473,44.0409446],[-123.0975132,44.0409449],[-123.0975137,44.0409025],[-123.0974778,44.0409023],[-123.0974784,44.0408526],[-123.0972393,44.0408513],[-123.0972386,44.0409171],[-123.0972874,44.0409174],[-123.097287,44.0409555],[-123.0973485,44.0409558],[-123.0973483,44.0409723],[-123.0974215,44.0409727],[-123.0974216,44.0409601],[-123.0974728,44.0409604],[-123.097473,44.0409446]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.88, 0.85, 0.78),roof=(0.4, 0.37, 0.34),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(-2.452,-1.979,13.0,13.2))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(90)
b.walls(3.9,mat="wall")
b.gable_roof(3.9,7.0,axis=[1,0])
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(1,width_frac=0.72,h=3.1,depth=2.6); b.box('wall',b.cx+5,b.cy,3.9,6.2,3.5,5.5); b.chimney(3,3,7.8); b.chimney(-3,-3,7.8)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(1,3,4.3,5.9,w=0.9)  # JUDGE r1: dormer casements missing
finish(b,'lane')
