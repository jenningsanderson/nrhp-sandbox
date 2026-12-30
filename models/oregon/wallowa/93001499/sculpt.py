# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys; from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'83ccb336-2463-4f1d-93f2-2da6a44c88a6','version':1,
  'outline':[[-117.2805417,45.4257824],[-117.2805416,45.4256331],[-117.2803013,45.4256332],[-117.2803014,45.4257825],[-117.2805417,45.4257824]]},
]
footprints.use(FOOTPRINTS, name='Gotter Hotel')
from _oregon_helpers import finish,panels,band,T
REF="93001499"; AZ=45
# Text: 1917 Commercial, 3-story+basement, red brick white-brick string courses/
# quoins/dentils, beveled central corner bay w/ lobby entrance, single windows
# above, pedimented parapet flanked white columns, 3 storefront bays each facade,
# concrete band, flat-arch windows 2nd 1/1 3rd 4/1, elaborate parapet, gentle roof.
# Photos: corner hotel, white trim bands, awning S, storefront piers painted white.
# Footprint 18.8x16.5 rect: e1 S, e2 E (corner SE).
b=B(REF,wall=(0.55,0.28,0.20),roof=(0.35,0.32,0.30),trim=(0.92,0.90,0.84),accent=(0.30,0.35,0.32))
b.walls(11.2,mat="wall"); b.flat_roof(11.3)  # iter3 indep: footprint flat roof, was inset slab trench
band(b,3.9,4.25,"trim",0.12); band(b,7.3,7.55,"trim",0.10); band(b,10.55,11.55,"trim",0.16)
for f,h0 in enumerate((4.7,8.0)):
 panels(b,1,7,h0,h0+1.9,w=1.05); panels(b,2,6,h0,h0+1.9,w=1.05)
 panels(b,3,6,h0,h0+1.9,w=1.0); panels(b,0,5,h0,h0+1.9,w=1.0)
panels(b,1,3,0.3,3.5,w=3.4); panels(b,2,3,0.3,3.5,w=3.0)
t=T(b,b.cx,b.cy,0)
# beveled SE corner bay: diagonal panel stack + pediment
import math
cx,cy=10.65,-9.25  # iter3 indep: corner bay pulled flush to chamfer, was protruding/floating
for h0,h1,m in [(0.1,3.5,"door"),(4.7,6.6,"glass"),(8.0,9.9,"glass")]:
 b.box("trim",cx-0.35,cy+0.35,h0-0.1,h1+0.1,1.7,0.35,yaw=math.radians(45))
 b.box(m,cx-0.28,cy+0.28,h0,h1,1.35,0.4,yaw=math.radians(45))
b.box("wall",cx+0.35,cy-0.35,11.2,12.35,2.3,0.45,yaw=math.radians(45))  # iter3: pediment flush/smaller
b.box("trim",cx+0.35,cy-0.35,12.35,12.7,1.6,0.5,yaw=math.radians(45))
t.slab(0,-8.6,17,1.6,3.75,mat="accent")  # Main St awning
# iter3 indep: E awning + white storefront piers both facades (photo 1)
t.slab(10.0,0,1.6,15,3.75,mat="accent")  # T-frame coords
for x in (-9.1,-4.4,0.3,5.0): t.box(x,-8.35,0,3.9,0.55,0.22,mat="trim")
for y in (-8.0,-3.3,1.4,6.1): t.box(9.45,y,0,3.9,0.22,0.55,mat="trim")
finish(b=b,ref=REF,az=AZ,eave=11.2,total=12.7,
 evidence=["Text: 3-story red brick, white string courses/parapet, beveled corner entrance bay w/ pediment, 3 storefront bays/facade, flat-arch windows",
           "Photos viewed: SE corner composition, white bands, awning, painted storefront piers"],
 gaps=["1-story kitchen addition on alley (N) inside footprint, not separate mass"],
 mismatch="Footprint 18.8x16.5m/313m2 vs 60x110ft lot; building depth approx, frontages correct")
