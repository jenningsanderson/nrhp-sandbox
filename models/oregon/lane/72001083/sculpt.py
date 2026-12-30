# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 72001083 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: Villard Hall 1885-86 brick/concrete 115x69ft 2st+basement long faces E/W, corner towers troncs des pyramides pale mansard, pseudo-rustication, arched 1st windows, 2nd 7 E/W 1-3-1 central salient, modillion cornice balustrade; photos E/S. Duplicate 72001082 Deady separate
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="72001083"
NAME='Villard Hall'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'9edd8339-ccb2-4241-a01b-77e80563aee3','version':2,
  'outline':[[-123.07671,44.0469331],[-123.0767092,44.0469499],[-123.0766262,44.046951],[-123.076629,44.0470409],[-123.0765944,44.0470409],[-123.0765497,44.047041],[-123.0765498,44.0470045],[-123.0764339,44.0470044],[-123.0762903,44.0470043],[-123.0762903,44.0473074],[-123.0767032,44.0473077],[-123.076704,44.0472495],[-123.0772283,44.0472553],[-123.0772399,44.0472172],[-123.0772733,44.0472134],[-123.0772692,44.0470606],[-123.0772384,44.0470607],[-123.0772353,44.0469937],[-123.0772077,44.0469945],[-123.0772025,44.0469044],[-123.0769269,44.0469059],[-123.0769282,44.0469315],[-123.07671,44.0469331]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.5, 0.44, 0.38),roof=(0.8, 0.78, 0.73),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(26.916,7.142,35.0,21.0))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(90)
b.walls(9.0,mat="wall")
b.gable_roof(9.0,13.5,hip=True)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=True)
b.tower(-15,-8,4.5,11.5,roof_h=3.5); b.tower(15,-8,4.5,11.5,roof_h=3.5); b.tower(-15,8,4.5,11.5,roof_h=3.5); b.tower(15,8,4.5,11.5,roof_h=3.5)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,9.0,9.5,35,21)  # JUDGE r1: cornice/balustrade band missing
finish(b,'lane')
