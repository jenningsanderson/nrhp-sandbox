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
 {'gersId':'c981bef3-5dde-44d2-ae1b-cd5cd8cc44ef','version':1,
  'outline':[[-122.9068609,45.5737475],[-122.907053,45.5738225],[-122.9071176,45.5737408],[-122.9070736,45.5737236],[-122.9070373,45.5737696],[-122.9070024,45.573756],[-122.9070538,45.573691],[-122.9070205,45.573678],[-122.9070357,45.5736588],[-122.9069904,45.5736411],[-122.9069773,45.5736576],[-122.9069427,45.5736441],[-122.9068609,45.5737475]]},
]
footprints.use(FOOTPRINTS, name='West Union Baptist Church')
from _t10_helpers import *
from _oregon_finish import finish
REF='74001725'; AZ=225
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# meeting-hall rectangular clapboard church,projecting vestibule,low gable,inset square louvered belfry no spire (low cap modelled),tall side windows 3/side,photo SW
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.6; TOTAL=9.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,7.2,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.8,w=1.2,arch=False,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy,1.6,EAVE,7.4,'wall',n=4)
cone(b,b.cx,b.cy,1.9,7.4,8.6,'roof',n=4)
# Independent review (separate agent, did not sculpt): DEMOTED held: footprint 20x20m/194m2 irregular merged polygon vs 30x40ft (111m2) meeting-hall church+vestibule; inset belfry enlarged and tall side windows added per SW photo/Sec7
prism(b,b.cx,b.cy,1.9,EAVE,8.2,'wall',n=4)
cone(b,b.cx,b.cy,2.2,8.2,9.2,'roof',n=4)
panels(b,FRONT,8,0.8,4.2,w=1.4,arch=True)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['meeting-hall rectangular clapboard church,projecting vestibule,low gable,inset square louvered belfry no spire (low cap modelled),tall side windows 3/side,photo SW','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 225'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD independent review: footprint 20x20m/194m2 irregular merged polygon contradicts 30x40ft church+vestibule in Sec7 - rematch',mismatch='HELD independent review: footprint 20x20m/194m2 irregular merged polygon contradicts 30x40ft church+vestibule in Sec7 - rematch',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
