# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'95d53f37-da19-4110-bce6-6350c9333f92','version':2,
  'outline':[[-123.1020902,44.6358142],[-123.1021216,44.6359814],[-123.1021746,44.6359764],[-123.102183,44.6360208],[-123.1022449,44.6360149],[-123.102236,44.6359675],[-123.1022775,44.6359636],[-123.1022467,44.6357993],[-123.1020902,44.6358142]]},
]
footprints.use(FOOTPRINTS, name='Methodist Episcopal Church South')
from _t10_helpers import *
from _oregon_finish import finish
REF='79002110'; AZ=0
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# frame Gothic church,N front pointed-arch windows+fanlight,side lancets,clapboard,belfry/steeple removed c.1957 (not modelled),entry awning,photo N+side
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.0; TOTAL=9.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.0,arch=True,storefront=False,win_h=1.5)
awning_front(b,FRONT,3.2,0.55,1.3)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): steep front gable (TOTAL 8.8->9.8), fanlight and entry awning enlarged per N photo/Sec7 (belfry removed, not modelled)
awning_front(b,FRONT,3.4,0.68,1.7)
prism(b,b.cx,b.cy,0.7,6.2,7.3,'glass',n=12)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['frame Gothic church,N front pointed-arch windows+fanlight,side lancets,clapboard,belfry/steeple removed c.1957 (not modelled),entry awning,photo N+side','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
