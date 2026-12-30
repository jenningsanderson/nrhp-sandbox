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
 {'gersId':'703c0c09-b6f9-43c2-9b54-30864d6b8f9a','version':1,
  'outline':[[-122.6855645,45.5193285],[-122.6857664,45.5193817],[-122.6857891,45.5193744],[-122.6858119,45.519367],[-122.685836,45.5193223],[-122.6858798,45.5192411],[-122.6858906,45.5192211],[-122.6856325,45.519153],[-122.6855772,45.519256],[-122.6855415,45.5193224],[-122.6855645,45.5193285]]},
]
footprints.use(FOOTPRINTS, name='Peck Bros. and Bartle Tire Service Company Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='03000072'; AZ=225
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1927 Mission Revival 2st stucco tire bldg, near-square with angled SW corner entry, flat roof tile coping, pilasters curvilinear capitals, blind-arch upper windows, large plate glass/transoms; photos viewed
b=B(REF,wall=(0.88, 0.84, 0.74),roof=(0.45,0.44,0.42),trim=(0.94, 0.92, 0.88),accent=(0.55, 0.42, 0.3))
b.colors['brick']=(0.88, 0.84, 0.74)
EAVE=8; TOTAL=9.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,7.5,8.1,'accent',0.14)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.3,arch=True,storefront=True,win_h=1.7)
awning_front(b,FRONT,4.0,0.9,1.4)
# Independent review (separate agent, did not sculpt): angled-corner arched entry + tile coping band added per photo
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,3.4,0.2,6.0)
band(b,7.9,8.4,'accent',0.2)
finish(b,EAVE,TOTAL,['1927 Mission Revival 2st stucco tire bldg, near-square with angled SW corner entry, flat roof tile coping, pilasters curvilinear capitals, blind-arch upper windows, large plate glass/transoms; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 225'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-80,height_note='Eave/total from nomination stories/form and photos; see evidence')
