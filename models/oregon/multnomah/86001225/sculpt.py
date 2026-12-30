#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86001225 Fruit and Flower Mission, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2.5st H-plan 65x81ft brick Fruit&Flower Mission, slate hips shed dormers, 31ft ridge, quoins/belt/cornice, sun porches; photo east/north.
# Footprint-rooted on Overture GERS 1b8ce50a-3c67-49f7-a33a-f316924dfc69 (queue area 1266 m2, height 7.493982791900635, floors 3, score 78.6).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'1b8ce50a-3c67-49f7-a33a-f316924dfc69','version':3,
  'outline':[[-122.6879512,45.5145706],[-122.6880145,45.5145881],[-122.6879948,45.5146231],[-122.6880831,45.5146475],[-122.6880885,45.5146377],[-122.6882454,45.5146811],[-122.688233,45.5147031],[-122.6883216,45.5147276],[-122.688365,45.5146505],[-122.6883377,45.514643],[-122.6883941,45.5145429],[-122.6883232,45.5145233],[-122.6883329,45.5145061],[-122.6882808,45.5144917],[-122.6882694,45.514512],[-122.6882125,45.5144962],[-122.6882228,45.514478],[-122.6881722,45.514464],[-122.6881607,45.5144844],[-122.6880848,45.5144634],[-122.6880214,45.5144459],[-122.6880418,45.5144097],[-122.6880673,45.5143646],[-122.6879798,45.5143403],[-122.6880335,45.5142449],[-122.6880071,45.5142376],[-122.6878863,45.5142042],[-122.6878224,45.5141865],[-122.6877965,45.5142324],[-122.6879813,45.5142835],[-122.6879354,45.5143649],[-122.6879612,45.514372],[-122.6879537,45.5143854],[-122.6879513,45.5143897],[-122.6879302,45.5143839],[-122.6879193,45.5144033],[-122.6878116,45.5143735],[-122.6878175,45.5143629],[-122.68781,45.5143609],[-122.6878196,45.5143438],[-122.6877551,45.514326],[-122.687745,45.514344],[-122.687737,45.5143418],[-122.6876438,45.5145072],[-122.6877291,45.5145309],[-122.6877389,45.5145136],[-122.6878658,45.5145487],[-122.6878575,45.5145636],[-122.6878692,45.5145669],[-122.6878582,45.5145863],[-122.6879232,45.5146043],[-122.6879339,45.5145852],[-122.6879417,45.5145874],[-122.6879512,45.5145706]]},
]
footprints.use(FOOTPRINTS, name='Fruit and Flower Mission')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='86001225'; AZ=0; EAVE=7.0; TOTAL=9.5; FLOORS=3
b=B(REF,wall=(0.62, 0.44, 0.36),roof=(0.34, 0.36, 0.38),trim=(0.85, 0.8, 0.7),accent=(0.35, 0.3, 0.26))
FRONT=front_edge(b,AZ)
# longest edge facing within 60deg of AZ (segmented facade fix)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]
b.walls(EAVE)
band(b,0,0.45,'stone',0.1)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.3,w=1.1,arch=False,storefront=False,win_h=1.7)
columns_front(b,FRONT,4,3.6,1.7,0.35)
dormers_front(b,FRONT,4,EAVE,TOTAL)
band(b,3.4,3.75,'trim',0.13)
chimneys(b,2,TOTAL)
# independent review fix: held confirmed (1266m2 merged H-block/yards); cornice band added to held model
band(b,EAVE-0.6,EAVE-0.1,'trim',0.2)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2.5st H-plan 65x81ft brick Fruit&Flower Mission, slate hips shed dormers, 31ft ridge, quoins/belt/cornice, sun porches; photo east/north',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD footprint 1266m2/58x60m merges H block (~490m2) with play yards, play shed and additions; needs rematch/split',mismatch='footprint-merged-yards-shed',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.493982791900635')
