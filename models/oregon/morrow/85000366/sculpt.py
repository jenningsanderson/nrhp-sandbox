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
 {'gersId':'8afeddac-8689-4608-bac0-5c2753a1b23c','version':4,
  'outline':[[-119.5502123,45.3535746],[-119.5504222,45.3535753],[-119.5504233,45.3534497],[-119.550424,45.3533407],[-119.5502102,45.3533401],[-119.5502092,45.3534933],[-119.5500585,45.3534928],[-119.550058,45.3535588],[-119.5502124,45.3535592],[-119.5502123,45.3535746]]},
]
footprints.use(FOOTPRINTS, name='Morrow County Courthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='85000366'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 2st dark basalt courthouse 82x51ft,light sandstone trim/quoins,hip roof,W entrance pavilion,domed clock cupola 71ft total,5 bays,1st NE annex in footprint
b=B(REF,wall=(0.35, 0.38, 0.42),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=9.5; TOTAL=21.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,12.0,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.1,arch=True,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,7.5,1.8,0.34)
pediment_front(b,FRONT,7.5,9.8,0.36,1.6)
prism(b,b.cx,b.cy,2.6,11.5,16.5,'wall',n=8)
dome(b,b.cx,b.cy,2.9,16.5,21.6,'accent',n=16)
band(b,0,1.2,'stone',0.14)
# Independent review (separate agent, did not sculpt): domed clock cupola narrowed with clock band and entrance pavilion pediment strengthened per elevation/Sec7 (71ft total)
prism(b,b.cx,b.cy,2.0,14.8,16.6,'trim',n=8)
dome(b,b.cx,b.cy,2.15,16.6,21.6,'accent',n=16)
pediment_front(b,FRONT,7.5,10.2,0.42,1.8)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['2st dark basalt courthouse 82x51ft,light sandstone trim/quoins,hip roof,W entrance pavilion,domed clock cupola 71ft total,5 bays,1st NE annex in footprint','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
