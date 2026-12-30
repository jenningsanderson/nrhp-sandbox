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
 {'gersId':'8fe75429-862d-476a-abe4-f09a07c6cf02','version':1,
  'outline':[[-122.6969883,45.5165985],[-122.6970005,45.5166256],[-122.6970075,45.5166255],[-122.6970143,45.5166224],[-122.6970337,45.5166201],[-122.6970474,45.516614],[-122.697053,45.5166139],[-122.6970653,45.5166077],[-122.6970366,45.5165515],[-122.6970325,45.5165536],[-122.696998,45.5164886],[-122.6969815,45.5164948],[-122.6969684,45.5164784],[-122.6969408,45.5164848],[-122.6968809,45.516486],[-122.6968655,45.5164833],[-122.6968514,45.5164777],[-122.6968373,45.516475],[-122.6968246,45.5164704],[-122.6967583,45.5165568],[-122.6967626,45.5165587],[-122.6967586,45.5165647],[-122.6967562,45.5165725],[-122.6967564,45.5165784],[-122.6967595,45.5165862],[-122.6967752,45.5165976],[-122.6967864,45.5165994],[-122.6968101,45.5165989],[-122.6968196,45.5165938],[-122.6968277,45.5165849],[-122.6968319,45.5165877],[-122.6968639,45.5165489],[-122.6968682,45.5165518],[-122.6968737,45.5165517],[-122.696878,45.5165545],[-122.6969142,45.5165539],[-122.696938,45.5165945],[-122.6969449,45.5165915],[-122.6969581,45.5166078],[-122.6969883,45.5165985]]},
]
footprints.use(FOOTPRINTS, name='Kern, Grace, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='07001378'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st+2st basement Georgian/Colonial Revival red brick slate roof concave S facade symmetrical,leaded casements,2 end chimneys,photo S front
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.35, 0.38, 0.42),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=6.8; TOTAL=10.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.25,arch=False,storefront=False,win_h=1.9)
chimneys(b,2,TOTAL+1.7);pediment_front(b,FRONT,EAVE,TOTAL,0.3,0.35)
# Independent review (tranche13, separate agent, did not sculpt): end chimneys raised to photo scale, central entry porch added, leaded casements enlarged on concave S facade
porch_front(b,FRONT,0.32,1.7,3.5,2)
finish(b,EAVE,TOTAL,['2st+2st basement Georgian/Colonial Revival red brick slate roof concave S facade symmetrical,leaded casements,2 end chimneys,photo S front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
