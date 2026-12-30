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
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1857c013-a4e2-4616-8acf-17517d2d8fe2','version':3,
  'outline':[[-123.031119,44.9370776],[-123.0310359,44.9370556],[-123.0310093,44.9371093],[-123.0309379,44.9370915],[-123.0309082,44.9371511],[-123.0308816,44.9372062],[-123.0309526,44.9372224],[-123.0309253,44.9372736],[-123.0310895,44.9373151],[-123.0311105,44.9372689],[-123.031183,44.9372883],[-123.0312109,44.9372315],[-123.0312426,44.9371689],[-123.0311687,44.9371509],[-123.0311959,44.9370979],[-123.031119,44.9370776]]},
]
footprints.use(FOOTPRINTS, name='Waller Hall, Willamette University')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='75001593'; AZ=35
# Waller Hall, Willamette University, Salem — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: Greek-cross brick 84x44ft each arm, eaves 50ft, basement+3st, 3-bay pedimented gable wings, Doric entrance porches N/E/W, paired round-head tympanum windows, rebuilt original roof+lantern/dome; photos 1868 NW (original cupola) + later tower (superseded)
b=B(REF,wall=(0.52, 0.3, 0.24),roof=(0.32, 0.3, 0.3),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.3, 0.28))
EAVE=15.0; TOTAL=26.5; FRONT=7
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
panels(b,0,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 0 L=7.0m floor0
panels(b,0,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 0 L=7.0m floor1
panels(b,0,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 0 L=7.0m floor2
panels(b,0,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 0 L=7.0m floor3
panels(b,1,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 1 L=6.3m floor0
panels(b,1,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 1 L=6.3m floor1
panels(b,1,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 1 L=6.3m floor2
panels(b,1,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 1 L=6.3m floor3
panels(b,2,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 2 L=6.0m floor0
panels(b,2,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 2 L=6.0m floor1
panels(b,2,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 2 L=6.0m floor2
panels(b,2,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 2 L=6.0m floor3
panels(b,3,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 3 L=7.0m floor0
panels(b,3,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 3 L=7.0m floor1
panels(b,3,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 3 L=7.0m floor2
panels(b,3,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 3 L=7.0m floor3
panels(b,4,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 4 L=6.4m floor0
panels(b,4,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 4 L=6.4m floor1
panels(b,4,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 4 L=6.4m floor2
panels(b,4,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 4 L=6.4m floor3
panels(b,5,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 5 L=5.9m floor0
panels(b,5,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 5 L=5.9m floor1
panels(b,5,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 5 L=5.9m floor2
panels(b,5,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 5 L=5.9m floor3
panels(b,6,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 6 L=6.1m floor0
panels(b,6,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 6 L=6.1m floor1
panels(b,6,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 6 L=6.1m floor2
panels(b,6,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 6 L=6.1m floor3
panels(b,7,5,0.8,2.7,w=1.0,arch=False,door_at=2)  # edge 7 L=13.7m floor0
panels(b,7,5,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 7 L=13.7m floor1
panels(b,7,5,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 7 L=13.7m floor2
panels(b,7,5,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 7 L=13.7m floor3
panels(b,8,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 8 L=5.4m floor0
panels(b,8,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 8 L=5.4m floor1
panels(b,8,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 8 L=5.4m floor2
panels(b,8,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 8 L=5.4m floor3
panels(b,9,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 9 L=6.1m floor0
panels(b,9,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 9 L=6.1m floor1
panels(b,9,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 9 L=6.1m floor2
panels(b,9,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 9 L=6.1m floor3
panels(b,10,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 10 L=6.7m floor0
panels(b,10,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 10 L=6.7m floor1
panels(b,10,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 10 L=6.7m floor2
panels(b,10,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 10 L=6.7m floor3
panels(b,11,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 11 L=7.4m floor0
panels(b,11,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 11 L=7.4m floor1
panels(b,11,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 11 L=7.4m floor2
panels(b,11,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 11 L=7.4m floor3
panels(b,12,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 12 L=6.2m floor0
panels(b,12,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 12 L=6.2m floor1
panels(b,12,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 12 L=6.2m floor2
panels(b,12,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 12 L=6.2m floor3
panels(b,13,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 13 L=6.2m floor0
panels(b,13,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 13 L=6.2m floor1
panels(b,13,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 13 L=6.2m floor2
panels(b,13,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 13 L=6.2m floor3
panels(b,14,2,0.8,2.7,w=1.0,arch=False,door_at=None)  # edge 14 L=6.5m floor0
panels(b,14,2,4.6,7.6,w=1.1,arch=False,door_at=None)  # edge 14 L=6.5m floor1
panels(b,14,2,9.2,11.7,w=1.0,arch=False,door_at=None)  # edge 14 L=6.5m floor2
panels(b,14,2,12.7,14.6,w=0.95,arch=False,door_at=None)  # edge 14 L=6.5m floor3
gable_prism(b,bcx,bcy,26,13,15.0,19.5,axis='x',over=0.3,yaw=-0.35)
gable_prism(b,bcx,bcy,13,26,15.0,19.5,axis='y',over=0.3,yaw=-0.35)
prism(b,bcx,bcy,2.0,18.8,23.0,mat='trim',n=12)
cone(b,bcx,bcy,1.7,23.0,26.5,mat='roof',n=12); prism(b,bcx,bcy,0.55,25.6,26.5,mat='trim',n=10)
for e in (7,4,11): b.porch(e,width_frac=0.34,h=4.2,depth=1.8)
band(b,3.9,4.25,'trim',0.14); band(b,14.7,15.15,'trim',0.22)
b.chimney(6,6,20.4); b.chimney(-6,-6,20.4)
# Independent review fix: lantern/dome read as a plain cone spike; narrowed the cap and added a finial drum so it reads as the rebuilt lantern over the Greek-cross roof.
finish(b,EAVE,TOTAL,['Nomination: Greek-cross brick 84x44ft each arm, eaves 50ft, basement+3st, 3-bay pedimented gable wings, Doric entrance porches N/E/W, paired round-head tympanum windows, rebuilt original roof+lantern/dome; photos 1868 NW (original cupola) + later tower (superseded)', 'Queue footprint 511m2 height 15.01880931854248 floors 4 score 120.0 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Text eaves 50ft=15.2m, dome 100ft historic; Overture h15.0=eave; model total to cupola 25m in features')
