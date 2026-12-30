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
 {'gersId':'ec301883-47e6-4603-8a63-cf77bb97101b','version':1,
  'outline':[[-122.6828865,45.5218336],[-122.6825812,45.5217518],[-122.6824925,45.5217831],[-122.6823771,45.5219948],[-122.6825049,45.5220282],[-122.6825135,45.5220114],[-122.682629,45.5220421],[-122.6826202,45.5220583],[-122.6827251,45.5220857],[-122.6828163,45.5219184],[-122.682837,45.521924],[-122.6828865,45.5218336]]},
]
footprints.use(FOOTPRINTS, name='Telegram Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='93001560'; AZ=135
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1922 Georgian Colonial 3st, 100x100ft with 45deg chamfered SE corner entrance, red brick, white terra-cotta arch/belt/cornice/balustrade, clock tower with octagonal white cupola over corner; photos viewed
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.88, 0.82),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=12; TOTAL=24; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,3.9,4.5,'trim',0.13); band(b,11.0,12.0,'trim',0.15)
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.2,storefront=True,win_h=1.7)
a,c=b.edges()[FRONT]; mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; n,L=b.outward(a,c)
tx,ty=mx-n[0]*2.2,my-n[1]*2.2
b.box('wall',tx,ty,EAVE,16,6,6,yaw=math.radians(45)); b.box('trim',tx,ty,16,17,5,5,yaw=math.radians(45))
prism(b,tx,ty,2.4,17,20,'trim',n=8); cone(b,tx,ty,2.7,20,24,'trim',n=8); crenellate(b,FRONT,EAVE,12)
# Independent review (separate agent, did not sculpt): clock tower/cupola raised (TOTAL 22->24), clock face added over chamfered corner
b.box('glass',tx+n[0]*2.6,ty+n[1]*2.6,17.6,19.4,1.8,0.2)
finish(b,EAVE,TOTAL,['1922 Georgian Colonial 3st, 100x100ft with 45deg chamfered SE corner entrance, red brick, white terra-cotta arch/belt/cornice/balustrade, clock tower with octagonal white cupola over corner; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 135'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=10,height_note='Eave/total from nomination stories/form and photos; see evidence')
