# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003722 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: Rural Gothic shiplap church 26x40ft steep gable, 4 triangular-arch windows/side, square louvered belfry+spire+cross north gable, 1965 narthex, 1929 south addition; photos N/E front, rear
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="82003722"
NAME='Macksburg Lutheran Church'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'022572d4-16b0-44ee-ad5c-248b87165a64','version':2,
  'outline':[[-122.657108,45.2134313],[-122.6571086,45.2133161],[-122.6567581,45.2133151],[-122.6567574,45.2134388],[-122.6567856,45.2134389],[-122.6567845,45.2136475],[-122.6569462,45.2136479],[-122.6569475,45.2134308],[-122.657108,45.2134313]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.92, 0.9, 0.85),roof=(0.3, 0.28, 0.27),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(4.457,9.271,7.9,21.9))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(0)
b.walls(4.3,mat="wall")
b.gable_roof(4.3,7.7,axis=[0,1])
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=True)
b.tower(0,9.2,2.1,10.1,roof_h=3.4); b.box('accent',b.cx,b.cy+9.2,13.2,14.45,0.2,0.2); b.box('accent',b.cx,b.cy+9.2,13.9,14.1,0.8,0.18)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy+9.2,7.6,7.85,2.45,2.45)  # JUDGE r1: belfry belt cornice missing vs photo; cross seated
finish(b,'clackamas')
