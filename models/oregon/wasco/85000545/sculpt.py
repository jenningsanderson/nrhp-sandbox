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
 {'gersId':'0b2edb65-d051-4962-b9fa-272c055df4a4','version':1,
  'outline':[[-121.1844931,45.6022586],[-121.1843939,45.6023651],[-121.1846725,45.6024921],[-121.1847816,45.6023749],[-121.1847654,45.6023675],[-121.1848216,45.6023071],[-121.1847514,45.6022751],[-121.1847876,45.6022362],[-121.1846514,45.6021741],[-121.1846132,45.6022151],[-121.1845997,45.602209],[-121.1845355,45.6022779],[-121.1844931,45.6022586]]},
]
footprints.use(FOOTPRINTS, name='US Post Office')
from _t10_helpers import *
from _oregon_finish import finish
REF='85000545'; AZ=0
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st+raised basement Classical Revival Tenino sandstone,colossal Corinthian colonnade recessed central bays flat wings,low metal hip roof balustraded parapet,6/6 over 12/12 sash,photo N front
b=B(REF,wall=(0.78, 0.72, 0.6),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=9.2; TOTAL=11.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,6,8.5,2.7,0.62);band(b,0,1.2,'stone',0.1)
# Independent review (tranche13, separate agent, did not sculpt): oversize hip roof replaced by flat roof behind balustraded parapet (low metal hip per Section 7); colonnade enlarged to 6 colossal columns, floating pediment removed
crests(b,FRONT,EAVE,9);band(b,EAVE-0.45,EAVE,'trim',0.15)
finish(b,EAVE,TOTAL,['2st+raised basement Classical Revival Tenino sandstone,colossal Corinthian colonnade recessed central bays flat wings,low metal hip roof balustraded parapet,6/6 over 12/12 sash,photo N front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
