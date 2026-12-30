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
 {'gersId':'30439328-f04e-4e13-8b86-02bcd78f0d40','version':1,
  'outline':[[-122.7030426,45.5323184],[-122.7029905,45.5323191],[-122.7029907,45.5323276],[-122.7029413,45.5323284],[-122.702945,45.5324527],[-122.7031039,45.5324504],[-122.7031027,45.5324092],[-122.7031484,45.5324085],[-122.7031474,45.5323756],[-122.7031684,45.5323753],[-122.7031669,45.5323248],[-122.7030428,45.5323266],[-122.7030426,45.5323184]]},
]
footprints.use(FOOTPRINTS, name='Becker, Christine, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='91000142'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Colonial Revival weatherboard side gambrel roof enclosing front porch massive columns,symmetrical E facade,dormers,tall brick chimney,photo NE/E porch
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=6.6; TOTAL=9.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,3.6,2.4,0.85);dormers_front(b,FRONT,3,EAVE,TOTAL);chimneys(b,1,TOTAL+0.9)
# Independent review (tranche13, separate agent, did not sculpt): side gambrel approximated by gable (was hip), full-width porch under gambrel and taller chimney added
porch_front(b,FRONT,0.85,2.2,3.5,5)
finish(b,EAVE,TOTAL,['2st Colonial Revival weatherboard side gambrel roof enclosing front porch massive columns,symmetrical E facade,dormers,tall brick chimney,photo NE/E porch','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
