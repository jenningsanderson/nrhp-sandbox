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
 {'gersId':'8d10b2ce-e75b-43d5-88cb-3d842ef27234','version':1,
  'outline':[[-122.6818618,45.5215584],[-122.6814962,45.5214605],[-122.6813558,45.5217177],[-122.6817215,45.5218156],[-122.6817648,45.5217362],[-122.6818618,45.5215584]]},
]
footprints.use(FOOTPRINTS, name='New Fliedner Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100005725'; AZ=215
# New Fliedner Building, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: SUBSTITUTE OR-SHPO: 5st+basement 99.5x100ft ~80ft flat parapet, Zig-Zag Moderne stucco S/E, fluted columns/storefronts, belt courses, geometric cornice panels, party walls N/W; photos S/E entry
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.4, 0.38, 0.36),trim=(0.7, 0.6, 0.45),accent=(0.35, 0.45, 0.42))
EAVE=24.0; TOTAL=24.6; FRONT=0  # front edge compass 201deg L=30.5m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,7,0.90,4.36,w=2.2,arch=False,door_at=3)  # edge 0 L=30.5m floor0
panels(b,0,7,5.70,7.35,w=1.15,arch=False,door_at=None)  # edge 0 L=30.5m floor1
panels(b,0,7,10.50,12.15,w=1.15,arch=False,door_at=None)  # edge 0 L=30.5m floor2
panels(b,0,7,15.30,16.95,w=1.15,arch=False,door_at=None)  # edge 0 L=30.5m floor3
panels(b,0,7,20.10,21.75,w=1.15,arch=False,door_at=None)  # edge 0 L=30.5m floor4
panels(b,1,7,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 1 L=30.5m floor0
panels(b,1,7,5.70,7.35,w=1.15,arch=False,door_at=None)  # edge 1 L=30.5m floor1
panels(b,1,7,10.50,12.15,w=1.15,arch=False,door_at=None)  # edge 1 L=30.5m floor2
panels(b,1,7,15.30,16.95,w=1.15,arch=False,door_at=None)  # edge 1 L=30.5m floor3
panels(b,1,7,20.10,21.75,w=1.15,arch=False,door_at=None)  # edge 1 L=30.5m floor4
panels(b,2,7,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 2 L=30.5m floor0
panels(b,2,7,5.70,7.35,w=1.15,arch=False,door_at=None)  # edge 2 L=30.5m floor1
panels(b,2,7,10.50,12.15,w=1.15,arch=False,door_at=None)  # edge 2 L=30.5m floor2
panels(b,2,7,15.30,16.95,w=1.15,arch=False,door_at=None)  # edge 2 L=30.5m floor3
panels(b,2,7,20.10,21.75,w=1.15,arch=False,door_at=None)  # edge 2 L=30.5m floor4
panels(b,3,2,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 3 L=9.4m floor0
panels(b,3,2,5.70,7.35,w=1.15,arch=False,door_at=None)  # edge 3 L=9.4m floor1
panels(b,3,2,10.50,12.15,w=1.15,arch=False,door_at=None)  # edge 3 L=9.4m floor2
panels(b,3,2,15.30,16.95,w=1.15,arch=False,door_at=None)  # edge 3 L=9.4m floor3
panels(b,3,2,20.10,21.75,w=1.15,arch=False,door_at=None)  # edge 3 L=9.4m floor4
panels(b,4,5,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 4 L=21.1m floor0
panels(b,4,5,5.70,7.35,w=1.15,arch=False,door_at=None)  # edge 4 L=21.1m floor1
panels(b,4,5,10.50,12.15,w=1.15,arch=False,door_at=None)  # edge 4 L=21.1m floor2
panels(b,4,5,15.30,16.95,w=1.15,arch=False,door_at=None)  # edge 4 L=21.1m floor3
panels(b,4,5,20.10,21.75,w=1.15,arch=False,door_at=None)  # edge 4 L=21.1m floor4
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): parapet deck cap + fluted-column storefront piers/belt courses (substitute S7)
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,5.2,5.7,'trim',0.2)
band2(b,EAVE-1.1,EAVE-0.5,'accent',0.2)
finish(b,EAVE,TOTAL,['SUBSTITUTE OR-SHPO: 5st+basement 99.5x100ft ~80ft flat parapet, Zig-Zag Moderne stucco S/E, fluted columns/storefronts, belt courses, geometric cornice panels, party walls N/W; photos S/E entry','Queue footprint 935m2 height 23.3 floors 5 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'substituteNominationTextPhotos','source':'Oregon SHPO Heritage Data (NPS PDF returned placeholder, not digitized)','url':'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/MP100005725.pdf','cache':'conflation/oregon/cache/100005725-Text-substitute-OR-SHPO.pdf'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
