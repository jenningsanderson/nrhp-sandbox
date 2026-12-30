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
 {'gersId':'e3037bc6-5d36-4b07-a8f9-5a38fae119fd','version':1,
  'outline':[[-122.6337714,45.4742122],[-122.6337029,45.474212],[-122.6337027,45.4742478],[-122.6336392,45.4742475],[-122.6336382,45.4744065],[-122.6337346,45.4744068],[-122.6337348,45.4743782],[-122.6337704,45.4743784],[-122.6337714,45.4742122]]},
]
footprints.use(FOOTPRINTS, name='Hickey, James, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='90001514'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Tudor rectangle+side wings brick 1st half-timber 2nd,clipped gables large front gable+entry gable,off-centre decorative brick chimney,leaded glass,photo E front/side
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=6.8; TOTAL=10.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.34,1.6,3.3,3);chimneys(b,1,TOTAL+1.5);dormers_front(b,FRONT,2,EAVE,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): half-timber upper band over brick ground floor, front gable pediment, decorative chimney raised (render all-brick plain block)
band(b,4.0,EAVE,'trim',0.12);pediment_front(b,FRONT,EAVE,TOTAL,0.46,0.7)
finish(b,EAVE,TOTAL,['2st Tudor rectangle+side wings brick 1st half-timber 2nd,clipped gables large front gable+entry gable,off-centre decorative brick chimney,leaded glass,photo E front/side','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
