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
 {'gersId':'7005256b-5ca7-4bb6-afa4-b0967e0c15c9','version':1,
  'outline':[[-122.5796311,45.5289982],[-122.579759,45.528999],[-122.5797577,45.5291105],[-122.5799092,45.5291113],[-122.5799136,45.5287315],[-122.5797636,45.5287307],[-122.5797617,45.5288952],[-122.5796927,45.5288948],[-122.5796927,45.5288895],[-122.5795755,45.5288888],[-122.5795754,45.5288957],[-122.5795603,45.5288956],[-122.579563,45.5286689],[-122.5799205,45.5286711],[-122.5799219,45.5285586],[-122.5795829,45.5285566],[-122.5795831,45.5285463],[-122.5795063,45.5285459],[-122.5795061,45.5285566],[-122.5793288,45.5285555],[-122.5793275,45.5286633],[-122.579416,45.5286638],[-122.5794151,45.5287335],[-122.5793998,45.5287334],[-122.5793994,45.5287681],[-122.5793839,45.5287681],[-122.5793836,45.5287979],[-122.5793982,45.528798],[-122.5793978,45.5288244],[-122.5794124,45.5288245],[-122.5794116,45.528893],[-122.5793208,45.5288925],[-122.5793195,45.5289968],[-122.5795704,45.5289982],[-122.57957,45.5290328],[-122.5796307,45.5290331],[-122.5796311,45.5289982]]},
]
footprints.use(FOOTPRINTS, name='German Baptist Old People’s Home')
from _t10_helpers import *
from _oregon_finish import finish
REF='100005724'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# SUBSTITUTE SHPO nomination PDF: 2st+daylight basement Colonial Revival red brick donut wings 1928-50 around courtyard,slate gable roofs (flat ear-clip leaves court open,pediment=central cross gable),E entry portico grouped columns,8/1 sash,photos E/courtyard
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.35, 0.38, 0.42),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=8.6; TOTAL=11.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
pediment_front(b,FRONT,EAVE,TOTAL,0.24,0.8);columns_front(b,FRONT,4,3.4,1.6,0.24);crests(b,FRONT,EAVE,6)
# Independent review (tranche13, separate agent, did not sculpt): substitute SHPO nomination: flat slate cap replaced by gable-prism slate roofs over all four donut wings (courtyard stays open); entry pediment retained
from _oregon_tranche1_helpers import gable_prism as _gp;_xs=[p[0] for p in b.pts];_ys=[p[1] for p in b.pts];_x0,_x1,_y0,_y1=min(_xs),max(_xs),min(_ys),max(_ys);_gp(b,(_x0+_x1)/2,_y0+6.2,_x1-_x0-4,12.4,EAVE,TOTAL,axis='x');_gp(b,(_x0+_x1)/2,_y1-6.2,_x1-_x0-16,12.4,EAVE,TOTAL,axis='x');_gp(b,_x1-6.2,(_y0+_y1)/2,12.4,_y1-_y0-16,EAVE,TOTAL,axis='y');_gp(b,_x0+6.2,(_y0+_y1)/2,12.4,_y1-_y0-16,EAVE,TOTAL,axis='y')
finish(b,EAVE,TOTAL,['SUBSTITUTE SHPO nomination PDF: 2st+daylight basement Colonial Revival red brick donut wings 1928-50 around courtyard,slate gable roofs (flat ear-clip leaves court open,pediment=central cross gable),E entry portico grouped columns,8/1 sash,photos E/courtyard','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'SUBSTITUTE source labelled; nomination not digitized at NPS'],materials=[{"kind":"substituteSHPONomination","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100005724.pdf","cache":"conflation/oregon/cache/100005724-Substitute-SHPO.pdf","note":"Oregon SHPO nomination PDF; NPS PDFs not digitized"}],held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
