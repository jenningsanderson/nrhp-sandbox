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
 {'gersId':'e94d82d0-5d1a-4eb5-b948-ba92002bd717','version':3,
  'outline':[[-121.1311231,45.4504859],[-121.1314022,45.4504869],[-121.131403,45.4503791],[-121.1311239,45.4503781],[-121.1311231,45.4504859]]},
]
footprints.use(FOOTPRINTS, name='Balch Hotel')
from _t10_helpers import *
from _oregon_finish import finish
REF='87001469'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 3st rectangular brick hotel 40x72.5ft vernacular Italianate,W front,arched windows,corbelled cornice,concrete front porch,flat roof,photo W/S
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=10.5; TOTAL=11.1; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.0,arch=True,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.45,2.2,3.4,3)
band(b,10.0,10.5,'trim',0.12)
balconies_front(b,FRONT,3,EAVE,2)
# Independent review (separate agent, did not sculpt): W front porch widened/full-width and corbelled cornice band strengthened per W photo/Sec7 (3-bay front, concrete porch)
porch_front(b,FRONT,0.92,2.4,3.6,4)
band(b,9.9,10.5,'trim',0.20)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['3st rectangular brick hotel 40x72.5ft vernacular Italianate,W front,arched windows,corbelled cornice,concrete front porch,flat roof,photo W/S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
