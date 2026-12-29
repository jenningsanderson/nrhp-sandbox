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
from _oregon_builder import B,record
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
