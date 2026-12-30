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
 {'gersId':'5f0eb0c8-8859-4337-a9fd-add878e1fcc4','version':1,
  'outline':[[-122.6557918,45.519668],[-122.6561657,45.5196693],[-122.6561662,45.5196018],[-122.6561027,45.5196016],[-122.6561033,45.5195218],[-122.6561034,45.5195006],[-122.6561669,45.5195008],[-122.6561673,45.5194349],[-122.6557963,45.5194337],[-122.6557959,45.5195009],[-122.6558081,45.519501],[-122.6559235,45.5195013],[-122.6559233,45.5195212],[-122.6559231,45.5195492],[-122.6559228,45.5196037],[-122.6557922,45.5196033],[-122.6557918,45.519668]]},
]
footprints.use(FOOTPRINTS, name='Postal Employees Credit Union')
from _t10_helpers import *
from _oregon_finish import finish
REF='100005726'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# SUBSTITUTE NPS PDFs not digitized, Oregon SHPO record: 1962 1st International/NW Regional H-plan on concrete pilotis parking below,vertical wood siding stucco scalloped aluminum screens,flat roof parapet,wave-roof light monitor colored glazing
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.35, 0.48, 0.52))
EAVE=6.3; TOTAL=7.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=2.2)
columns_front(b,FRONT,8,2.9,1.9,0.95);b.box('glass',b.cx,b.cy,EAVE,EAVE+1.45,8.0,4.5)
# Independent review (tranche13, separate agent, did not sculpt): substitute SHPO evidence: pilotis level expressed as recessed dark glass band with denser columns (was solid walls to ground); wave monitor enlarged in glass
band(b,0,2.7,'glass',0.14);band(b,4.6,6.1,'accent',0.1)
finish(b,EAVE,TOTAL,['SUBSTITUTE NPS PDFs not digitized, Oregon SHPO record: 1962 1st International/NW Regional H-plan on concrete pilotis parking below,vertical wood siding stucco scalloped aluminum screens,flat roof parapet,wave-roof light monitor colored glazing','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'SUBSTITUTE source labelled; nomination not digitized at NPS'],materials=[{"kind":"substituteSHPORecord","url":"http://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=50392","note":"Oregon Historic Site Record; NPS PDFs not digitized"}],held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
