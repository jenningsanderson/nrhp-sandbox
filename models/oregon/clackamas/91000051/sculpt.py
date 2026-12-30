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
 {'gersId':'93acd1e8-3445-4e52-bc3d-27ca6fc34860','version':1,
  'outline':[[-122.655077,45.4309918],[-122.6551806,45.431028],[-122.6552283,45.4309606],[-122.6551598,45.4309366],[-122.6551428,45.430901],[-122.6551836,45.4308578],[-122.6551595,45.4308494],[-122.6551653,45.4308411],[-122.655113,45.4308229],[-122.6551049,45.4308249],[-122.6550522,45.4308063],[-122.6549927,45.4308907],[-122.6550501,45.4309109],[-122.6550427,45.4309214],[-122.6550265,45.4309157],[-122.6550146,45.4309323],[-122.655026,45.4309364],[-122.6549861,45.4309929],[-122.6550296,45.431008],[-122.6550345,45.4310009],[-122.6550635,45.431011],[-122.655077,45.4309918]]},
]
footprints.use(FOOTPRINTS, name='Sherrard--Fenton House')
from _t10_helpers import *
from _oregon_finish import finish
REF='91000051'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Arts&Crafts white stucco butterfly plan central gable+wings,steep bellcast gambrel,2st polygonal end bays,hip dormers,cutaway entry corners,photo SW/N
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=6.6; TOTAL=10.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=4.0,w=0.95,arch=False,storefront=False,win_h=1.5)
dormers_front(b,FRONT,2,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.18,2.8);bay_front(b,FRONT,2,EAVE,0.82,2.8);chimneys(b,2,TOTAL+1.3)
# Independent review (tranche13, separate agent, did not sculpt): central front gable added, tall chimneys raised, oversize windows reduced/densified to casement rhythm
pediment_front(b,FRONT,EAVE,TOTAL,0.36,1.1)
finish(b,EAVE,TOTAL,['2st Arts&Crafts white stucco butterfly plan central gable+wings,steep bellcast gambrel,2st polygonal end bays,hip dormers,cutaway entry corners,photo SW/N','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
