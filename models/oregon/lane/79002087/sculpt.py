# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002087 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1914 Oregon Electric Station 1st red brick Georgian Revival central 58x36ft 25ft high 3 arched lights N+S, wings 41x30ft E+W, copper marquee S entries, stone lintels/voussoirs, balustrade/cornice, hip roofs; photos S/E + plan
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="79002087"
NAME='Oregon Electric Railway Passenger Station'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'60701f1f-35ca-458b-bad1-4e372eb62723','version':2,
  'outline':[[-123.0925262,44.0547469],[-123.0925268,44.0545127],[-123.0923721,44.0545125],[-123.0923722,44.0545029],[-123.0921391,44.0545026],[-123.0921391,44.0545107],[-123.0919852,44.0545105],[-123.0919849,44.0545997],[-123.0921358,44.0545999],[-123.0921358,44.0546094],[-123.0921802,44.0546095],[-123.0921802,44.0546279],[-123.0921857,44.0546279],[-123.0921857,44.0546385],[-123.0921341,44.0546385],[-123.0921341,44.0546146],[-123.0919675,44.0546144],[-123.0919674,44.0546373],[-123.0919222,44.0546373],[-123.0919222,44.0546639],[-123.0919035,44.0546639],[-123.0919033,44.0547438],[-123.0919263,44.0547438],[-123.0919261,44.0548001],[-123.0922472,44.0548005],[-123.0922473,44.0547836],[-123.0926076,44.054784],[-123.0926077,44.0547554],[-123.0922563,44.0547549],[-123.0922563,44.0547465],[-123.0925262,44.0547469]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.52, 0.28, 0.22),roof=(0.38, 0.34, 0.32),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(-6.198,-11.247,43.3,10.7))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(180)
b.walls(5.2,mat="wall")
b.gable_roof(5.2,7.6,hip=True)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=True)
b.box('wall',b.cx,b.cy,0,6.8,17.7,10.7); b.box('roof',b.cx,b.cy,6.8,7.6,18.2,11.2); b.porch(0,width_frac=0.35,h=4.4,depth=2.6); b.box('trim',b.cx,b.cy,5.2,5.7,43.3,10.7)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(0,3,1.2,5.6,w=1.8,arch=True)  # JUDGE r1: 3 central arches under-read vs photo
finish(b,'lane')
