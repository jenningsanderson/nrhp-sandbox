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
 {'gersId':'d47334a5-f15c-454a-96c0-4339153efb48','version':1,
  'outline':[[-123.0880629,44.6358163],[-123.0881963,44.6358026],[-123.0881917,44.63578],[-123.0881794,44.6357812],[-123.0881732,44.6357502],[-123.0881967,44.6357478],[-123.0881784,44.6356577],[-123.0881529,44.6356603],[-123.0881414,44.6356036],[-123.0880202,44.635616],[-123.0880305,44.6356671],[-123.0879796,44.6356723],[-123.0880003,44.6357742],[-123.0880533,44.6357688],[-123.0880629,44.6358163]]},
]
footprints.use(FOOTPRINTS, name='Cumberland Presbyterian Church')
from _t10_helpers import *
from _oregon_finish import finish
REF='100010391'; AZ=0
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# SUBSTITUTE source (NPS Text+Photos not digitized): 1892 Queen Anne cross-gabled wood church,weatherboard/shingles,white,open square NW bell tower 37ft octagonal shingles Gothic belfry,ganged coloured-glass+wheel window N,1917 E addition in footprint
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.2; TOTAL=11.3; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,8.8,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.2,w=1.2,arch=True,storefront=False,win_h=1.5)
tower_corner(b,FRONT,side=-1,size=3.4,h=8.6,roof_h=2.7,octagon=True)
awning_front(b,FRONT,3.6,0.5,1.2)
crests(b,FRONT,EAVE,4)
# Independent review (separate agent, did not sculpt): substitute description only (NPS not digitized): square NW bell tower base, wheel window and cross-gable pediment added; tower to 37ft (TOTAL 11.3 kept)
b.box('wall',b.cx-6,b.cy+6,0,8.6,3.2,3.2)
cone(b,b.cx-6,b.cy+6,2.4,8.6,11.3,'roof',n=8)
prism(b,b.cx,b.cy,0.8,5.4,6.8,'glass',n=12)
pediment_front(b,FRONT,EAVE,8.8,0.45,0.8)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['SUBSTITUTE source (NPS Text+Photos not digitized): 1892 Queen Anne cross-gabled wood church,weatherboard/shingles,white,open square NW bell tower 37ft octagonal shingles Gothic belfry,ganged coloured-glass+wheel window N,1917 E addition in footprint','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'substituteSource','note':'NPS nomination Photos/Text not digitized or embedded; substitute labelled in evidence','url':'https://npgallery.nps.gov/AssetDetail/NRIS/100010391'}],held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
