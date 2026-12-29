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
REF='16000881'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 2st Colonial Revival brick admin building 52x140ft compressed U,gabled wings,1st gabled entry porch paired Doric columns W; Photos PDF not digitized, photos embedded in Text PDF viewed (substitute labelled)
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.30, 0.42, 0.34),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=7.6; TOTAL=10.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,10.6,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.8,w=1.2,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,4.6,1.8,0.3)
pediment_front(b,FRONT,4.6,6.4,0.3,1.6)
# Independent review (separate agent, did not sculpt): held confirmed (admin+connected hospital wings merged vs 52x140ft U); substitute embedded photos: green roof colour and paired-column entry porch strengthened
columns_front(b,FRONT,4,5.0,2.0,0.34)
pediment_front(b,FRONT,5.0,6.9,0.34,1.8)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['2st Colonial Revival brick admin building 52x140ft compressed U,gabled wings,1st gabled entry porch paired Doric columns W; Photos PDF not digitized, photos embedded in Text PDF viewed (substitute labelled)','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'substituteSource','note':'NPS nomination Photos/Text not digitized or embedded; substitute labelled in evidence','url':'https://npgallery.nps.gov/AssetDetail/NRIS/16000881'}],held=True,held_reason='HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways vs 52x140ft U; single volume misrepresents complex',mismatch='HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways vs 52x140ft U; single volume misrepresents complex',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
