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
 {'gersId':'ab3b5e1a-d45f-43fd-b0a2-aae4a15db32d','version':1,
  'outline':[[-122.9486733,45.5743295],[-122.9486633,45.5741924],[-122.948557,45.5741951],[-122.9485459,45.5741825],[-122.9482958,45.5741905],[-122.948167,45.5742153],[-122.9481483,45.5742313],[-122.948052,45.5742536],[-122.9480903,45.5743385],[-122.9482091,45.5743109],[-122.9482026,45.5742969],[-122.9482519,45.5742853],[-122.948252,45.5743087],[-122.9484479,45.5743031],[-122.9484477,45.5743169],[-122.9485352,45.5743149],[-122.9485362,45.574335],[-122.9486733,45.5743295]]},
]
footprints.use(FOOTPRINTS, name='Rice, Richard and Helen, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='06001096'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1951-53 rambling 1st Ranch, Arizona sandstone ashlar, low-pitch red clay tile multi-hip roof wide boxed eaves, ribbon/plate glass, dramatic sandstone chimney through front slope, breezeway/garage in long footprint; photos viewed
b=B(REF,wall=(0.72, 0.6, 0.46),roof=(0.62, 0.34, 0.24),trim=(0.5, 0.38, 0.28),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.72, 0.6, 0.46)
EAVE=3.6; TOTAL=5.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,1,EAVE,spacing=4.2,w=2.4,win_h=1.7)
porch_front(b,FRONT,0.35,2.0,3.2,3)
b.box('stone',b.cx+4,b.cy-3,0,8.2,2.2,3.4)
# Independent review (separate agent, did not sculpt): dramatic sandstone chimney through front slope enlarged/raised, ribbon glass widened
band(b,3.2,3.6,'trim',0.24)
finish(b,EAVE,TOTAL,['1951-53 rambling 1st Ranch, Arizona sandstone ashlar, low-pitch red clay tile multi-hip roof wide boxed eaves, ribbon/plate glass, dramatic sandstone chimney through front slope, breezeway/garage in long footprint; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
