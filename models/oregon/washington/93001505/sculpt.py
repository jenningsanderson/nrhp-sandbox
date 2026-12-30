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
 {'gersId':'31304873-67a3-41ae-a942-04c8f9d9c27d','version':1,
  'outline':[[-123.1136149,45.5193686],[-123.1136152,45.5195595],[-123.1137782,45.5195593],[-123.1137778,45.5193684],[-123.1136149,45.5193686]]},
]
footprints.use(FOOTPRINTS, name='First Church of Christ Scientist')
from _t10_helpers import *
from _oregon_finish import finish
REF='93001505'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st Georgian Revival red-brick church,hipped roof,Palladian/arched windows,projecting entrance bay,photo front c.1917-20
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.2; TOTAL=9.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.3,arch=True,storefront=False,win_h=1.5)
columns_front(b,FRONT,2,4.6,1.2,0.26)
pediment_front(b,FRONT,EAVE,6.8,0.34,0.7)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): hip roof raised (TOTAL 8.6->9.4), Palladian tall arched window band and projecting entrance bay strengthened per front photo/Sec7
panels(b,FRONT,8,0.8,4.5,w=1.4,arch=True)
columns_front(b,FRONT,2,5.0,1.5,0.3)
pediment_front(b,FRONT,EAVE,7.2,0.4,0.9)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st Georgian Revival red-brick church,hipped roof,Palladian/arched windows,projecting entrance bay,photo front c.1917-20','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
