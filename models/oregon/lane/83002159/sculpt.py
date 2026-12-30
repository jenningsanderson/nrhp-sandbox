# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83002159 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1914 2st shiplap hospital 38x56ft gable ridge long axis, cross gables sides, full-width 2st front S veranda solid railings, overhanging eaves brackets; photos S/E/W/N
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="83002159"
NAME='Springfield General Hospital'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'40a0a9f3-ab2c-4759-8663-95666dd42445','version':2,
  'outline':[[-123.0142843,44.0515431],[-123.0142794,44.051764],[-123.0143652,44.051765],[-123.0143656,44.0517496],[-123.0144474,44.0517506],[-123.014452,44.051545],[-123.0142843,44.0515431]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.84, 0.8, 0.72),roof=(0.38, 0.35, 0.32),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(180)
b.walls(7.6,mat="wall")
b.gable_roof(7.6,10.2,axis=[0,1])
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.98,h=3.8,depth=2.4); b.porch(FRONT,width_frac=0.98,h=7.4,depth=2.4)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,3.8,4.1,12,20)  # JUDGE r1: veranda solid railing band missing
finish(b,'lane')
