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
 {'gersId':'0e8e33c6-36c4-49e8-8871-6b2b1d64ad03','version':3,
  'outline':[[-122.6901363,45.5253075],[-122.6901297,45.525079],[-122.6899121,45.5250821],[-122.6899115,45.5250646],[-122.6897297,45.5250672],[-122.6897304,45.5250893],[-122.689526,45.5250922],[-122.6895325,45.525316],[-122.6898364,45.525313],[-122.6901363,45.5253075]]},
]
footprints.use(FOOTPRINTS, name='First Church of Christ, Scientist')
from _t10_helpers import *
from _oregon_finish import finish
REF='78002314'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 3st Beaux Arts Classicism cut-stone church,rectangular S-oriented,domed auditorium core,pedimented portico,arched windows,photo S main facade
b=B(REF,wall=(0.72, 0.68, 0.6),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=11.0; TOTAL=18.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=4.0,w=1.5,arch=True,storefront=False,win_h=2.6)
prism(b,b.cx,b.cy,6.2,11.0,12.2,'trim',n=18)
dome(b,b.cx,b.cy,6.0,12.2,18.0,'accent',n=18)
columns_front(b,FRONT,6,8.0,1.8,0.5)
pediment_front(b,FRONT,8.0,10.6,0.52,1.4)
crests(b,FRONT,EAVE,7)
# Independent review (separate agent, did not sculpt): domed core lightened/raised (TOTAL 16.5->18.0) and S pedimented portico strengthened per S photo/Sec7
dome(b,b.cx,b.cy,6.0,12.2,18.0,'trim',n=18)
columns_front(b,FRONT,6,8.6,2.2,0.55)
pediment_front(b,FRONT,8.6,11.2,0.58,1.7)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['3st Beaux Arts Classicism cut-stone church,rectangular S-oriented,domed auditorium core,pedimented portico,arched windows,photo S main facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
