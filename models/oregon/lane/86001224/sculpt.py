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
 {'gersId':'067c50c2-ee60-4f99-91fc-48c9a60cb346','version':3,
  'outline':[[-123.0771377,44.0440218],[-123.0771377,44.0440528],[-123.0771378,44.0440893],[-123.076882,44.0440894],[-123.076882,44.0440223],[-123.0767214,44.0440223],[-123.0767214,44.0440657],[-123.0767214,44.0441308],[-123.0767214,44.0444052],[-123.0767216,44.0444672],[-123.0767214,44.0445151],[-123.0767214,44.0445212],[-123.0768802,44.0445208],[-123.0768799,44.0444531],[-123.077132,44.044453],[-123.0771322,44.0445208],[-123.0772935,44.0445205],[-123.0772928,44.0443184],[-123.0772929,44.0442756],[-123.0772935,44.0440217],[-123.0771377,44.0440218]]},
]
footprints.use(FOOTPRINTS, name='University of Oregon Museum of Art')
from _t10_helpers import *
from _oregon_finish import finish
REF='86001224'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 2st/basement brick museum 187x43ft front ~53ft,patterned brick facade,cast-stone string courses,arched entry/niches,Campbell Court cloister wings in H footprint,photo W facade
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=15.5; TOTAL=16.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=4.0,w=1.2,arch=True,storefront=False,win_h=2.6)
band(b,5.0,5.4,'trim',0.10)
band(b,10.5,10.9,'trim',0.10)
crests(b,FRONT,EAVE,9)
columns_front(b,FRONT,2,6.0,1.0,0.18)
# Independent review (separate agent, did not sculpt): DEMOTED held: footprint 46x55m/2219m2 uniform 15.5m extrusion vs Sec7 front 53ft stepping down to 15ft at Campbell Court/cloister wings; windowless patterned-brick front with arched entry modelled per W photo/Sec7
band(b,5.0,5.5,'accent',0.14)
band(b,10.5,11.0,'accent',0.14)
columns_front(b,FRONT,2,7.5,1.4,0.3)
pediment_front(b,FRONT,7.5,10.0,0.22,1.2)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['2st/basement brick museum 187x43ft front ~53ft,patterned brick facade,cast-stone string courses,arched entry/niches,Campbell Court cloister wings in H footprint,photo W facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD independent review: footprint 46x55m/2219m2 uniform 15.5m volume contradicts Sec7 53ft front stepping to 15ft at court/cloister wings - split/rematch',mismatch='HELD independent review: footprint 46x55m/2219m2 uniform 15.5m volume contradicts Sec7 53ft front stepping to 15ft at court/cloister wings - split/rematch',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
