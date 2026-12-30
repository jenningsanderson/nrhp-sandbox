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
 {'gersId':'99bc5eac-f68f-4d0f-80bf-436a02588c8d','version':1,
  'outline':[[-124.0794041,44.6767018],[-124.0793877,44.6767089],[-124.0793764,44.6767199],[-124.0793719,44.6767332],[-124.0793749,44.6767467],[-124.079385,44.6767582],[-124.0794004,44.6767663],[-124.0794191,44.6767695],[-124.079438,44.6767673],[-124.0794544,44.6767602],[-124.0794657,44.6767492],[-124.0794701,44.6767359],[-124.0794671,44.6767225],[-124.0794572,44.6767108],[-124.0794416,44.6767028],[-124.0794229,44.6766997],[-124.0794041,44.6767018]]},
]
footprints.use(FOOTPRINTS, name='Yaquina Head Lighthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='73002340'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 93ft painted conical brick tower on 22ft octagonal base,attached Stick workroom,black lantern/gallery,small shaft windows,photo tower/workroom E/N; footprint 46m2 is tower+part workroom
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.15, 0.15, 0.16))
EAVE=4.0; TOTAL=29.5; FRONT=0  # footprint edges <3m (tower base); workroom front nominal
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')  # render1: gable over footprint swallowed tower; workroom flat cap only
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy,2.65,0,9,'wall',n=18);prism(b,b.cx,b.cy,2.35,9,18,'wall',n=18);prism(b,b.cx,b.cy,2.05,18,25.5,'wall',n=18);prism(b,b.cx,b.cy,2.7,25.5,26.3,'accent',n=18);cone(b,b.cx,b.cy,2.2,27.8,29.5,'accent',n=18);prism(b,b.cx,b.cy,1.7,26.3,27.8,'glass',n=12)
# Independent review (tranche13, separate agent, did not sculpt): tower shaft tapered in 3 stacked prisms (was straight cylinder), attached workroom block with hip roof and shaft windows added
from _oregon_tranche1_helpers import hip_prism as _hp;b.box('wall',b.cx+3.4,b.cy,0,4.2,5.6,4.6);_hp(b,b.cx+3.4,b.cy,5.6,4.6,4.2,5.8);[b.box('glass',b.cx,b.cy-2.45+_k*0.18,_h,_h+1.3,0.55,0.14) for _k,_h in enumerate((6,13,20))]
finish(b,EAVE,TOTAL,['93ft painted conical brick tower on 22ft octagonal base,attached Stick workroom,black lantern/gallery,small shaft windows,photo tower/workroom E/N; footprint 46m2 is tower+part workroom','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
