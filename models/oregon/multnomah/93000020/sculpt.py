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
 {'gersId':'d580960f-f90a-41de-856b-02abed81d3b1','version':1,
  'outline':[[-122.6984735,45.5136154],[-122.6985564,45.5136363],[-122.6985461,45.513658],[-122.6986529,45.5136834],[-122.6986879,45.5136142],[-122.6987272,45.5136242],[-122.6987517,45.5135718],[-122.6987361,45.5135663],[-122.6987608,45.5135198],[-122.6987256,45.5135087],[-122.6987385,45.513484],[-122.6985882,45.5134487],[-122.6985765,45.5134704],[-122.6985511,45.5134631],[-122.6985203,45.5135293],[-122.6985427,45.5135347],[-122.6985285,45.5135624],[-122.6985018,45.5135551],[-122.6984735,45.5136154]]},
]
footprints.use(FOOTPRINTS, name='Smith, Walter V., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='93000020'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2-3st Bungalow/Craftsman shingle double front gables heavy bargeboards steep roof wide eaves brackets,half-timber gable ends,bracketed bays casements leaded transoms,elaborate chimneys,photo E/W
b=B(REF,wall=(0.55, 0.5, 0.42),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.55, 0.32, 0.24))
EAVE=7.2; TOTAL=11.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
dormers_front(b,FRONT,2,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.72,2.6);chimneys(b,2,TOTAL+1.3);porch_front(b,FRONT,0.36,1.7,3.3,3)
# Independent review (tranche13, separate agent, did not sculpt): double front gable pediment added, elaborate chimneys raised (render plain shingle block, double gables lost)
pediment_front(b,FRONT,EAVE,TOTAL,0.58,0.9)
finish(b,EAVE,TOTAL,['2-3st Bungalow/Craftsman shingle double front gables heavy bargeboards steep roof wide eaves brackets,half-timber gable ends,bracketed bays casements leaded transoms,elaborate chimneys,photo E/W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
