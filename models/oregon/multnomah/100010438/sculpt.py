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
 {'gersId':'3d1f4ee5-30d9-43f5-aab7-5e5d3768c198','version':1,
  'outline':[[-122.6797409,45.5202334],[-122.6796292,45.5202039],[-122.6793756,45.5201371],[-122.6792393,45.5203911],[-122.6796046,45.5204873],[-122.6797409,45.5202334]]},
]
footprints.use(FOOTPRINTS, name='Alderway Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="100010438"; AZ=35
# SUBSTITUTE (nomination .bad/not digitized in cache): web sources labelled in
# metadata. Melvin Mark + Portland decision: 1911 Pantages, 1928 Clausen&Clausen
# Chicago School remodel, 4 storeys+penthouse+basement, yellow/tan brick,
# terra cotta, dark green accents, large grid windows, base/midsection/cap,
# ornamental peaks, Romanesque top-storey detail, ground retail Broadway/Alder.
b=B(REF, wall=(0.80,0.68,0.48), roof=(0.40,0.38,0.35), trim=(0.72,0.60,0.42), accent=(0.16,0.30,0.24))
b.walls(15.2,mat="wall")
band(b,4.4,4.85,"accent",0.12)      # base cap dark green
band(b,12.2,12.7,"trim",0.14)       # cap band
band(b,14.55,15.2,"accent",0.16)    # Romanesque top band / cornice
band(b,15.2,15.55,"trim",0.10)
# INDEP REVIEW FIX: render2 roof was open (interior walls visible) and the
# penthouse was a misaligned tan prism. Close flat roof; penthouse aligned
# to Broadway edge, set back NW, ~2,600sf per substitute source, glazed S/E.
b.flat_roof(15.2,mat="roof",overhang=0.02)
_a,_c=b.edges()[2]; _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
px,py=b.cx-0.5,b.cy+0.5
b.box("trim",px,py,15.2,16.8,14.0,12.0,yaw=_yaw)
b.box("roof",px,py,16.7,17.0,14.5,12.5,yaw=_yaw)
for k in range(4):  # penthouse glazing, offsets rotated into penthouse frame
    for dx,dy,sx,sy in [(-4.5+k*3.0,-6.1,1.9,0.14),(7.1,-3.5+k*2.6,0.14,1.7)]:
        b.box("glass",px+dx*math.cos(_yaw)-dy*math.sin(_yaw),
              py+dx*math.sin(_yaw)+dy*math.cos(_yaw),15.6,16.5,sx,sy,yaw=_yaw)
# grid windows: street edges 1 (Alder) 2 (Broadway), plainer other edges
for idx,n in [(1,5),(2,7),(3,6),(4,6),(0,2)]:
    panels(b,idx,n,0.3,4.1,w=2.0)                    # storefronts
    for fl in range(3):
        h0=5.5+fl*2.55
        panels(b,idx,n,h0,h0+1.85,w=1.75)
    panels(b,idx,n,13.0,14.35,w=1.15,arch=True)       # top arcade
# ornamental peaks on parapet street corners/centres
for idx in (1,2):
    a,c=b.edges()[idx]; nn,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in (0.08,0.5,0.92):
        x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
        cone(b,x,y,0.85,15.0,16.1,mat="trim",n=4,phase=yaw+math.pi/4)  # terra-cotta peaks, not green
# lobby entry Broadway centre
a,c=b.edges()[2]; nn,L=b.outward(a,c)
b.box("door",(a[0]+c[0])/2+nn[0]*0.12,(a[1]+c[1])/2+nn[1]*0.12,0,3.9,2.4,0.16,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
mats=[{"kind":"substituteWeb","note":"nomination Text/Photos .bad in cache (not digitized); substitute labelled",
 "urls":["https://www.melvinmarkcompanies.com/alderway","http://efiles.portlandoregon.gov/record/16220664/file/document/"]},
 {"kind":"nominationText","url":record(REF)["nominationTextUrl"],"cache":f"conflation/oregon/cache/{REF}-Text.pdf.bad"},
 {"kind":"nrhpAsset","url":record(REF)["nrhpUrl"]}]
finish(b,15.2,17.0,
 ["SUBSTITUTE web: 4st+penthouse Chicago School, yellow/tan brick terra-cotta dark-green accents, grid windows, base/mid/cap, ornamental peaks, Romanesque top storey, ground retail (Melvin Mark; Portland LU decision)",
  "Queue: floors4 height16.8 footprint 30x30m corner Broadway/Alder"],
 ["Nomination PDFs .bad/not digitized - NO nomination text/photos read; bay counts/peaks/penthouse placement inferred from substitute descriptions, needs nomination review when digitized",
  "Render iteration in REVIEW"],
 materials=mats,az=AZ,height_note="Overture height16.8 adopted penthouse top approx; eave15.2")
