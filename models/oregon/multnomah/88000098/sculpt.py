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
 {'gersId':'0a7700d6-2337-461f-820b-e59a5dd5935a','version':1,
  'outline':[[-122.6984047,45.526711],[-122.6983999,45.5265925],[-122.6983872,45.5265906],[-122.6982729,45.5265928],[-122.6982741,45.526608],[-122.6981082,45.526612],[-122.698111,45.5266738],[-122.6981275,45.5266735],[-122.698136,45.5268643],[-122.6981249,45.5268646],[-122.6981256,45.526881],[-122.6984065,45.5268754],[-122.6984014,45.5267485],[-122.6982895,45.5267507],[-122.698288,45.5267134],[-122.6984047,45.526711]]},
]
footprints.use(FOOTPRINTS, name='Campbell Hotel')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='88000098'; AZ=270
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1912 Campbell Hotel 4st+raised basement U-plan Georgian Revival, pressed brick, W wings framing recessed entry court, 2st polygonal bays, arched 4th-floor windows, bracketed sheet-metal cornice, colossal Tuscan court porch; photos viewed
b=B(REF,wall=(0.5, 0.32, 0.26),roof=(0.45, 0.43, 0.4),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.5, 0.32, 0.26)
EAVE=14; TOTAL=15.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,3.2,3.8,'trim',0.12); band(b,12.8,14,'trim',0.15)
openings(b,FRONT,4,EAVE,spacing=2.9,w=1.05,arch=True,win_h=1.6)
bay_front(b,FRONT,4,EAVE,0.22,3.8); bay_front(b,FRONT,4,EAVE,0.78,3.8)
columns_front(b,FRONT,4,9,2.0,0.5,0.4)
# Independent review (separate agent, did not sculpt): polygonal bays enlarged, colossal court columns raised, bracketed cornice crests added
crests(b,FRONT,EAVE,8)
finish(b,EAVE,TOTAL,['1912 Campbell Hotel 4st+raised basement U-plan Georgian Revival, pressed brick, W wings framing recessed entry court, 2st polygonal bays, arched 4th-floor windows, bracketed sheet-metal cornice, colossal Tuscan court porch; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-125,height_note='Eave/total from nomination stories/form and photos; see evidence')
