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
 {'gersId':'4125536a-cb8b-4b8d-b2c1-ccbaf5b4f0da','version':4,
  'outline':[[-118.7882399,45.6707698],[-118.7881466,45.6707985],[-118.7880849,45.6708177],[-118.7878151,45.6709007],[-118.7878487,45.670954],[-118.7878005,45.6709689],[-118.7879484,45.6712035],[-118.7884215,45.6710579],[-118.7882399,45.6707698]]},
]
footprints.use(FOOTPRINTS, name='US Post Office and Courthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='85000544'; AZ=0
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 3st Second Renaissance Revival red brick,7-bay N facade,rusticated 1st,pilasters 2nd/3rd,arched French windows,sandstone parapet/balustrade,flat roof,1962 1st wings in footprint modelled at main height (mismatch noted)
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=13.5; TOTAL=14.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=4.2,w=1.3,arch=True,storefront=False,win_h=1.5)
band(b,0,1.0,'stone',0.12)
band(b,4.4,4.7,'trim',0.10)
band(b,9.0,9.3,'trim',0.10)
crests(b,FRONT,EAVE,7)
# Independent review (separate agent, did not sculpt): DEMOTED held: footprint 48x48m/1372m2 merges 3st main block with 1962 1st wings, uniform 13.5m extrusion misrepresents wing height; added sandstone balustrade parapet band per N facade photo/Sec7
band(b,12.7,13.5,'trim',0.20)
crests(b,FRONT,EAVE,7)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['3st Second Renaissance Revival red brick,7-bay N facade,rusticated 1st,pilasters 2nd/3rd,arched French windows,sandstone parapet/balustrade,flat roof,1962 1st wings in footprint modelled at main height (mismatch noted)','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD independent review: footprint 48x48m/1372m2 merges 3-story main block with 1962 single-story wings; uniform 13.5m extrusion misrepresents plan/height - rematch/split',mismatch='HELD independent review: footprint 48x48m/1372m2 merges 3-story main block with 1962 single-story wings; uniform 13.5m extrusion misrepresents plan/height - rematch/split',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
