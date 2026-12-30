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
 {'gersId':'dcf5e535-0c21-43e1-b855-c9b8f7804724','version':1,
  'outline':[[-122.706446,45.5216991],[-122.7063582,45.5216999],[-122.7063617,45.5218896],[-122.7064412,45.5218889],[-122.7064409,45.5218726],[-122.7065321,45.5218718],[-122.7065309,45.5218042],[-122.7064888,45.5218046],[-122.7064885,45.5217842],[-122.7064403,45.5217847],[-122.7064394,45.5217388],[-122.7064783,45.5217384],[-122.7064776,45.5217028],[-122.7064461,45.5217031],[-122.706446,45.5216991]]},
]
footprints.use(FOOTPRINTS, name='Greenwood, Frederick and Grace, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='91000814'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Arts&Crafts shingle+stucco steep intersecting hipped-gable roof,large clinker brick chimney W front,bays 3 elevations dormers 2,asymmetrical plan,photo S/E
b=B(REF,wall=(0.5, 0.44, 0.38),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=6.4; TOTAL=12.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
chimneys(b,1,TOTAL+0.6);dormers_front(b,FRONT,2,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.68,2.8)
# Independent review (tranche13, separate agent, did not sculpt): roof steepened (TOTAL 10.6->12.2), walls darkened to shingle tone, clinker chimney enlarged to landmark scale
b.box('accent',b.cx,b.cy,TOTAL-3.2,TOTAL+1.2,1.5,1.5)
finish(b,EAVE,TOTAL,['2st Arts&Crafts shingle+stucco steep intersecting hipped-gable roof,large clinker brick chimney W front,bays 3 elevations dormers 2,asymmetrical plan,photo S/E','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
