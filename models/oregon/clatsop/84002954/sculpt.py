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
 {'gersId':'52b9eff4-c7bf-4014-9412-5148630d6212','version':2,
  'outline':[[-123.8326433,46.1879871],[-123.8323121,46.1879815],[-123.832303,46.1882845],[-123.832632,46.18829],[-123.8326433,46.1879871]]},
]
footprints.use(FOOTPRINTS, name='Clatsop County Courthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='84002954'; AZ=0
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 3st Tenino stone/pressed brick courthouse 120x94ft,roofline ~60ft,terra-cotta trim,raised ground floor wide stairs N/S,shallow dome removed 1949 (not modelled),photo aerial/front
b=B(REF,wall=(0.72, 0.68, 0.6),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=16.5; TOTAL=18.3; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.8,w=1.3,arch=True,storefront=False,win_h=2.6)
columns_front(b,FRONT,6,11.0,1.8,0.55)
pediment_front(b,FRONT,13.5,16.8,0.6,1.2)
band(b,0,2.0,'stone',0.14)
crests(b,FRONT,EAVE,8)
# Independent review (separate agent, did not sculpt): wide entrance stairs/portico and terra-cotta cornice band added per aerial/front photos/Sec7 (roofline 60ft, dome removed 1949 not modelled)
columns_front(b,FRONT,6,12.0,2.2,0.6)
band(b,15.6,16.5,'trim',0.22)
band(b,0,2.2,'stone',0.20)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['3st Tenino stone/pressed brick courthouse 120x94ft,roofline ~60ft,terra-cotta trim,raised ground floor wide stairs N/S,shallow dome removed 1949 (not modelled),photo aerial/front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
