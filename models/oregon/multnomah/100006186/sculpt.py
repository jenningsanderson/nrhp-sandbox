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
 {'gersId':'10f18fcf-3e25-4edc-b982-47d3a63ba7cf','version':1,
  'outline':[[-122.6761858,45.5203258],[-122.6760453,45.520586],[-122.6761132,45.520604],[-122.6764148,45.5206839],[-122.6764818,45.5205599],[-122.67654,45.5204521],[-122.6765553,45.5204238],[-122.676479,45.5204036],[-122.6761858,45.5203258]]},
]
footprints.use(FOOTPRINTS, name='J. K. Gill Company Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='100006186'
# J. K. Gill Company Building, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: SUBSTITUTE (NPS Text/Photos not digitized): Oregon SHPO nomination copy via search: 10st Commercial Style concrete stucco, pilaster bays, 3-level storefront base, paired windows above, parapet medallion frieze, 100x100ft corner lot; no nomination photo viewed
b=B(REF,wall=(0.8, 0.76, 0.68),roof=(0.45, 0.43, 0.4),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=36.4; TOTAL=37.2; FLOORS=10
FRONT=front_edge(b,291)  # principal facade azimuth ~291deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=True,win_h=min(1.55,EAVE/FLOORS*0.55))
band(b,EAVE-0.38,EAVE,'trim',0.16)
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
# Independent review fix (separate reviewer, did not sculpt): substitute-source building (NPS nomination not digitized, no nomination photo viewed; not reverified): pilaster bays, three-level storefront base and medallion frieze added per SHPO substitute description
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.08,0.24,0.4,0.56,0.72,0.88):
 _x,_y=_fp(_t,0.3); b.box('trim',_x,_y,0.4,EAVE-0.4,0.85,0.42,yaw=_yaw)
band(b,0,10.6,'accent',0.18); band(b,EAVE-1.7,EAVE-0.7,'trim',0.2)
for _t in (0.16,0.32,0.48,0.64,0.8):
 _x,_y=_fp(_t,0.42); prism(b,_x,_y,0.42,EAVE-1.55,EAVE-0.85,'accent',n=12)
AZ=(180-291-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['SUBSTITUTE (NPS Text/Photos not digitized): Oregon SHPO nomination copy via search: 10st Commercial Style concrete stucco, pilaster bays, 3-level storefront base, paired windows above, parapet medallion frieze, 100x100ft corner lot; no nomination photo viewed','Queue footprint 953m2 height 36.4 score 62.2 front azimuth ~291'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=[{'kind':'substituteNominationOregonSHPO','url':'http://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/MP100006186.pdf','note':'NPS Text/Photos not digitized (not-pdf); substitute labelled'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/100006186'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
