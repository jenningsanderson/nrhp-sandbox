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
 {'gersId':'c3529d9a-f3af-4c36-b312-8d49f914c155','version':1,
  'outline':[[-120.8467289,44.302821],[-120.8469729,44.3028204],[-120.8469719,44.3027307],[-120.8467289,44.3027312],[-120.8467289,44.302821]]},
]
footprints.use(FOOTPRINTS, name='Crook County Bank Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='91000802'; AZ=315
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1911 2st stone bank 58x30ft, dark basalt rough blocks N/W, brick E/S, tapered buttresses at corners/bays to 2nd-story window tops, stone molding, 3.5ft parapet, flat roof, doors to 3rd/Main; photos viewed
b=B(REF,wall=(0.42, 0.36, 0.32),roof=(0.45, 0.43, 0.4),trim=(0.65, 0.58, 0.5),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.42, 0.36, 0.32)
EAVE=8; TOTAL=9.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,7.0,8.0,'trim',0.15)
openings(b,FRONT,2,EAVE,spacing=2.6,w=1.1,arch=True,win_h=1.7)
tower_corner(b,FRONT,-1,1.4,7.2,0.5); tower_corner(b,FRONT,1,1.4,7.2,0.5)
# Independent review (separate agent, did not sculpt): tapered buttresses added along front bays + parapet band (were tiny corner towers only)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
for _t in (0.08,0.29,0.5,0.71,0.92):
 _x=_a[0]+(_c[0]-_a[0])*_t+_n[0]*0.45; _y=_a[1]+(_c[1]-_a[1])*_t+_n[1]*0.45; b.box('stone',_x,_y,0,7.0,1.3,0.9,yaw=_yaw)
band(b,7.6,8.4,'trim',0.18)
finish(b,EAVE,TOTAL,['1911 2st stone bank 58x30ft, dark basalt rough blocks N/W, brick E/S, tapered buttresses at corners/bays to 2nd-story window tops, stone molding, 3.5ft parapet, flat roof, doors to 3rd/Main; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 315'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-170,height_note='Eave/total from nomination stories/form and photos; see evidence')
