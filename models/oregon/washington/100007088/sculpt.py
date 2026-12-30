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
 {'gersId':'7b42040e-29b2-4e01-a8fc-6a78b63c1a4f','version':1,
  'outline':[[-122.7623102,45.4774628],[-122.7623494,45.4775607],[-122.7625227,45.4775266],[-122.7625011,45.4774728],[-122.7627185,45.47743],[-122.7628953,45.4773952],[-122.7629032,45.4774148],[-122.7630139,45.477393],[-122.7630647,45.4775197],[-122.7632517,45.4774829],[-122.763196,45.4773437],[-122.7633132,45.4773206],[-122.7632696,45.4772116],[-122.7631524,45.4772347],[-122.7631334,45.4771871],[-122.7631743,45.477179],[-122.763161,45.4771457],[-122.763124,45.477153],[-122.7630978,45.4770876],[-122.7629185,45.4771229],[-122.7628977,45.477071],[-122.7627009,45.4771097],[-122.7627219,45.477162],[-122.7626541,45.4771753],[-122.7626325,45.4771214],[-122.7623988,45.4771674],[-122.7624236,45.4772294],[-122.7623571,45.4772425],[-122.7623539,45.4772344],[-122.7622135,45.4772621],[-122.7622484,45.4773494],[-122.7622635,45.4773464],[-122.7622798,45.4773871],[-122.7622692,45.4773892],[-122.7622996,45.4774649],[-122.7623102,45.4774628]]},
]
footprints.use(FOOTPRINTS, name='Portland Golf Club Clubhouse and Golf Course')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100007088'; AZ=215
# Portland Golf Club Clubhouse and Golf Course, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: SUBSTITUTE web nomination text (NPS/SHPO PDF not retrieved): 1.5st Shingle Style 38000sqft wood frame brick+painted cedar shingles, steep hipped-on-gable wide eaves verandas, gabled dormers, S turret conical roof, stone rubble foundation; no photo PDF
b=B(REF,wall=(0.7, 0.52, 0.38),roof=(0.36, 0.32, 0.28),trim=(0.93, 0.89, 0.8),accent=(0.55, 0.38, 0.28))
EAVE=7.5; TOTAL=12.0; FRONT=24  # front edge compass 164deg L=18.9m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=11.2m floor0
panels(b,1,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=14.0m floor0
panels(b,2,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=6.2m floor0
panels(b,3,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=17.6m floor0
panels(b,4,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=14.3m floor0
panels(b,6,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=9.0m floor0
panels(b,7,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=14.6m floor0
panels(b,8,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 8 L=15.2m floor0
panels(b,9,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=16.0m floor0
panels(b,10,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 10 L=9.5m floor0
panels(b,11,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=12.5m floor0
panels(b,12,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 12 L=9.5m floor0
panels(b,13,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 13 L=5.5m floor0
panels(b,14,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 14 L=3.3m floor0
panels(b,15,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 15 L=3.8m floor0
panels(b,16,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 16 L=3.0m floor0
panels(b,17,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 17 L=7.5m floor0
panels(b,18,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 18 L=14.5m floor0
panels(b,19,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 19 L=6.0m floor0
panels(b,20,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 20 L=15.9m floor0
panels(b,21,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 21 L=6.0m floor0
panels(b,22,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 22 L=5.5m floor0
panels(b,23,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 23 L=6.2m floor0
panels(b,24,5,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 24 L=18.9m floor0
panels(b,25,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 25 L=7.1m floor0
panels(b,26,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 26 L=5.4m floor0
panels(b,28,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 28 L=11.4m floor0
panels(b,29,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 29 L=10.0m floor0
panels(b,31,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 31 L=4.7m floor0
panels(b,33,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 33 L=8.7m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
tx,ty=a[0]+(c[0]-a[0])*0.82,b.cy+(a[1]+(c[1]-a[1])*0.82-b.cy)*0.82
b.tower(tx-b.cx,ty-b.cy,4.0,11.2,roof_h=3.4)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.porch(FRONT,width_frac=0.88,h=3.2,depth=2.4)
band(b,3.2,3.55,'trim',0.06)
b.chimney(x=12.0,y=0,h=12.45)
# Independent review (separate agent, tranche7): DEMOTE held: substitute source not in cache/retrieved, no photo to verify; footprint 2738m2/86x54m sprawl vs 1.5st clubhouse, fan roof form unverifiable
band2(b,EAVE-0.4,EAVE,'trim',0.3)
_p=b.pts[FRONT]; turret(b,_p[0],_p[1],2.2,EAVE+1.0,3.4)
porch_cols(b,FRONT,0.6,3.2,2.4,6)
finish(b,EAVE,TOTAL,['SUBSTITUTE web nomination text (NPS/SHPO PDF not retrieved): 1.5st Shingle Style 38000sqft wood frame brick+painted cedar shingles, steep hipped-on-gable wide eaves verandas, gabled dormers, S turret conical roof, stone rubble foundation; no photo PDF','Queue footprint 2738m2 height 14.0 floors None score 132.0 front edge 24'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'substituteNominationText','source':'DocsLib copy of NRHP registration form (NPS/SHPO PDF not retrieved)','url':'https://docslib.org/download/7348955/national-register-of-historic-places-registration-form'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=True,held_reason='HELD substitute source not cached/retrieved and no photo PDF; footprint 2738m2/86x54m sprawl vs 1.5st clubhouse form unverifiable',mismatch='HELD substitute source not cached/retrieved and no photo PDF; footprint 2738m2/86x54m sprawl vs 1.5st clubhouse form unverifiable',az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
