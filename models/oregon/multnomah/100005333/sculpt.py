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
 {'gersId':'d9014cff-e3b6-40cb-9795-552358bbc169','version':1,
  'outline':[[-122.6668449,45.537944],[-122.6671968,45.537944],[-122.6671968,45.5378418],[-122.6668449,45.5378418],[-122.6668449,45.537944]]},
]
footprints.use(FOOTPRINTS, name='Williams Avenue YWCA')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100005333'; AZ=210
# Williams Avenue YWCA, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: SUBSTITUTE nomination (NPS Text/Photos not digitized; Portland.gov nomination PDF + Oregon Historic Site Record): 1.5st Colonial Revival 3468sqft wood shingle, side-gabled roof 3 gabled wall dormers north facade, belt courses, arched recessed entry parapet, external brick chimney, double-hung sash
b=B(REF,wall=(0.55, 0.42, 0.32),roof=(0.36, 0.32, 0.28),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.3, 0.28))
EAVE=4.7; TOTAL=7.9; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,27,11,EAVE,TOTAL,axis='x',over=0.35,yaw=0)
panels(b,0,8,1,3.0,w=1.0,arch=False,door_at=4)  # edge 0 L=27.4m floor0
panels(b,1,3,1,3.0,w=1.0,arch=False,door_at=None)  # edge 1 L=11.3m floor0
panels(b,2,8,1,3.0,w=1.0,arch=False,door_at=None)  # edge 2 L=27.4m floor0
panels(b,3,3,1,3.0,w=1.0,arch=False,door_at=None)  # edge 3 L=11.3m floor0
band(b,3.25,3.55,'trim',0.14)
for dx in (-8,0,8): dormer(b,bcx+dx,bcy+4.4,4.9,w=1.5,d=1.3,h=1.7,yaw=3.14)
b.porch(FRONT,width_frac=0.16,h=3.6,depth=1.4)
b.chimney(10,0,8.6)
finish(b,EAVE,TOTAL,['SUBSTITUTE nomination (NPS Text/Photos not digitized; Portland.gov nomination PDF + Oregon Historic Site Record): 1.5st Colonial Revival 3468sqft wood shingle, side-gabled roof 3 gabled wall dormers north facade, belt courses, arched recessed entry parapet, external brick chimney, double-hung sash', 'Queue footprint 312m2 height 7.9 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteNomination', 'url': 'https://www.portland.gov/sites/default/files/2020-09/billy_webb_final.pdf'}, {'kind': 'oregonHistoricSiteRecord', 'url': 'http://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=56067'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100005333'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
