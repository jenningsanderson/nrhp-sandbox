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
REF='86002921'; AZ=45
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 3st+basement/attic Art Deco limestone courthouse 197x75ft,flat roof small parapet,stepped roofline,fluted pilasters,eagles,NE facade,photo facade
b=B(REF,wall=(0.72, 0.68, 0.6),roof=(0.62, 0.62, 0.6),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=13.5; TOTAL=14.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.8,w=1.4,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,2,6.5,1.2,0.25)
band(b,12.8,13.5,'trim',0.14)
crests(b,FRONT,EAVE,6)
# Independent review (separate agent, did not sculpt): held confirmed (footprint fragment of 197x75ft main volume+annex); fluted-pilaster cornice band and stepped parapet crests added per NE photo/Sec7
band(b,12.6,13.5,'trim',0.22)
crests(b,FRONT,EAVE,10)
band(b,0,1.1,'stone',0.16)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['3st+basement/attic Art Deco limestone courthouse 197x75ft,flat roof small parapet,stepped roofline,fluted pilasters,eagles,NE facade,photo facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 45'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 38x34m/723m2 is fragment of 197x75ft (60x23m) building; modelled volume would misstate length/plan',mismatch='HELD footprint 38x34m/723m2 is fragment of 197x75ft (60x23m) building; modelled volume would misstate length/plan',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
