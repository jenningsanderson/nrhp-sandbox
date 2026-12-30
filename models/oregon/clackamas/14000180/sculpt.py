# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 14000180 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1st+basement Georgian Revival Carnegie library 58x68ft red/yellow brick, paired pilasters, central pedimented portico, window bands, modillion entablature; embedded colour photos primary facade (Photos PDF not digitized)
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="14000180"
NAME='Oregon City Carnegie Library'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'50ae14cc-ad15-4672-8623-f7401cf11628','version':2,
  'outline':[[-122.6040953,45.3554206],[-122.6042195,45.3554815],[-122.6042662,45.3554345],[-122.6042817,45.3554421],[-122.6043387,45.3553848],[-122.6043257,45.3553784],[-122.6043792,45.3553247],[-122.6042428,45.3552576],[-122.6042358,45.3552646],[-122.6041719,45.3552331],[-122.6043016,45.3551031],[-122.604273,45.355089],[-122.6042401,45.3551219],[-122.604101,45.3550534],[-122.6040818,45.3550726],[-122.6040534,45.3550586],[-122.6039767,45.3551356],[-122.6039553,45.3551251],[-122.6038078,45.3552734],[-122.6038236,45.3552811],[-122.603746,45.3553594],[-122.6037723,45.3553723],[-122.6037515,45.3553933],[-122.6038898,45.3554611],[-122.6039952,45.3553548],[-122.6041066,45.3554093],[-122.6040953,45.3554206]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.58, 0.3, 0.24),roof=(0.4, 0.38, 0.35),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(270)
b.walls(5.8,mat="wall")
b.flat_roof(5.8)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.35,h=5.2,depth=2.4); b.box('trim',b.cx,b.cy,5.8,6.4,14,14)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('stone',b.cx,b.cy,0,0.8,30,30)  # JUDGE r1: basement plinth missing (simplified band)
finish(b,'clackamas')
