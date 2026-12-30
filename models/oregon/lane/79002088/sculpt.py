# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002088 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1.5st Gothic Revival T-form shiplap, main front gable E 16x20ft central entry porch, lancet door/transom, N wing 15x40ft recessed porch jigsaw trim, 4/4 sash, 2 brick chimneys ornate cast-tile; photos E front/chimney/W/S
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="79002088"
NAME='Campbell, Robert E., House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa','version':2,
  'outline':[[-123.0429017,44.0537015],[-123.042903,44.0537382],[-123.0430048,44.0537363],[-123.0430035,44.0536997],[-123.0429741,44.0537002],[-123.0429689,44.0535538],[-123.0428456,44.0535561],[-123.0428508,44.0537025],[-123.0429017,44.0537015]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.9, 0.87, 0.8),roof=(0.4, 0.37, 0.34),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(90)
b.walls(4.6,mat="wall")
b.gable_roof(4.6,8.4)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=True)
b.porch(FRONT,width_frac=0.6,h=3.0,depth=1.8); b.chimney(0,4,9.0); b.chimney(0,-4,9.0)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('brick',b.cx,b.cy+4,8.2,9.2,1.1,1.1)  # JUDGE r1: ornate chimney cap under-scale
finish(b,'lane')
