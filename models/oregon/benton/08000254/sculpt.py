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
 {'gersId':'535f0272-2d79-4c44-be20-5e5fbb681214','version':2,
  'outline':[[-123.216499,44.609236],[-123.216242,44.609179],[-123.216205,44.609263],[-123.21623,44.609268],[-123.216132,44.609494],[-123.216077,44.609482],[-123.216036,44.609577],[-123.216323,44.60964],[-123.216499,44.609236]]},
]
footprints.use(FOOTPRINTS, name="Children's Farm Home School")
from _t10_helpers import *
from _oregon_finish import finish
REF='08000254'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st+raised basement Georgian Revival H-plan school,brick/stucco,central gable+hipped end wings W,central portico,octagonal domed cupola bell tower; Photos PDF not digitized, Text description/plan substitute labelled
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.8; TOTAL=13.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,10.5,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.8,w=1.4,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,5.4,1.8,0.34)
pediment_front(b,FRONT,5.4,7.4,0.36,1.6)
prism(b,b.cx,b.cy,1.7,9.0,11.4,'wall',n=8)
dome(b,b.cx,b.cy,1.9,11.4,13.0,'roof',n=8)
# Independent review (separate agent, did not sculpt): held confirmed (solid footprint fills H-plan courts); octagonal domed cupola enlarged (TOTAL 10.5->13.0) and central portico strengthened per Sec7 plan/description substitute
prism(b,b.cx,b.cy,2.0,8.6,11.2,'wall',n=8)
dome(b,b.cx,b.cy,2.25,11.2,13.0,'roof',n=8)
columns_front(b,FRONT,6,6.0,2.0,0.4)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st+raised basement Georgian Revival H-plan school,brick/stucco,central gable+hipped end wings W,central portico,octagonal domed cupola bell tower; Photos PDF not digitized, Text description/plan substitute labelled','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'substituteSource','note':'NPS nomination Photos/Text not digitized or embedded; substitute labelled in evidence','url':'https://npgallery.nps.gov/AssetDetail/NRIS/08000254'}],held=True,held_reason='HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform gabled block misrepresents H massing',mismatch='HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform gabled block misrepresents H massing',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
