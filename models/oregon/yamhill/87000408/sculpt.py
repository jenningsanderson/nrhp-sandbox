# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000408 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: L-plan 2st shiplap gable boxed eaves 1/1 sash shed-roof front porch chamfered posts 25x34ft; photo gable front + plat
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="87000408"
NAME='Stuart, Dr., House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'9c27efbc-2ff9-427e-8c2d-5f0d40835cb3','version':4,
  'outline':[[-123.0731112,45.2216563],[-123.0731205,45.2216662],[-123.0730397,45.2217034],[-123.0730968,45.2217649],[-123.0731306,45.2217494],[-123.0731625,45.2217838],[-123.0732828,45.2217284],[-123.0731845,45.2216225],[-123.0731112,45.2216563]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.85, 0.83, 0.78),roof=(0.4, 0.38, 0.36),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(90)
b.walls(6.0,mat="wall")
b.gable_roof(6.0,8.6)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.5,h=2.9,depth=1.8); b.chimney(0,0,9.2)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,6.0,6.3,10,12)  # JUDGE r1: boxed eave band missing
finish(b,'yamhill')
