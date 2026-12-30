# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91001558 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: House c1910 1.5st Bungalow 30x46ft wood shingle, pavilion hip/gable E-W, projecting front/rear porches, raised concrete foundation; complex barn/shed/garage separate in photos
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="91001558"
NAME='Cochran--Rice Farm Complex'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'24cc7692-cef7-4584-b7bf-b1e4d56cd1b2','version':2,
  'outline':[[-123.0530431,43.8049337],[-123.0532018,43.8049958],[-123.0532264,43.8049631],[-123.0532478,43.8049715],[-123.0532777,43.8049316],[-123.053255,43.8049228],[-123.053268,43.8049055],[-123.053094,43.8048374],[-123.0530602,43.8048824],[-123.0530768,43.8048889],[-123.0530431,43.8049337]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.72, 0.64, 0.52),roof=(0.4, 0.36, 0.32),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(28)
b.walls(3.9,mat="wall")
b.gable_roof(3.9,6.2,hip=True)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.72,h=2.6,depth=2.0); b.chimney(0,0,6.8)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('stone',b.cx,b.cy,0,0.85,12,12)  # JUDGE r1: raised foundation under-read
finish(b,'lane')
