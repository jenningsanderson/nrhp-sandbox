# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93000456 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 2.5st Italianate 38x32ft +1st rear wing 30x24 + garage 30x24, weatherboard, boxed eaves, ornate 1-bay porch+balcony, polygonal bays, paired chimneys; photos NE/NW
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="93000456"
NAME='Vaughan, William Hatchette, House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'64beee76-7046-44c8-acd5-9fe041ede3fd','version':4,
  'outline':[[-122.552207,45.1709265],[-122.5523011,45.1710211],[-122.5525252,45.1709102],[-122.5523437,45.1707279],[-122.5522342,45.1707821],[-122.5523216,45.1708698],[-122.552207,45.1709265]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.52, 0.5, 0.46),roof=(0.38, 0.36, 0.34),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(155)
b.walls(6.6,mat="wall")
b.gable_roof(6.6,9.0)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.24,h=3.3,depth=1.7); b.chimney(-4,0,9.6); b.chimney(4,0,9.6)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,3.35,3.65,10,10)  # JUDGE r1: porch balcony band missing (simplified)
finish(b,'clackamas')
