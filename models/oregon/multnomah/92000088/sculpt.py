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
 {'gersId':'48306f94-50a2-4b82-a76a-ca69392a9f8a','version':1,
  'outline':[[-122.6401704,45.5516385],[-122.6403251,45.5516926],[-122.6404199,45.551575],[-122.6404861,45.551568],[-122.6404423,45.551362],[-122.6403109,45.5513758],[-122.640343,45.5515266],[-122.6402775,45.5515835],[-122.640227,45.5515547],[-122.6401704,45.5516385]]},
]
footprints.use(FOOTPRINTS, name='Autzen, Thomas J., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='92000088'; AZ=0
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Tudor brick+half-timber multi-gabled cement tile roof,angled bays leaded casements S/E,hipped dormers,2 brick chimneys,irregular angled plan,photo SE/S gable
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=7.2; TOTAL=9.7; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
dormers_front(b,FRONT,3,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.78,3.2);chimneys(b,2,TOTAL+0.4)
# Independent review (tranche13, separate agent, did not sculpt): roof corrected gable sail->hip, TOTAL 11.4->10.4 (render roof towered over house); half-timber upper band added
band(b,5.6,EAVE,'trim',0.11)
finish(b,EAVE,TOTAL,['2st Tudor brick+half-timber multi-gabled cement tile roof,angled bays leaded casements S/E,hipped dormers,2 brick chimneys,irregular angled plan,photo SE/S gable','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
