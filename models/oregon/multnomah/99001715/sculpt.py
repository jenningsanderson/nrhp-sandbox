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
 {'gersId':'1a9f3921-f222-4d6f-bcfc-5216c099a6db','version':1,
  'outline':[[-122.4305499,45.5004877],[-122.4305512,45.5005837],[-122.4305707,45.5005837],[-122.4305719,45.500619],[-122.4306305,45.5006191],[-122.4306309,45.5006328],[-122.4307811,45.5006326],[-122.4307808,45.5005658],[-122.4307945,45.5005659],[-122.4307962,45.5005019],[-122.4307747,45.5005019],[-122.4307745,45.5004376],[-122.4306282,45.5004375],[-122.4306286,45.50045],[-122.4305721,45.5004501],[-122.4305714,45.5004877],[-122.4305499,45.5004877]]},
]
footprints.use(FOOTPRINTS, name='Gresham Carnegie Library')
from _t10_helpers import *
from _oregon_finish import finish
REF='99001715'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st Tudor Revival brick Carnegie library,steep shake gable,half-timber/stucco entrance gable W,leaded bay windows N/E,decorative brick panels,photo SW+front
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.2; TOTAL=8.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.0,w=1.4,arch=False,storefront=False,win_h=1.5)
pediment_front(b,FRONT,EAVE,7.2,0.42,0.7)
bay_front(b,FRONT,1,EAVE,0.5,4.5)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): half-timber entrance gable strengthened (larger pediment + trim band) and leaded bay widened per SW photo/Sec7
pediment_front(b,FRONT,EAVE,8.3,0.52,1.0)
band(b,3.5,4.2,'trim',0.16)
bay_front(b,FRONT,1,EAVE,0.5,5.0)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st Tudor Revival brick Carnegie library,steep shake gable,half-timber/stucco entrance gable W,leaded bay windows N/E,decorative brick panels,photo SW+front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
