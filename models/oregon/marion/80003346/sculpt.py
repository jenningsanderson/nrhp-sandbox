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
 {'gersId':'5724550c-b54a-42fa-80c5-7dcb86016c62','version':2,
  'outline':[[-123.0106368,44.7198716],[-123.0104249,44.7198719],[-123.0104252,44.7199786],[-123.0105084,44.7199785],[-123.0105087,44.7200901],[-123.0107447,44.7200898],[-123.0107445,44.7199992],[-123.0106372,44.7199993],[-123.0106368,44.7198716]]},
]
footprints.use(FOOTPRINTS, name='Jefferson Methodist Church')
from _t10_helpers import *
from _oregon_finish import finish
REF='80003346'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 1871 Classic Revival meeting house 34x50ft clapboard gable eaves17ft ridge33ft,E front central double door Tuscan surround fanlight,octagonal louvered belfry,4 tall side windows
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.48, 0.45),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=5.2; TOTAL=10.1; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=2.2)
pediment_front(b,FRONT,EAVE,TOTAL,0.7,0.4)
# Independent review (tranche13, separate agent, did not sculpt): held confirmed (church+parsonage merged); corner turret replaced by octagonal belfry cupola centred on front ridge end per Section 7/photo
_a,_c=b.edges()[FRONT];_n,_L=b.outward(_a,_c);_mx=(_a[0]+_c[0])/2-_n[0]*2.2;_my=(_a[1]+_c[1])/2-_n[1]*2.2;prism(b,_mx,_my,1.05,EAVE-0.6,TOTAL-0.7,'trim',n=8);cone(b,_mx,_my,1.35,TOTAL-0.7,TOTAL+0.8,'roof',n=8)
finish(b,EAVE,TOTAL,['1871 Classic Revival meeting house 34x50ft clapboard gable eaves17ft ridge33ft,E front central double door Tuscan surround fanlight,octagonal louvered belfry,4 tall side windows','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one gable volume cannot represent both',mismatch='HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one gable volume cannot represent both',az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
