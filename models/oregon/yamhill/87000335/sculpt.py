# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000335 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 2st brick Commercial Club-Stuckey 60x70ft common bond rowlock/soldier cornice title blocks 1911, stringcourse, 4-bay 2nd 1/1 sash transoms, 3-bay 1st two storefronts central arched entry; photo front + plat. Modelled at text dims in merged block
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="87000335"
NAME='Oregon Mutual Merchant Fire Insurance Association Office'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'b8b16bb9-26c6-4c09-9528-859d21f71ba2','version':2,
  'outline':[[-123.075585,45.22067],[-123.076206,45.220333],[-123.076047,45.220187],[-123.075794,45.220324],[-123.07573,45.220265],[-123.075632,45.220317],[-123.075567,45.220258],[-123.075388,45.220355],[-123.075484,45.220443],[-123.075392,45.220493],[-123.075585,45.22067]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.62, 0.44, 0.36),roof=(0.42, 0.4, 0.38),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(-3.767,-6.768,18.3,21.3,math.radians(-38)))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(45)
b.walls(7.6,mat="wall")
b.flat_roof(7.6)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.9,h=3.6,depth=1.2); b.box('trim',b.cx,b.cy,7.6,8.2,18.3,21.3)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(FRONT,4,4.6,7.0,w=1.2)  # JUDGE r1: 4-bay upper sash under-read
finish(b,'yamhill')
