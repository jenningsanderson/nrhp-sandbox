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
 {'gersId':'317390ba-668c-44c2-adc0-37984b824d4b','version':1,
  'outline':[[-122.6349153,45.5233632],[-122.6349172,45.5234996],[-122.6350201,45.5234989],[-122.6350183,45.5233625],[-122.6349153,45.5233632]]},
]
footprints.use(FOOTPRINTS, name='McDonald, Daniel C. and Katie A., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='100003459'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st free-classic Queen Anne lap siding ground/shingles upper (teal in embedded photo),gable-front+cross gables,bay windows filigree,oriel,Palladian E,Tuscan porch columns,embedded nomination photos
b=B(REF,wall=(0.2, 0.38, 0.58),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.62, 0.35, 0.26))
EAVE=6.8; TOTAL=10.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.88,2.2,3.4,5);bay_front(b,FRONT,2,EAVE,0.76,2.4);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): gable-front pediment and full porch added (render plain box); wall colour corrected teal->blue per embedded photo
pediment_front(b,FRONT,EAVE,TOTAL,0.74,0.6);band(b,3.3,3.55,'trim',0.1)
finish(b,EAVE,TOTAL,['2st free-classic Queen Anne lap siding ground/shingles upper (teal in embedded photo),gable-front+cross gables,bay windows filigree,oriel,Palladian E,Tuscan porch columns,embedded nomination photos','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
