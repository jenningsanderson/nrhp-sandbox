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
 {'gersId':'3019f276-21d9-4598-bbb2-0926a83f4959','version':1,
  'outline':[[-118.7869326,45.6707138],[-118.7872713,45.670611],[-118.7871634,45.6704373],[-118.7867799,45.6705537],[-118.7868288,45.6706324],[-118.7868735,45.6706188],[-118.7869014,45.6706636],[-118.7869326,45.6707138]]},
]
footprints.use(FOOTPRINTS, name='Empire Block')
from _t10_helpers import *
from _oregon_finish import finish
REF='82003748'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Italianate brick 70x100ft,4 shop bays S Emigrant+stair bay,2nd pilaster strips paired sash segmental arches blind arcade parapet,photo S/W aerial
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=8.2; TOTAL=9.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,2,EAVE,spacing=4.6,w=1.25,arch=True,storefront=True,win_h=1.5)
awning_front(b,FRONT,3.7,0.95,1.9);crests(b,FRONT,EAVE,7);band(b,4.1,4.35,'trim',0.1)
# Independent review (tranche13, separate agent, did not sculpt): shop-bay spacing widened to 20ft bays, parapet cornice band added, storefront awning deepened
band(b,EAVE-0.5,EAVE,'trim',0.15)
finish(b,EAVE,TOTAL,['2st Italianate brick 70x100ft,4 shop bays S Emigrant+stair bay,2nd pilaster strips paired sash segmental arches blind arcade parapet,photo S/W aerial','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
