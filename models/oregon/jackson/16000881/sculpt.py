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
 {'gersId':'5473248f-7bbe-4346-a827-ee0629dd9bb2','version':1,
  'outline':[[-122.83974,42.4398668],[-122.8397463,42.4398714],[-122.8397922,42.4398372],[-122.8397701,42.439821],[-122.839809,42.439792],[-122.8397787,42.4397699],[-122.8398538,42.4397138],[-122.8398706,42.439726],[-122.8398997,42.4397041],[-122.8401927,42.4399168],[-122.8402831,42.439849],[-122.8401497,42.4397522],[-122.8401648,42.4397409],[-122.8401016,42.4396951],[-122.840087,42.439706],[-122.8399884,42.4396344],[-122.8400207,42.4396102],[-122.8399815,42.4395817],[-122.8401082,42.4394867],[-122.8404493,42.4397347],[-122.8405475,42.4396612],[-122.8402519,42.4394461],[-122.8402857,42.4394208],[-122.8402251,42.4393766],[-122.8401613,42.4393301],[-122.8401285,42.4393545],[-122.8398385,42.4391425],[-122.8397398,42.439216],[-122.8400714,42.4394585],[-122.8399428,42.4395542],[-122.8399078,42.4395286],[-122.8398728,42.4395547],[-122.8397776,42.4394849],[-122.8397949,42.439472],[-122.8397314,42.4394253],[-122.8397154,42.4394372],[-122.8396463,42.4393864],[-122.8395857,42.4393419],[-122.8394965,42.439408],[-122.8397981,42.4396296],[-122.8397255,42.4396834],[-122.8397056,42.4396688],[-122.8396784,42.439689],[-122.8396697,42.4396954],[-122.83966,42.4396883],[-122.8395787,42.4397489],[-122.83974,42.4398668]]},
]
footprints.use(FOOTPRINTS, name='Camp White Station Hospital Administration Building')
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
