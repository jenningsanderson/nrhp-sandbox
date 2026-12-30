# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000344 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1st Classic Revival clapboard 28x54ft medium gable eave SE street, rear shed wing, small front porch lattice; photo white gable house porch + plat
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="87000344"
NAME='Diehl--Seitters House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'0b42a8e1-3b40-4bc7-b1d1-de35cb680296','version':2,
  'outline':[[-123.080877,45.220646],[-123.081058,45.220821],[-123.081145,45.220776],[-123.080964,45.220601],[-123.080877,45.220646]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.42, 0.4),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(144)
b.walls(3.4,mat="wall")
b.gable_roof(3.4,5.8)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.34,h=2.6,depth=1.5); b.chimney(0,0,6.4)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,3.4,3.65,10,16)  # JUDGE r1: eave cornice band missing
finish(b,'yamhill')
