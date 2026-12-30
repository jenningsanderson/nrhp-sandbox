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
 {'gersId':'7b306733-7f6e-4b58-8b99-280f59f00914','version':3,
  'outline':[[-122.6707158,45.5625454],[-122.6709493,45.5625492],[-122.6709513,45.5624888],[-122.6709975,45.5624895],[-122.6710006,45.5623954],[-122.6709549,45.5623947],[-122.6709567,45.5623415],[-122.6708997,45.5623406],[-122.6709014,45.5622899],[-122.6707706,45.5622878],[-122.6707689,45.562338],[-122.6707159,45.5623371],[-122.6707134,45.5624148],[-122.6706244,45.5624134],[-122.6706224,45.5624746],[-122.6707028,45.5624758],[-122.6707021,45.5624972],[-122.6707174,45.5624974],[-122.6707158,45.5625454]]},
]
footprints.use(FOOTPRINTS, name='Wilson--Chambers Mortuary')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='07000263'; AZ=0
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Italian Romanesque brick/terra-cotta low gable ceramic tile semicircular arches blind arcades, N Killingsworth center side-gable projecting arched vestibule, W front gable loggia hip wings, garages S/E in footprint, photo N
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.56, 0.34, 0.28),roof=(0.55, 0.36, 0.28),trim=(0.86, 0.8, 0.7),accent=(0.48, 0.38, 0.3))
EAVE=6.8; TOTAL=8.7; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.3,1.8,3.6,2)
# Independent review (separate agent, did not sculpt): low tile roof lowered (TOTAL 10.3->8.7), projecting arched vestibule added, crests removed per Sec7/N photo
arch_front(b,FRONT,0.5,3.6,0.1,5.2); band(b,5.6,5.9,'trim',0.15)
finish(b,EAVE,TOTAL,['2st Italian Romanesque brick/terra-cotta low gable ceramic tile semicircular arches blind arcades, N Killingsworth center side-gable projecting arched vestibule, W front gable loggia hip wings, garages S/E in footprint, photo N','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=145,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
