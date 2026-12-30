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
 {'gersId':'9fe037ec-eb95-4186-970a-9f88da03718d','version':2,
  'outline':[[-122.6791095,45.517155],[-122.6789683,45.5174135],[-122.6788962,45.5175453],[-122.6792366,45.5176366],[-122.6793087,45.5175048],[-122.6794499,45.5172464],[-122.67951,45.5171365],[-122.6795218,45.5171148],[-122.6791815,45.5170235],[-122.6791095,45.517155]]},
]
footprints.use(FOOTPRINTS, name='Public Service Building and Garage')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='96000998'; AZ=270
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 16st Public Service Bldg (footprint is tower, garage on Fifth not in polygon): 2st rusticated terra-cotta base, brick shaft, 12-bay W facade, wings 12st, central mass setback with 2st attic/loggia and metal hip roof; nomination photos embedded in Text PDF viewed
b=B(REF,wall=(0.62, 0.45, 0.36),roof=(0.42, 0.3, 0.24),trim=(0.85, 0.78, 0.68),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.62, 0.45, 0.36)
EAVE=37; TOTAL=55; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); band(b,0,7,'trim',0.12); band(b,36.2,37.2,'trim',0.14)
openings(b,FRONT,12,EAVE,spacing=3.4,w=1.15,storefront=True,win_h=1.5)
ax=b._axis(); yaw=math.atan2(ax[1],ax[0]); perp=[-ax[1],ax[0]]
b.box('wall',b.cx,b.cy,37,50,30,23,yaw=yaw)
for sgn in (-1,1):
 for k in range(10):
  t=-13.5+k*3.0; x=b.cx+ax[0]*t+perp[0]*sgn*11.6; y=b.cy+ax[1]*t+perp[1]*sgn*11.6
  for f in range(4): b.box('glass',x,y,38.2+f*3.1,39.7+f*3.1,1.15,0.14,yaw=yaw)
# rotated hip roof over central mass (local transform; hip_prism rotates about origin)
def _T(dx,dy,hh): return [b.cx+dx*math.cos(yaw)-dy*math.sin(yaw),hh,-(b.cy+dx*math.sin(yaw)+dy*math.cos(yaw))]
for _sgn in (-1,1):
 b.quad('roof',_T(-14.4,_sgn*11,50),_T(14.4,_sgn*11,50),_T(6.5,0,55),_T(-6.5,0,55))
 b.tri('roof',_T(_sgn*14.4,-11,50),_T(_sgn*14.4,11,50),_T(_sgn*6.5,0,55))
# Independent review (separate agent, did not sculpt): five round-arched terra-cotta ground openings added per Sec7/photo (arcade was plain storefront panels)
from _oregon_review_helpers import arch_front
for _t in (0.18,0.34,0.5,0.66,0.82): arch_front(b,FRONT,_t,3.2,0.2,6.2)
finish(b,EAVE,TOTAL,['16st Public Service Bldg (footprint is tower, garage on Fifth not in polygon): 2st rusticated terra-cotta base, brick shaft, 12-bay W facade, wings 12st, central mass setback with 2st attic/loggia and metal hip roof; nomination photos embedded in Text PDF viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Separate Photos PDF not digitized; embedded Text photos viewed','Unseen elevations inferred plain from footprint; secondary bay rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'nominationText','url':record(REF)['nominationTextUrl'],'cache':f'conflation/oregon/cache/{REF}-Text.pdf','note':'photos embedded in Text PDF viewed; separate Photos PDF not digitized'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=-125,height_note='Eave/total from nomination stories/form and photos; see evidence')
