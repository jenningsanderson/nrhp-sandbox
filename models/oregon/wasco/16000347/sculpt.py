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
REF='16000347'; AZ=225
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st+daylight basement Classical Revival concrete/stucco school,SW 3-bay front,full-height portico entry,pilasters,peaked parapet medallions,ashlar water table; Photos PDF not digitized, photos embedded in Text PDF viewed (substitute labelled)
b=B(REF,wall=(0.62, 0.68, 0.55),roof=(0.62, 0.62, 0.6),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.6; TOTAL=6.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,1,EAVE,spacing=3.8,w=1.5,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,5.2,1.7,0.34)
pediment_front(b,FRONT,EAVE,7.4,0.36,1.4)
crests(b,FRONT,EAVE,5)
band(b,0,1.1,'stone',0.12)
# Independent review (separate agent, did not sculpt): substitute embedded photos: greenish stucco, tall window band, full-height portico and peaked parapet strengthened per Text-photo/Sec7
panels(b,FRONT,8,0.8,4.4,w=1.4,arch=True)
columns_front(b,FRONT,4,5.6,2.0,0.38)
pediment_front(b,FRONT,EAVE,7.6,0.42,1.7)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st+daylight basement Classical Revival concrete/stucco school,SW 3-bay front,full-height portico entry,pilasters,peaked parapet medallions,ashlar water table; Photos PDF not digitized, photos embedded in Text PDF viewed (substitute labelled)','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 225'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'substituteSource','note':'NPS nomination Photos/Text not digitized or embedded; substitute labelled in evidence','url':'https://npgallery.nps.gov/AssetDetail/NRIS/16000347'}],held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
