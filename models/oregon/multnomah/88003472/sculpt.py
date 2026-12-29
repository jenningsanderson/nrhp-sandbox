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
REF='88003472'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st Mediterranean/Renaissance stucco school,arcaded entry 3 arches,round-headed openings,low roofs,modillioned cornice,terra-cotta friezes,photo W
b=B(REF,wall=(0.88, 0.82, 0.68),roof=(0.45, 0.35, 0.28),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.2; TOTAL=6.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.8,w=1.8,arch=True,storefront=False,win_h=1.5)
columns_front(b,FRONT,3,4.2,1.4,0.22)
band(b,4.7,5.2,'trim',0.12)
# Independent review (separate agent, did not sculpt): held confirmed (campus additions merged); arcaded entry (3 arches) and terra-cotta frieze band added per W photo/Sec7
columns_front(b,FRONT,4,4.6,1.8,0.3)
band(b,4.55,5.2,'accent',0.16)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st Mediterranean/Renaissance stucco school,arcaded entry 3 arches,round-headed openings,low roofs,modillioned cornice,terra-cotta friezes,photo W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions; uniform volume misrepresents campus plan',mismatch='HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions; uniform volume misrepresents campus plan',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
