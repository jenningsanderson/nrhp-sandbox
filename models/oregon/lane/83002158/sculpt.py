# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83002158 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 2.5st Craftsman cast concrete block 30x75ft axis E-W hip bell-cast eaves outriggers hip dormers each slope, faces W Oak, wraparound porch; photos W/S/N
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="83002158"
NAME='Alpha Tau Omega Fraternity House (Old)'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'44c94e07-102d-45e5-989c-0e1c4c0e56ba','version':2,
  'outline':[[-123.0910275,44.047171],[-123.0907099,44.0471713],[-123.0907101,44.0472778],[-123.0907779,44.0472778],[-123.0907779,44.0472841],[-123.0907779,44.0472904],[-123.0907779,44.0473417],[-123.0908181,44.0473417],[-123.090818,44.0473197],[-123.0908977,44.0473195],[-123.0908975,44.0472904],[-123.0908976,44.0472777],[-123.0910277,44.0472775],[-123.0910275,44.047171]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.72, 0.68, 0.62),roof=(0.36, 0.34, 0.32),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(-1.272,-5.33,25.4,11.8))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(270)
b.walls(7.2,mat="wall")
b.gable_roof(7.2,11.8,hip=True)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(3,width_frac=0.9,h=3.4,depth=2.6); b.box('wall',b.cx,b.cy+4,7.2,9.4,6,3); b.chimney(-6,0,12.2)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(3,4,7.8,9.2,w=0.9)  # JUDGE r1: dormer windows missing
finish(b,'lane')
