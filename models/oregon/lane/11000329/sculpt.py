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
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e588cd1f-01dc-49d7-9cd8-1f61fdee2772','version':2,
  'outline':[[-123.0624851,44.043876],[-123.0623953,44.0438765],[-123.0623964,44.0440024],[-123.0622627,44.0440024],[-123.0622608,44.0439013],[-123.0621101,44.0439028],[-123.0621119,44.0440024],[-123.0621101,44.0440024],[-123.0621101,44.0443627],[-123.062104,44.0443627],[-123.0621039,44.0444658],[-123.062072,44.0444714],[-123.0620415,44.0444948],[-123.0620272,44.0445212],[-123.0620272,44.0445431],[-123.0620435,44.0445636],[-123.0620669,44.0445849],[-123.0621199,44.0445995],[-123.0622116,44.0446142],[-123.0623277,44.0446171],[-123.06245,44.0446039],[-123.0625131,44.0445863],[-123.0625417,44.0445658],[-123.0625559,44.044538],[-123.0625478,44.0445058],[-123.0625172,44.0444769],[-123.0626561,44.0444769],[-123.0626561,44.0444374],[-123.0627091,44.0444374],[-123.0627091,44.0440741],[-123.0627129,44.0440741],[-123.0627115,44.0439209],[-123.0628443,44.0439217],[-123.0628456,44.0438076],[-123.062708,44.0438068],[-123.0627143,44.0435408],[-123.0624931,44.0435381],[-123.0624851,44.043876]]},
]
footprints.use(FOOTPRINTS, name='Williams, Lew, Chevrolet Dealership')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='11000329'; AZ=208
# Williams, Lew, Chevrolet Dealership, Eugene — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1st oval glass display pavilion floor-ceiling windows N/E/W, flying potato-chip roof 7ft overhangs flared ends, concrete plinth 140x50ft, attached to 1949 Coca-Cola/service plant; embedded photos in Text (Photos PDF not digitized) service/steps/interior viewed
b=B(REF,wall=(0.82, 0.82, 0.8),roof=(0.55, 0.6, 0.62),trim=(0.9, 0.9, 0.88),accent=(0.25, 0.3, 0.28))
b.colors['glass']=(0.35, 0.55, 0.62)
EAVE=4.8; TOTAL=6.2; FRONT=17
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 0 L=7.2m floor0
panels(b,1,3,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 1 L=13.9m floor0
panels(b,2,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 2 L=10.7m floor0
panels(b,3,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 3 L=11.2m floor0
panels(b,4,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 4 L=12.1m floor0
panels(b,5,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 5 L=11.0m floor0
panels(b,6,8,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 6 L=39.8m floor0
panels(b,8,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 8 L=11.4m floor0
panels(b,9,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 9 L=2.6m floor0
panels(b,10,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 10 L=3.6m floor0
panels(b,11,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 11 L=3.1m floor0
panels(b,12,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 12 L=2.4m floor0
panels(b,13,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 13 L=2.6m floor0
panels(b,14,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 14 L=3.0m floor0
panels(b,15,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 15 L=4.5m floor0
panels(b,16,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 16 L=7.5m floor0
panels(b,17,8,0.4,4.2,w=2.2,arch=False,door_at=4)  # edge 17 L=9.3m floor0
panels(b,18,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 18 L=9.9m floor0
panels(b,19,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 19 L=5.4m floor0
panels(b,20,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 20 L=3.2m floor0
panels(b,21,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 21 L=3.3m floor0
panels(b,22,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 22 L=3.6m floor0
panels(b,23,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 23 L=4.0m floor0
panels(b,24,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 24 L=11.1m floor0
panels(b,25,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 25 L=4.4m floor0
panels(b,26,1,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 26 L=4.2m floor0
panels(b,27,8,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 27 L=40.2m floor0
panels(b,28,3,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 28 L=16.9m floor0
panels(b,29,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 29 L=10.6m floor0
panels(b,30,3,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 30 L=12.6m floor0
panels(b,31,2,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 31 L=11.0m floor0
panels(b,32,6,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 32 L=29.4m floor0
panels(b,33,4,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 33 L=17.7m floor0
panels(b,34,7,0.4,4.2,w=2.2,arch=False,door_at=None)  # edge 34 L=37.4m floor0
prism(b,8,33,17,4.7,6.3,mat='roof',n=28)
band(b,4.45,4.85,'trim',0.2)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 1st oval glass display pavilion floor-ceiling windows N/E/W, flying potato-chip roof 7ft overhangs flared ends, concrete plinth 140x50ft, attached to 1949 Coca-Cola/service plant; embedded photos in Text (Photos PDF not digitized) service/steps/interior viewed', 'Queue footprint 4381m2 height 5.04006290435791 floors None score 100.0 front edge 17'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 4381m2/65x119m merges oval display pavilion with 1949 bottling/service plant and additions; modelled on footprint, needs rematch to pavilion',mismatch='footprint-merged-pavilion-service-plant',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
