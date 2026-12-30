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
 {'gersId':'76ffbb97-e8cf-44a4-95c7-f1f19c68d74d','version':2,
  'outline':[[-122.857673,45.141675],[-122.857604,45.141736],[-122.857828,45.141863],[-122.857897,45.141802],[-122.857673,45.141675]]},
]
footprints.use(FOOTPRINTS, name='Bank of Woodburn')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='96001049'; AZ=45
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Italianate brick/stucco E Front 21ft N Arthur 69ft diagonal NE main entry, decorative brick/stucco corner columns, arched upper windows, 20x20 lean-to, roof slopes W, photo exterior p45; footprint 196m2 vs text ~135m2 noted
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.74, 0.64, 0.54),roof=(0.36, 0.32, 0.3),trim=(0.9, 0.86, 0.78),accent=(0.5, 0.42, 0.34))
EAVE=7.8; TOTAL=8.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=1.5)
columns_front(b,FRONT,2,7.4,0.7,0.8)
# Independent review (separate agent, did not sculpt): diagonal NE corner entry arch + corner columns emphasized per Sec7/exterior photo p45
arch_front(b,FRONT,0.08,2.8,0.1,5.0); band(b,6.9,7.3,'trim',0.15)
finish(b,EAVE,TOTAL,['2st Italianate brick/stucco E Front 21ft N Arthur 69ft diagonal NE main entry, decorative brick/stucco corner columns, arched upper windows, 20x20 lean-to, roof slopes W, photo exterior p45; footprint 196m2 vs text ~135m2 noted','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 45'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=100,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
