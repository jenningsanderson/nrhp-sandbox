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
 {'gersId':'f69a1f47-4e3b-41a7-a081-9efb39e57b88','version':1,
  'outline':[[-122.6792685,45.5152221],[-122.6793205,45.5151284],[-122.679372,45.5151421],[-122.6794321,45.51503],[-122.6793828,45.5150159],[-122.6794255,45.514939],[-122.6794455,45.5149444],[-122.6795108,45.5148262],[-122.6790952,45.5147133],[-122.6789881,45.5146843],[-122.6789229,45.5148024],[-122.67903,45.5148315],[-122.6790535,45.5148379],[-122.6790195,45.5148992],[-122.6789645,45.5148878],[-122.6789075,45.5148891],[-122.6788725,45.5149058],[-122.6788435,45.5149314],[-122.6788305,45.5149583],[-122.6788285,45.5149839],[-122.6788415,45.5150134],[-122.6788675,45.5150326],[-122.6788945,45.5150467],[-122.6789325,45.5150571],[-122.6788975,45.5151211],[-122.6788785,45.5151161],[-122.6787742,45.5150879],[-122.6787102,45.5152043],[-122.6788145,45.5152325],[-122.6792235,45.515344],[-122.6792885,45.5152276],[-122.6792685,45.5152221]]},
]
footprints.use(FOOTPRINTS, name='Portland City Hall')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='74001711'; AZ=305
# Portland City Hall, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 4st Renaissance Revival granite 200x110ft, articulated floors entablature bracketed cornice balustrade urns, porte-cochere loggia, apsidal wing pavilions; photo W front
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.89, 0.8),accent=(0.55, 0.48, 0.38))
EAVE=17.0; TOTAL=18.6; FRONT=6  # front edge compass 201deg L=34.7m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 0 L=11.1m floor0
panels(b,0,3,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 0 L=11.1m floor1
panels(b,0,3,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 0 L=11.1m floor2
panels(b,0,3,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 0 L=11.1m floor3
panels(b,1,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 1 L=4.3m floor0
panels(b,1,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 1 L=4.3m floor1
panels(b,1,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 1 L=4.3m floor2
panels(b,1,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 1 L=4.3m floor3
panels(b,2,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 2 L=13.2m floor0
panels(b,2,3,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 2 L=13.2m floor1
panels(b,2,3,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 2 L=13.2m floor2
panels(b,2,3,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 2 L=13.2m floor3
panels(b,3,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 3 L=4.1m floor0
panels(b,3,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 3 L=4.1m floor1
panels(b,3,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 3 L=4.1m floor2
panels(b,3,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 3 L=4.1m floor3
panels(b,4,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 4 L=9.1m floor0
panels(b,4,2,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 4 L=9.1m floor1
panels(b,4,2,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 4 L=9.1m floor2
panels(b,4,2,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 4 L=9.1m floor3
panels(b,6,3,0.90,2.55,w=1.15,arch=False,door_at=1)  # edge 6 L=14.0m floor0
panels(b,6,3,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 6 L=14.0m floor1
panels(b,6,3,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 6 L=14.0m floor2
panels(b,6,3,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 6 L=14.0m floor3
panels(b,7,8,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 7 L=34.7m floor0
panels(b,7,8,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 7 L=34.7m floor1
panels(b,7,8,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 7 L=34.7m floor2
panels(b,7,8,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 7 L=34.7m floor3
panels(b,8,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 8 L=8.9m floor0
panels(b,8,2,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 8 L=8.9m floor1
panels(b,8,2,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 8 L=8.9m floor2
panels(b,8,2,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 8 L=8.9m floor3
panels(b,9,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 9 L=14.0m floor0
panels(b,9,3,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 9 L=14.0m floor1
panels(b,9,3,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 9 L=14.0m floor2
panels(b,9,3,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 9 L=14.0m floor3
panels(b,10,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 10 L=9.0m floor0
panels(b,10,2,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 10 L=9.0m floor1
panels(b,10,2,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 10 L=9.0m floor2
panels(b,10,2,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 10 L=9.0m floor3
panels(b,12,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 12 L=7.3m floor0
panels(b,12,2,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 12 L=7.3m floor1
panels(b,12,2,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 12 L=7.3m floor2
panels(b,12,2,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 12 L=7.3m floor3
panels(b,13,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 13 L=4.5m floor0
panels(b,13,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 13 L=4.5m floor1
panels(b,13,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 13 L=4.5m floor2
panels(b,13,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 13 L=4.5m floor3
panels(b,14,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 14 L=4.4m floor0
panels(b,14,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 14 L=4.4m floor1
panels(b,14,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 14 L=4.4m floor2
panels(b,14,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 14 L=4.4m floor3
panels(b,15,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 15 L=3.3m floor0
panels(b,15,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 15 L=3.3m floor1
panels(b,15,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 15 L=3.3m floor2
panels(b,15,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 15 L=3.3m floor3
panels(b,16,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 16 L=3.6m floor0
panels(b,16,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 16 L=3.6m floor1
panels(b,16,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 16 L=3.6m floor2
panels(b,16,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 16 L=3.6m floor3
panels(b,17,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 17 L=3.1m floor0
panels(b,17,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 17 L=3.1m floor1
panels(b,17,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 17 L=3.1m floor2
panels(b,17,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 17 L=3.1m floor3
panels(b,18,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 18 L=2.8m floor0
panels(b,18,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 18 L=2.8m floor1
panels(b,18,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 18 L=2.8m floor2
panels(b,18,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 18 L=2.8m floor3
panels(b,19,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 19 L=3.4m floor0
panels(b,19,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 19 L=3.4m floor1
panels(b,19,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 19 L=3.4m floor2
panels(b,19,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 19 L=3.4m floor3
panels(b,20,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 20 L=2.9m floor0
panels(b,20,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 20 L=2.9m floor1
panels(b,20,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 20 L=2.9m floor2
panels(b,20,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 20 L=2.9m floor3
panels(b,21,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 21 L=2.6m floor0
panels(b,21,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 21 L=2.6m floor1
panels(b,21,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 21 L=2.6m floor2
panels(b,21,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 21 L=2.6m floor3
panels(b,22,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 22 L=3.2m floor0
panels(b,22,1,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 22 L=3.2m floor1
panels(b,22,1,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 22 L=3.2m floor2
panels(b,22,1,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 22 L=3.2m floor3
panels(b,23,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 23 L=7.6m floor0
panels(b,23,2,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 23 L=7.6m floor1
panels(b,23,2,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 23 L=7.6m floor2
panels(b,23,2,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 23 L=7.6m floor3
panels(b,25,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 25 L=8.7m floor0
panels(b,25,2,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 25 L=8.7m floor1
panels(b,25,2,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 25 L=8.7m floor2
panels(b,25,2,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 25 L=8.7m floor3
panels(b,26,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 26 L=13.8m floor0
panels(b,26,3,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 26 L=13.8m floor1
panels(b,26,3,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 26 L=13.8m floor2
panels(b,26,3,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 26 L=13.8m floor3
panels(b,27,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 27 L=8.7m floor0
panels(b,27,2,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 27 L=8.7m floor1
panels(b,27,2,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 27 L=8.7m floor2
panels(b,27,2,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 27 L=8.7m floor3
panels(b,28,8,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 28 L=34.2m floor0
panels(b,28,8,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 28 L=34.2m floor1
panels(b,28,8,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 28 L=34.2m floor2
panels(b,28,8,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 28 L=34.2m floor3
panels(b,29,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 29 L=13.8m floor0
panels(b,29,3,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 29 L=13.8m floor1
panels(b,29,3,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 29 L=13.8m floor2
panels(b,29,3,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 29 L=13.8m floor3
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE-0.9,EAVE-0.1,'trim',0.34)
b.porch(FRONT,width_frac=0.34,h=6.8,depth=2.6)
for s in (-0.13,0.13):
 x=mid[0]+(c[0]-a[0])*s+n[0]*1.9; y=mid[1]+(c[1]-a[1])*s+n[1]*1.9; b.box('trim',x,y,0,6.8,0.42,0.42)
# Independent review (separate agent, tranche7): parapet deck cap + bracketed cornice/balustrade band + porte-cochere columns + urns
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,EAVE-0.9,EAVE-0.25,'trim',0.34)
porch_cols(b,FRONT,0.36,4.6,3.0,4,rail=False)
finish(b,EAVE,TOTAL,['4st Renaissance Revival granite 200x110ft, articulated floors entablature bracketed cornice balustrade urns, porte-cochere loggia, apsidal wing pavilions; photo W front','Queue footprint 2500m2 height 18.5 floors 4 score 140.0 front edge 6'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
