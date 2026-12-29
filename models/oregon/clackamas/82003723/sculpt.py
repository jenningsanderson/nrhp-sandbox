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
REF='82003723'; AZ=315
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# late Gothic/20thC Gothic church,diagonal radial plan,semicircular Sunday School bow NW,tall pointed stained-glass windows,crenellated parapet,corner tower,photo N/W
b=B(REF,wall=(0.88, 0.82, 0.68),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=9.0; TOTAL=20.1; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,12.5,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.1,arch=True,storefront=False,win_h=1.5)
tower_corner(b,FRONT,side=-1,size=4.2,h=15.0,roof_h=2.0,octagon=True)
crests(b,FRONT,EAVE,8)
# Independent review (separate agent, did not sculpt): octagonal corner tower raised to 66ft (TOTAL 12.5->20.1), tall lancet band and crenellated parapet added per N/W photo/Sec7
tower_corner(b,FRONT,side=-1,size=4.4,h=17.6,roof_h=2.5,octagon=True)
panels(b,FRONT,6,1.0,7.6,w=0.9,arch=True)
crenellate(b,FRONT,EAVE,16)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['late Gothic/20thC Gothic church,diagonal radial plan,semicircular Sunday School bow NW,tall pointed stained-glass windows,crenellated parapet,corner tower,photo N/W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 315'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
