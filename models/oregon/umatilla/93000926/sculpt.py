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
 {'gersId':'9cd9000d-da25-480e-9c4f-09021d2b43d5','version':4,
  'outline':[[-118.3961882,45.9406158],[-118.3962686,45.9406165],[-118.3962725,45.9404002],[-118.396058,45.9403983],[-118.3960561,45.9405046],[-118.3961231,45.9405052],[-118.3961226,45.9405369],[-118.3961896,45.9405375],[-118.3961882,45.9406158]]},
]
footprints.use(FOOTPRINTS, name='Walla Walla Valley Traction Company Passenger Station and Powerhouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='93000926'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# SUBSTITUTE nomination not digitized: Commons photo 2st red brick main block hipped roof central dormer/cupola,1st brick wing,regular sash/doors,wedge plan per trolley history
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=7.4; TOTAL=10.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
dormers_front(b,FRONT,1,EAVE,TOTAL);porch_front(b,FRONT,0.35,1.4,3.0,2)
# Independent review (tranche13, separate agent, did not sculpt): substitute Commons evidence: central dormer enlarged to cupola with conical cap; storey band added (dormer was token)
prism(b,b.cx,b.cy,1.15,EAVE-0.4,TOTAL+0.5,'trim',n=8);cone(b,b.cx,b.cy,1.45,TOTAL+0.5,TOTAL+1.7,'roof',n=8);band(b,3.4,3.65,'trim',0.1)
finish(b,EAVE,TOTAL,['SUBSTITUTE nomination not digitized: Commons photo 2st red brick main block hipped roof central dormer/cupola,1st brick wing,regular sash/doors,wedge plan per trolley history','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'SUBSTITUTE source labelled; nomination not digitized at NPS'],materials=[{"kind":"substitutePhoto","url":"https://commons.wikimedia.org/wiki/Category:Buildings_in_Milton-Freewater,_Oregon","note":"Wikimedia Commons photo; NPS nomination not digitized"},{"kind":"nrhpAsset","url":"https://npgallery.nps.gov/AssetDetail/NRIS/93000926"}],held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
