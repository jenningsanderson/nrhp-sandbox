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
 {'gersId':'74d9fc80-1d52-4b6a-a6ca-c9e23857c697','version':3,
  'outline':[[-122.6809517,45.5158086],[-122.6809625,45.5158021],[-122.6809727,45.5158048],[-122.6810241,45.5157101],[-122.6808793,45.5156716],[-122.680902,45.5156296],[-122.6810468,45.5156681],[-122.6810751,45.5156159],[-122.6811009,45.5155683],[-122.6807975,45.5154876],[-122.680784,45.5154718],[-122.6807549,45.5154641],[-122.6807293,45.5154722],[-122.6806871,45.5155553],[-122.6806977,45.5155755],[-122.6807194,45.5155813],[-122.680737,45.5155737],[-122.6807666,45.5155816],[-122.6807961,45.5155894],[-122.6808004,45.5156016],[-122.6808256,45.5156082],[-122.6808144,45.515629],[-122.6808031,45.5156497],[-122.6807758,45.5156424],[-122.6807567,45.5156488],[-122.6807298,45.5156417],[-122.6807029,45.5156345],[-122.680701,45.515623],[-122.6806712,45.5156151],[-122.6806513,45.5156169],[-122.6806018,45.5157084],[-122.6806088,45.5157197],[-122.6806336,45.5157262],[-122.6806508,45.5157199],[-122.6807104,45.5157358],[-122.6807151,45.515745],[-122.680734,45.51575],[-122.6807485,45.5157455],[-122.6808418,45.5157703],[-122.6808457,45.5157803],[-122.6808661,45.5157858],[-122.6808808,45.5157804],[-122.680928,45.5157929],[-122.6809316,45.5158032],[-122.6809517,45.5158086]]},
]
footprints.use(FOOTPRINTS, name='Ambassador Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='79003738'; AZ=99
# Ambassador Apartments, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 9st H-plan Columbian brick/Boise sandstone Period/Jacobethan, east recess entry bay projections ground-to-roof crenelated parapet balustrade, north/south bays from 3rd belt course, quoining escutcheons broken-pediment 3rd unit; photos east recess entry + east facade
b=B(REF,wall=(0.58, 0.4, 0.34),roof=(0.38, 0.36, 0.34),trim=(0.86, 0.8, 0.7),accent=(0.25, 0.3, 0.28))
EAVE=27.9; TOTAL=29.5; FRONT=29
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,2,4,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 2 L=11.2m floor0
panels(b,2,4,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 2 L=11.2m floor1
panels(b,2,4,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 2 L=11.2m floor2
panels(b,2,4,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 2 L=11.2m floor3
panels(b,2,4,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 2 L=11.2m floor4
panels(b,2,4,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 2 L=11.2m floor5
panels(b,2,4,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 2 L=11.2m floor6
panels(b,2,4,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 2 L=11.2m floor7
panels(b,3,4,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 3 L=12.1m floor0
panels(b,3,4,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 3 L=12.1m floor1
panels(b,3,4,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 3 L=12.1m floor2
panels(b,3,4,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 3 L=12.1m floor3
panels(b,3,4,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 3 L=12.1m floor4
panels(b,3,4,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 3 L=12.1m floor5
panels(b,3,4,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 3 L=12.1m floor6
panels(b,3,4,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 3 L=12.1m floor7
panels(b,4,2,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 4 L=5.0m floor0
panels(b,4,2,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 4 L=5.0m floor1
panels(b,4,2,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 4 L=5.0m floor2
panels(b,4,2,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 4 L=5.0m floor3
panels(b,4,2,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 4 L=5.0m floor4
panels(b,4,2,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 4 L=5.0m floor5
panels(b,4,2,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 4 L=5.0m floor6
panels(b,4,2,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 4 L=5.0m floor7
panels(b,5,4,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 5 L=12.1m floor0
panels(b,5,4,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 5 L=12.1m floor1
panels(b,5,4,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 5 L=12.1m floor2
panels(b,5,4,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 5 L=12.1m floor3
panels(b,5,4,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 5 L=12.1m floor4
panels(b,5,4,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 5 L=12.1m floor5
panels(b,5,4,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 5 L=12.1m floor6
panels(b,5,4,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 5 L=12.1m floor7
panels(b,6,2,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 6 L=6.2m floor0
panels(b,6,2,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 6 L=6.2m floor1
panels(b,6,2,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 6 L=6.2m floor2
panels(b,6,2,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 6 L=6.2m floor3
panels(b,6,2,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 6 L=6.2m floor4
panels(b,6,2,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 6 L=6.2m floor5
panels(b,6,2,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 6 L=6.2m floor6
panels(b,6,2,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 6 L=6.2m floor7
panels(b,7,2,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 7 L=5.6m floor0
panels(b,7,2,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 7 L=5.6m floor1
panels(b,7,2,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 7 L=5.6m floor2
panels(b,7,2,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 7 L=5.6m floor3
panels(b,7,2,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 7 L=5.6m floor4
panels(b,7,2,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 7 L=5.6m floor5
panels(b,7,2,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 7 L=5.6m floor6
panels(b,7,2,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 7 L=5.6m floor7
panels(b,8,9,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 8 L=25.3m floor0
panels(b,8,9,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 8 L=25.3m floor1
panels(b,8,9,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 8 L=25.3m floor2
panels(b,8,9,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 8 L=25.3m floor3
panels(b,8,9,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 8 L=25.3m floor4
panels(b,8,9,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 8 L=25.3m floor5
panels(b,8,9,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 8 L=25.3m floor6
panels(b,8,9,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 8 L=25.3m floor7
panels(b,10,1,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 10 L=2.4m floor0
panels(b,10,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 10 L=2.4m floor1
panels(b,10,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 10 L=2.4m floor2
panels(b,10,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 10 L=2.4m floor3
panels(b,10,1,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 10 L=2.4m floor4
panels(b,10,1,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 10 L=2.4m floor5
panels(b,10,1,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 10 L=2.4m floor6
panels(b,10,1,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 10 L=2.4m floor7
panels(b,12,3,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 12 L=9.8m floor0
panels(b,12,3,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 12 L=9.8m floor1
panels(b,12,3,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 12 L=9.8m floor2
panels(b,12,3,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 12 L=9.8m floor3
panels(b,12,3,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 12 L=9.8m floor4
panels(b,12,3,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 12 L=9.8m floor5
panels(b,12,3,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 12 L=9.8m floor6
panels(b,12,3,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 12 L=9.8m floor7
panels(b,16,1,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 16 L=2.5m floor0
panels(b,16,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 16 L=2.5m floor1
panels(b,16,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 16 L=2.5m floor2
panels(b,16,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 16 L=2.5m floor3
panels(b,16,1,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 16 L=2.5m floor4
panels(b,16,1,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 16 L=2.5m floor5
panels(b,16,1,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 16 L=2.5m floor6
panels(b,16,1,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 16 L=2.5m floor7
panels(b,17,1,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 17 L=2.5m floor0
panels(b,17,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor1
panels(b,17,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor2
panels(b,17,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor3
panels(b,17,1,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor4
panels(b,17,1,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor5
panels(b,17,1,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor6
panels(b,17,1,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor7
panels(b,20,1,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 20 L=2.5m floor0
panels(b,20,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 20 L=2.5m floor1
panels(b,20,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 20 L=2.5m floor2
panels(b,20,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 20 L=2.5m floor3
panels(b,20,1,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 20 L=2.5m floor4
panels(b,20,1,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 20 L=2.5m floor5
panels(b,20,1,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 20 L=2.5m floor6
panels(b,20,1,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 20 L=2.5m floor7
panels(b,21,1,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 21 L=2.5m floor0
panels(b,21,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 21 L=2.5m floor1
panels(b,21,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 21 L=2.5m floor2
panels(b,21,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 21 L=2.5m floor3
panels(b,21,1,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 21 L=2.5m floor4
panels(b,21,1,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 21 L=2.5m floor5
panels(b,21,1,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 21 L=2.5m floor6
panels(b,21,1,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 21 L=2.5m floor7
panels(b,27,1,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 27 L=2.5m floor0
panels(b,27,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor1
panels(b,27,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor2
panels(b,27,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor3
panels(b,27,1,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor4
panels(b,27,1,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor5
panels(b,27,1,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor6
panels(b,27,1,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor7
panels(b,29,4,0.8,3.4,w=1.1,arch=False,door_at=2)  # edge 29 L=10.8m floor0
panels(b,29,4,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 29 L=10.8m floor1
panels(b,29,4,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 29 L=10.8m floor2
panels(b,29,4,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 29 L=10.8m floor3
panels(b,29,4,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 29 L=10.8m floor4
panels(b,29,4,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 29 L=10.8m floor5
panels(b,29,4,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 29 L=10.8m floor6
panels(b,29,4,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 29 L=10.8m floor7
panels(b,33,2,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 33 L=5.0m floor0
panels(b,33,2,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 33 L=5.0m floor1
panels(b,33,2,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 33 L=5.0m floor2
panels(b,33,2,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 33 L=5.0m floor3
panels(b,33,2,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 33 L=5.0m floor4
panels(b,33,2,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 33 L=5.0m floor5
panels(b,33,2,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 33 L=5.0m floor6
panels(b,33,2,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 33 L=5.0m floor7
panels(b,37,3,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 37 L=7.8m floor0
panels(b,37,3,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 37 L=7.8m floor1
panels(b,37,3,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 37 L=7.8m floor2
panels(b,37,3,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 37 L=7.8m floor3
panels(b,37,3,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 37 L=7.8m floor4
panels(b,37,3,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 37 L=7.8m floor5
panels(b,37,3,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 37 L=7.8m floor6
panels(b,37,3,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 37 L=7.8m floor7
panels(b,41,1,0.8,3.4,w=1.1,arch=False,door_at=None)  # edge 41 L=3.9m floor0
panels(b,41,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 41 L=3.9m floor1
panels(b,41,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 41 L=3.9m floor2
panels(b,41,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 41 L=3.9m floor3
panels(b,41,1,14.8,17.2,w=1.05,arch=False,door_at=None)  # edge 41 L=3.9m floor4
panels(b,41,1,18.2,20.6,w=1.05,arch=False,door_at=None)  # edge 41 L=3.9m floor5
panels(b,41,1,21.6,24.0,w=1.05,arch=False,door_at=None)  # edge 41 L=3.9m floor6
panels(b,41,1,25.0,27.2,w=1.05,arch=False,door_at=None)  # edge 41 L=3.9m floor7
band(b,7.5,7.95,'trim',0.2); band(b,24.5,24.95,'trim',0.2); band(b,27.5,28.5,'trim',0.34)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 9st H-plan Columbian brick/Boise sandstone Period/Jacobethan, east recess entry bay projections ground-to-roof crenelated parapet balustrade, north/south bays from 3rd belt course, quoining escutcheons broken-pediment 3rd unit; photos east recess entry + east facade', 'Queue footprint 748m2 height 27.9 floors 8 score 97.7 front edge 29'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
