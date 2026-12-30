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
 {'gersId':'00c4f688-67a9-4293-8bc0-f2701452b891','version':2,
  'outline':[[-123.2664729,44.564275],[-123.2664508,44.5643198],[-123.2664447,44.5643183],[-123.2663889,44.5644315],[-123.2663934,44.5644326],[-123.2663773,44.5644652],[-123.266416,44.5644749],[-123.2664016,44.5645041],[-123.2665571,44.564543],[-123.2665721,44.5645125],[-123.2666097,44.5645219],[-123.2666249,44.5644911],[-123.2666321,44.5644929],[-123.2666868,44.564382],[-123.2666812,44.5643806],[-123.2666976,44.5643474],[-123.2666585,44.5643376],[-123.2666675,44.5643192],[-123.2665116,44.5642801],[-123.2665096,44.5642842],[-123.2664729,44.564275]]},
]
footprints.use(FOOTPRINTS, name='First Congregational Church')
from _t10_helpers import *
from _oregon_finish import finish
REF='81000473'; AZ=0
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 3st Georgian/Palladian brick church T-plan 65x80ft,perpendicular bisecting gables moderate pitch,N pedimented portico columns,2 chimneys,photo N
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=10.0; TOTAL=13.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,3,EAVE,spacing=3.6,w=1.2,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,8.2,2.0,0.55)
pediment_front(b,FRONT,8.2,11.4,0.62,1.8)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): N temple portico corrected to six colossal Tuscan columns (Sec7) with wider pediment per N photo
columns_front(b,FRONT,6,8.6,2.3,0.62)
pediment_front(b,FRONT,8.6,11.8,0.68,2.0)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['3st Georgian/Palladian brick church T-plan 65x80ft,perpendicular bisecting gables moderate pitch,N pedimented portico columns,2 chimneys,photo N','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
