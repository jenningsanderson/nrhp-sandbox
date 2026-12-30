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
 {'gersId':'1cfd383b-a38b-4c75-ac6d-c04e941fc06b','version':1,
  'outline':[[-122.6753006,45.5142904],[-122.6753909,45.5141298],[-122.675464,45.5139985],[-122.6755112,45.5140114],[-122.675634,45.5137906],[-122.6752725,45.5136918],[-122.6748895,45.5135872],[-122.674604,45.5141001],[-122.6750702,45.5142275],[-122.6753006,45.5142904]]},
]
footprints.use(FOOTPRINTS, name='Jefferson Substation')
from _t10_helpers import *
from _oregon_finish import finish
REF='80003368'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# reinforced concrete frame red-brick infill substation,paired 4/4+6/6 sash in concrete bays,original 50x100ft plus addition; photo NE 4st industrial
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.62, 0.62, 0.6),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=13; TOTAL=13.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,4,EAVE,spacing=3.6,w=1.8,arch=False,storefront=True,win_h=1.5)
band(b,3.2,3.5,'trim',0.10)
band(b,6.5,6.8,'trim',0.10)
band(b,9.8,10.1,'trim',0.10)
# Independent review (separate agent, did not sculpt): held confirmed (footprint merges substation+addition+yard); industrial sash enlarged to full concrete-bay glass bands per NE photo/Sec7
panels(b,FRONT,8,1.0,2.9,w=1.4,arch=True)
panels(b,FRONT,8,4.2,6.1,w=1.4,arch=True)
panels(b,FRONT,8,7.4,9.3,w=1.4,arch=True)
panels(b,FRONT,8,10.6,12.5,w=1.4,arch=True)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['reinforced concrete frame red-brick infill substation,paired 4/4+6/6 sash in concrete bays,original 50x100ft plus addition; photo NE 4st industrial','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block vs 50x100ft original; uniform extrusion misrepresents plan',mismatch='HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block vs 50x100ft original; uniform extrusion misrepresents plan',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
