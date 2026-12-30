# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'42071a63-17cc-47eb-8cdd-f8aed9f51bdc','version':1,
  'outline':[[-122.699081,45.5077281],[-122.6990742,45.5077529],[-122.6991467,45.5077693],[-122.6991532,45.5077363],[-122.6991728,45.50774],[-122.6991821,45.5077289],[-122.699245,45.5077455],[-122.6992738,45.5076848],[-122.6992463,45.5076798],[-122.6993116,45.5075583],[-122.6992134,45.5075328],[-122.6991754,45.507606],[-122.6991517,45.5075969],[-122.6991306,45.5076028],[-122.6991198,45.5076248],[-122.6990647,45.5076081],[-122.6990757,45.5075915],[-122.6990523,45.5075892],[-122.6990353,45.5076032],[-122.6989902,45.5075945],[-122.6989415,45.5076925],[-122.6990359,45.5077194],[-122.6990432,45.5077056],[-122.6990628,45.5077093],[-122.6990536,45.5077245],[-122.699081,45.5077281]]},
]
footprints.use(FOOTPRINTS, name='Zimmerman, Walter S., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='91000141'; AZ=215; EAVE=6.8; TOTAL=10.8; FLOORS=2
# Zimmerman, Walter S., House, Portland -- bespoke manual sculpt, tranche24. Front outward az 290deg per nomination/photo; render az 215.
# Evidence: Sec7+photos: Wade Pipes house 1931 L wings c80ft, brick first Flemish bond salmon-brown, steep combination shingle roofs, round stair tower at L angle curved sash, steel casements bow windows east, arched brick entry arcaded porch polygonal breakfast room; photos steep gables brick/stucco
b=B(REF, wall=(0.66, 0.44, 0.36), roof=(0.38, 0.34, 0.32), trim=(0.9, 0.86, 0.78), accent=(0.5, 0.4, 0.34))
FRONT=front_edge(b,290)
b.walls(EAVE); band(b,0,3.4,'accent'); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=3.1,w=1.1,arch=True); tower_corner(b,FRONT,side=1,size=4.0,h=9.2,roof_h=2.8,octagon=True); porch_front(b,FRONT,width_frac=0.4,depth=2.0,h=3.1,cols=3); chimneys(b,2,TOTAL+0.5,mat='accent')
# render2 fix after render1-vs-photo review:
bay_front(b,FRONT,2,EAVE,side=0.3,size=2.8)
# independent review fix (render3): tower at front corner vs round stair tower at L angle, arcaded porch/bow windows weak; kept tower (footprint-rooted, labelled), added two-arched arcaded porch panels + bow window
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
panels(b,FRONT,2,0.2,3.0,w=1.55,arch=True); bay_front(b,FRONT,1,EAVE,side=0.72,size=2.9)

finish(b,EAVE,TOTAL,['Sec7+photos: Wade Pipes house 1931 L wings c80ft, brick first Flemish bond salmon-brown, steep combination shingle roofs, round stair tower at L angle curved sash, steel casements bow windows east, arched brick entry arcaded porch polygonal breakfast room; photos steep gables brick/stucco','Queue footprint 395m2 GERS 42071a63-17cc-47eb-8cdd-f8aed9f51bdc front az 290deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 6.0; see evidence')
