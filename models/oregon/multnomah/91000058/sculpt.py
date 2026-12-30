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
 {'gersId':'bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7','version':1,
  'outline':[[-122.6763984,45.5251313],[-122.67639,45.5248565],[-122.6761453,45.5248602],[-122.6759953,45.5248624],[-122.6759987,45.524971],[-122.6760037,45.5251373],[-122.6763984,45.5251313]]},
]
footprints.use(FOOTPRINTS, name='New Houston Hotel')
from _t10_helpers import *
from _oregon_finish import finish
REF='91000058'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 4st U-plan unreinforced brick Commercial white brick pilasters 6 bays W/5 N,storefront steel columns,entablature herringbone panels,flat built-up roof,photo W/N corner
b=B(REF,wall=(0.82, 0.74, 0.62),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=15.8; TOTAL=16.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,4,EAVE,spacing=3.2,w=1.35,arch=False,storefront=True,win_h=2.0)
crests(b,FRONT,EAVE,6);band(b,3.6,3.9,'trim',0.1);band(b,12.4,12.7,'trim',0.1)
# Independent review (tranche13, separate agent, did not sculpt): classroom-scale windows enlarged/densified and fire-escape balconies added (render windows were pinholes vs W/N photo)
balconies_front(b,FRONT,4,EAVE,4)
finish(b,EAVE,TOTAL,['4st U-plan unreinforced brick Commercial white brick pilasters 6 bays W/5 N,storefront steel columns,entablature herringbone panels,flat built-up roof,photo W/N corner','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
