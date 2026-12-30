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
 {'gersId':'9e9a654b-3126-4381-afa6-03f8ad9f3021','version':1,
  'outline':[[-122.6972437,45.5156339],[-122.6972289,45.5156832],[-122.6973579,45.5157052],[-122.6973714,45.5156589],[-122.6973882,45.5156605],[-122.6974031,45.5156142],[-122.6974149,45.5156307],[-122.6974471,45.5155282],[-122.6973406,45.5155107],[-122.6973318,45.5155353],[-122.6973094,45.5155309],[-122.6972982,45.5155663],[-122.6973081,45.5155691],[-122.6972968,45.5156026],[-122.6972561,45.5155945],[-122.697237,45.5156037],[-122.6972319,45.5156175],[-122.697238,45.5156311],[-122.6972437,45.5156339]]},
]
footprints.use(FOOTPRINTS, name='Rosenberg, Dr. J. J., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='90000828'; AZ=260
# Rosenberg, Dr. J. J., House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Tudor 1933 Herzog, asymmetrical N-S 66x33ft basement+2 floors east exposed, stucco/half-timber stone brick, wood shingle roof hip+gable, east 3-sided 3-story bay conservatory/study half-timber cloverleaf pyramidal roof finial, balconies bay windows stone archways, casements. Photos east bay half-timber, brick balcony
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.44, 0.38, 0.32),trim=(0.36, 0.28, 0.22),accent=(0.25, 0.3, 0.28))
EAVE=6.6; TOTAL=9.8; FRONT=0  # front edge outward normal [0.98, -0.21], L=5.6m
b.walls(EAVE,mat='wall')
gable_prism(b,-1.28,-0.11,17.59,12.11,EAVE,TOTAL,axis='x',over=0.4,yaw=-1.789)  # ridge yaw -102deg, footprint extents 17.6x12.1m
panels(b,0,2,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 0 L=5.6m floor0
panels(b,0,2,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 0 L=5.6m floor1
panels(b,1,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=10.4m floor0
panels(b,1,3,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 1 L=10.4m floor1
panels(b,2,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=5.2m floor0
panels(b,2,2,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 2 L=5.2m floor1
panels(b,4,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=5.2m floor0
panels(b,4,2,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 4 L=5.2m floor1
panels(b,6,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=11.6m floor0
panels(b,6,3,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 6 L=11.6m floor1
panels(b,7,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=8.5m floor0
panels(b,7,3,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 7 L=8.5m floor1
panels(b,8,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 8 L=2.8m floor0
panels(b,8,1,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 8 L=2.8m floor1
panels(b,10,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 10 L=4.0m floor0
panels(b,10,1,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 10 L=4.0m floor1
panels(b,12,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 12 L=3.8m floor0
panels(b,12,1,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 12 L=3.8m floor1
panels(b,13,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 13 L=3.3m floor0
panels(b,13,1,4.15,5.65,w=1.00,arch=False,door_at=None)  # edge 13 L=3.3m floor1
band(b,3.3,3.6,'trim',0.10); band(b,6.2,6.5,'trim',0.10)  # half-timber bands
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; prism(b,mx+n[0]*0.9,my+n[1]*0.9,2.0,0,7.4,mat='wall',n=6); cone(b,mx+n[0]*0.9,my+n[1]*0.9,2.4,7.4,9.6)  # 3-story bay + pyramidal roof
b.chimney(-3,3,10.6)
# Independent review fix (tranche17): three-story half-timbered bay read as a plain prism; added half-timber bands, balcony and arched entry.
band(b,2.4,2.7,'trim',0.16); band(b,4.9,5.2,'trim',0.16); arch_front(b,FRONT,t=0.18,w=1.9,h0=0.2,h1=3.4)
finish(b,EAVE,TOTAL,['Tudor 1933 Herzog, asymmetrical N-S 66x33ft basement+2 floors east exposed, stucco/half-timber stone brick, wood shingle roof hip+gable, east 3-sided 3-story bay conservatory/study half-timber cloverleaf pyramidal roof finial, balconies bay windows stone archways, casements. Photos east bay half-timber, brick balcony', 'Queue footprint 218m2 height 8.0 floors 2 score 76.9 front edge 0 extents 17.6x12.1m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
