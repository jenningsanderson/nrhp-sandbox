# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1d1d6bcc-d15d-4990-a2d6-6a85288b209a','version':1,
  'outline':[[-122.6821015,45.5178146],[-122.6817303,45.5177155],[-122.6816178,45.5179225],[-122.6815918,45.5179702],[-122.6816545,45.517987],[-122.6817525,45.5180133],[-122.6818099,45.5180287],[-122.681908,45.518055],[-122.681963,45.5180693],[-122.6821015,45.5178146]]},
]
footprints.use(FOOTPRINTS, name='Arlington Club')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_helpers import panels  # ts-capable variant

REF="10000599"; AZ=18  # render2: south primary foreshortened at az45
# Text read; Photos .bad -> substitute web labelled. 1910 Classical/Georgian
# Revival, 4-story+basement, dark red brick Flemish bond, white terra-cotta
# trim, S primary 100ft 5 bays, water-table 1st floor + Greek-fret belt,
# Ionic-column entry centre, tripartite outer bays low, 5 single + 4 half
# windows upper, dentil cornice + brick parapet w/ terra-cotta balustrades,
# flat asphalt roof, central light well/U from 3rd floor. Overture h20.6.
b=B(REF, wall=(0.47,0.23,0.19), roof=(0.30,0.29,0.28), trim=(0.90,0.87,0.80), accent=(0.35,0.18,0.15))
b.colors["stone"]=(0.55,0.42,0.36); b.colors["door"]=(0.30,0.20,0.13)
b.walls(3.9,mat="stone")                     # banded water-table first floor
b.walls(18.4,3.85,mat="wall")
band(b,3.9,4.35,"trim",0.18)                 # terra-cotta belt course
band(b,17.9,18.55,"trim",0.30)               # dentil cornice
band(b,18.55,19.05,"wall",0.12)              # brick parapet (render2: tall parapet read hollow)
band(b,19.05,19.3,"trim",0.20)               # terra-cotta coping/balustrade read
# render1: flat_roof fan + light-well box rendered as red star/hollow top;
# solid rotated roof slab instead, light well as dark inset panel on slab
# independent review: render2 light-well read as red pyramid on hollow parapet;
# text: flat asphalt roof, central light well from 3rd floor. Inset flat roof
# below parapet coping + flat dark light-well inset with terra-cotta frame.
b.box("roof",-1.8,-5.0,18.35,18.62,29.5,27.5,yaw=math.radians(-21))
b.box("trim",-1.8,-5.0,18.62,18.70,13.6,11.6,yaw=math.radians(-21))
b.box("accent",-1.8,-5.0,18.70,18.76,12.8,10.8,yaw=math.radians(-21))
# south primary e0: 5 bays, door centre, tall low rows, upper single+half
panels(b,0,5,0.9,3.5,w=1.7,doors=(2,))
panels(b,0,5,5.2,8.4,w=1.6)
panels(b,0,5,10.2,12.9,w=1.35); panels(b,0,4,10.6,12.2,w=0.75,ts=[0.25,0.42,0.58,0.75])
panels(b,0,5,14.2,16.9,w=1.35); panels(b,0,4,14.6,16.2,w=0.75,ts=[0.25,0.42,0.58,0.75])
# east e1+e2 / west e8 secondary facades
for idx,cnt in [(1,5),(8,6)]:
    panels(b,idx,cnt,0.9,3.5,w=1.5)
    panels(b,idx,cnt,5.2,8.4,w=1.5)
    panels(b,idx,cnt,10.2,12.9,w=1.25)
    panels(b,idx,cnt,14.2,16.9,w=1.25)
for idx in (3,4,5,6,7):                     # north, utilitarian
    panels(b,idx,2,5.2,8.0,w=1.1); panels(b,idx,2,11.0,13.5,w=1.1)
# Ionic entry: columns + entablature at south centre, granite steps
a,c=b.edges()[0]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
yaw=math.atan2(c[1]-a[1],c[0]-a[0]); d=(math.cos(yaw),math.sin(yaw))
for s in (-2.2,2.2):
    b.box("trim",mx+d[0]*s+n[0]*0.9,my+d[1]*s+n[1]*0.9,0,4.3,0.5,0.5,yaw=yaw)
b.box("trim",mx+n[0]*0.9,my+n[1]*0.9,4.3,4.85,6.2,1.6,yaw=yaw)
b.box("stone",mx+n[0]*1.2,my+n[1]*1.2,0,0.35,5.0,2.2,yaw=yaw)
finish(b,18.55,19.3,
 ["Text: 4-story red-brick/white terra-cotta Classical Revival, S 5 bays, water-table+belt course, Ionic entry, upper 5 single+4 half windows, dentil cornice, parapet balustrades, flat roof, light well",
  "SUBSTITUTE (Photos .bad/not digitized): web summaries confirm 4-story brick+terra-cotta Georgian/Classical, flat roof; palette from text"],
 ["Light well shown as roof recess only; balustrade as coping band; total below Overture 20.6 (parapet est.)",
  "Render1->2 + independent-review render3 recorded in README.md"],
 materials=[{"kind":"nominationText","url":record(REF)["nominationTextUrl"],"cache":f"conflation/oregon/cache/{REF}-Text.pdf"},
  {"kind":"nominationPhotos","url":record(REF)["nominationPhotosUrl"],"cache":f"conflation/oregon/cache/{REF}-Photos.pdf.bad","note":"not digitized (.bad)"},
  {"kind":"substituteWeb","url":"https://en.wikipedia.org/wiki/National_Register_of_Historic_Places_listings_in_South_and_Southwest_Portland,_Oregon","note":"SUBSTITUTE for non-digitized photos"}],
 az=AZ,height_note="Overture heightM 20.6/floors4; eave 18.55, parapet 19.75 estimated")
