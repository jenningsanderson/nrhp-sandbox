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
 {'gersId':'58b1cb2e-5d80-429d-9a92-ae940342fe45','version':1,
  'outline':[[-122.6490012,45.5377121],[-122.6490012,45.5377815],[-122.6491913,45.5377815],[-122.6491913,45.5377463],[-122.6492199,45.5377463],[-122.6492199,45.5376079],[-122.6491909,45.5376079],[-122.6491909,45.5375714],[-122.6491075,45.5375714],[-122.6491075,45.5376086],[-122.64908,45.5376086],[-122.64908,45.5376549],[-122.6489746,45.5376549],[-122.6489746,45.5377121],[-122.6490012,45.5377121]]},
]
footprints.use(FOOTPRINTS, name='Coleman--Scott House')
from _t10_helpers import *
from _oregon_finish import finish
REF='85003504'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2.5st Colonial frame bevel siding gable black shingles,W principal paired 1/1 windows central pavilion 1st portico boxed/Tuscan columns,Palladian above,2 gabled dormers,photo W/N
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=7.0; TOTAL=11.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,4.2,2.0,0.44);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,2,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): central pavilion pediment added, portico columns taller/wider, roof raised (TOTAL 10.4->11.2)
pediment_front(b,FRONT,EAVE,TOTAL,0.4,0.7)
finish(b,EAVE,TOTAL,['2.5st Colonial frame bevel siding gable black shingles,W principal paired 1/1 windows central pavilion 1st portico boxed/Tuscan columns,Palladian above,2 gabled dormers,photo W/N','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
