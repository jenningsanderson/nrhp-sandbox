# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000832 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1954 Wade Pipes square main volume around courtyard, white stucco, dark vertical-board flat gables, cedar shingle hip, open front porch iron rods, 2st 3-sided bay east, daylight basement, brick chimney; photos N/E
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
from _oregon_rematch_builder import *
REF="90000832"
NAME='Bates, John M. and Elizabeth, House No. 4'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'45e2adea-1920-40f9-938b-aac72e6f3c52','version':1,
  'outline':[[-122.7181243,45.4043883],[-122.7181374,45.4044142],[-122.7182475,45.4043868],[-122.7181482,45.4041901],[-122.7180336,45.4042186],[-122.7180441,45.4042392],[-122.7179353,45.4042663],[-122.7179587,45.4043128],[-122.7179154,45.4043235],[-122.7179449,45.4043821],[-122.7179874,45.4043716],[-122.7180094,45.4044151],[-122.718019,45.4044128],[-122.7180421,45.4044586],[-122.7180391,45.404471],[-122.7180082,45.4044672],[-122.7179924,45.4045314],[-122.7180068,45.4045332],[-122.7179965,45.4045748],[-122.7180749,45.4045842],[-122.7180771,45.4045749],[-122.7181174,45.4045798],[-122.7181143,45.4045926],[-122.7182183,45.4046052],[-122.7182499,45.4044766],[-122.718142,45.4044635],[-122.7181376,45.4044813],[-122.7181298,45.4044803],[-122.7181371,45.4044507],[-122.7181442,45.404449],[-122.7181297,45.4044203],[-122.718121,45.4044225],[-122.718106,45.4043928],[-122.7181243,45.4043883]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.93, 0.92, 0.88),roof=(0.36, 0.3, 0.24),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24))
# The listed building is only part of this footprint: centre x, y, width, depth in metres.
b.set_pts(rect(-0.024,-13.422,18.6,19.4,math.radians(19)))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(19)
b.walls(3.6,mat="wall")
b.gable_roof(3.6,7.0,hip=True)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.5,h=2.9,depth=2.0); b.box('wall',b.cx+8,b.cy,0,6.2,3.0,5.0); b.chimney(2,2,8.2)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('accent',b.cx+8,b.cy,6.2,6.5,3.4,5.4)  # JUDGE r1: east bay cap/dark board gable read missing
finish(b,'clackamas')
