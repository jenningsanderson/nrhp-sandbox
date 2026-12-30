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
 {'gersId':'d5998155-6fe3-4b88-8679-697e8e430018','version':2,
  'outline':[[-124.2274399,43.3734056],[-124.2275307,43.373419],[-124.227564,43.3734592],[-124.2276082,43.3734399],[-124.2275888,43.3734164],[-124.2276194,43.373307],[-124.2276533,43.3732931],[-124.2276263,43.3732584],[-124.2275633,43.3732843],[-124.2274775,43.3732716],[-124.2274399,43.3734056]]},
]
footprints.use(FOOTPRINTS, name='Mingus Park Community Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='100011838'; AZ=223; EAVE=3.4; TOTAL=7.4; FLOORS=1
# Mingus Park Community Building, Coos Bay -- bespoke manual sculpt, tranche24. Front outward az 282deg per nomination/photo; render az 223.
# Evidence: Substitute SHPO nomination Sec7+embedded photos: WPA Rustic 1939-40 1st 1968sqft vertical D-log siding, tall Dutch gable cedar shakes, diagonal NW/SW gabled wings, west recessed porch log columns French doors, stone+brick chimneys, rock-veneer foundation, green plywood-covered windows in photos
b=B(REF, wall=(0.45, 0.3, 0.2), roof=(0.42, 0.36, 0.3), trim=(0.25, 0.55, 0.32), accent=(0.55, 0.5, 0.45))
FRONT=front_edge(b,282)
b.walls(EAVE); band(b,0,0.7,'stone'); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,1,EAVE,spacing=2.8,w=1.2,win_h=1.5); porch_front(b,FRONT,width_frac=0.6,depth=2.1,h=3.0,cols=2); chimneys(b,2,TOTAL+0.5,mat='stone')
# render2 fix after render1-vs-photo review:
panels(b,FRONT,3,0.2,2.6,w=1.1,mat='trim')
# independent review fix (render3): green pediment triangle misread trim colour as building form; photo/Sec7 Dutch-gable wood front, green only plywood window covers. Removed pediment, kept green panels, added log porch columns + brown gable panel
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.colors['trim']=(0.25,0.55,0.32); _x,_y=_fp(0.5,0.16); b.tri('wall',b.P(_fp(0.28,0.16),EAVE-0.15),b.P(_fp(0.72,0.16),EAVE-0.15),b.P(_fp(0.5,0.16),TOTAL+0.2));
for _t in (0.32,0.68):
 _x,_y=_fp(_t,2.0); b.box('wall',_x,_y,0,3.0,0.34,0.34)

finish(b,EAVE,TOTAL,['Substitute SHPO nomination Sec7+embedded photos: WPA Rustic 1939-40 1st 1968sqft vertical D-log siding, tall Dutch gable cedar shakes, diagonal NW/SW gabled wings, west recessed porch log columns French doors, stone+brick chimneys, rock-veneer foundation, green plywood-covered windows in photos','Queue footprint 214m2 GERS d5998155-6fe3-4b88-8679-697e8e430018 front az 282deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed', 'SUBSTITUTE: NPS pdfhost Text/Photos absent (1965-byte placeholders); Oregon SHPO nomination PDF used, cached as 100011838-Text.pdf'],materials=[{'kind':'substituteNominationText+embeddedPhotos','url':'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/MP100011838.pdf','cache':'conflation/oregon/cache/100011838-Text.pdf','note':'Oregon SHPO copy of nomination; NPS pdfhost file absent'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch='NPS pdfhost file absent; substitute Oregon SHPO nomination PDF (same nomination) cached as Text, photos embedded therein',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 3.2648370265960693; see evidence')
