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
 {'gersId':'63c27409-c2be-4e40-9d7d-2278375e7878','version':1,
  'outline':[[-118.2788543,44.6337388],[-118.2791373,44.6337731],[-118.279266,44.633484],[-118.2789241,44.6334353],[-118.2788543,44.6337388]]},
]
footprints.use(FOOTPRINTS, name='Antlers Guard Station')
from _t10_helpers import *
from _oregon_finish import finish
REF='91000166'; AZ=90
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1.5st wood-frame residence shiplap high wood-shingle gable,6/6 sash,gabled porches E/W ends; separate garage in complex,photos garage+residence
b=B(REF,wall=(0.88, 0.82, 0.68),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.6; TOTAL=9.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.4,1.8,2.8,2)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): held confirmed (residence+garage merged in footprint); gable steepened (TOTAL 7.6->9.0) and end porch widened per residence photo/Sec7
porch_front(b,FRONT,0.55,2.0,3.0,4)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1.5st wood-frame residence shiplap high wood-shingle gable,6/6 sash,gabled porches E/W ends; separate garage in complex,photos garage+residence','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate buildings merged into one volume',mismatch='HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate buildings merged into one volume',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
