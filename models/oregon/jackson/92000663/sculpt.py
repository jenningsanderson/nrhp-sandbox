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
 {'gersId':'7ec41e0d-5c73-4600-a7be-c3bb411cfdab','version':1,
  'outline':[[-122.715665,42.1970143],[-122.7156742,42.1971428],[-122.7160464,42.197126],[-122.7160359,42.196998],[-122.7158919,42.197005],[-122.715665,42.1970143]]},
]
footprints.use(FOOTPRINTS, name='Ashland Masonic Lodge Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_helpers import panels  # ts-capable variant

REF="92000663"; AZ=60
# Text+photos read/viewed: 1879/1909/1928, 45x98ft, 3-story front (E) block
# stuccoed brick Georgian facade 7 bays 2nd/3rd, outer fanlights, pilasters
# Corinthian, entablature, storefront plate glass/glass-brick + flagstone
# base + awning (photo), flat roof front; 2-story rear concrete annex
# hip+flat roof, 1-story W addition, unpainted brick rear w/ fire escape.
b=B(REF, wall=(0.82,0.76,0.65), roof=(0.34,0.32,0.30), trim=(0.90,0.85,0.74), accent=(0.62,0.52,0.42))
b.colors["accent"]=(0.44,0.40,0.36)  # render2: flat roof too pale/sloped read
b.colors["brick"]=(0.60,0.42,0.34); b.colors["stone"]=(0.55,0.50,0.44)
b.walls(7.6,mat="wall")                      # footprint-rooted 2-story body
band(b,0,0.9,"stone",0.10)                   # flagstone base
# 3rd story over front (east ~54ft) portion only
b.box("wall",5.2,2.6,7.6,11.0,16.8,14.3,yaw=-0.05)
b.box("trim",5.2,2.6,10.75,11.25,17.2,14.7,yaw=-0.05)   # entablature/cornice
b.box("accent",5.2,2.6,11.25,11.38,15.0,12.5,yaw=-0.05)  # inset flat front roof
# independent review: photo/text flat roof behind plain parapet + entablature;
# render2 roof plane read as a huge pitched roof and corner pilaster floated.
# Parapet rim (4 thin walls) so flat roof sits behind it.
for _cx,_cy,_sx,_sy in [(5.2,9.55,16.8,0.35),(5.2,-4.35,16.8,0.35),(13.45,2.6,0.35,14.3),(-3.05,2.6,0.35,14.3)]:
    b.box("wall",_cx,_cy,11.25,11.72,_sx,_sy,yaw=-0.05)
hip_prism(b,-10.2,1.4,14.5,13.8,7.6,8.25,over=0.3)  # render1: rear hip merged w/ front roof       # rear hip+flat annex roof
b.box("brick",-16.2,1.4,0,3.2,2.2,9.0)       # 1-story west addition read
# east facade e0: 7 bays, pilasters, fanlight outer bays, storefront
panels(b,0,7,4.3,6.9,w=0.95)
panels(b,0,7,8.1,10.35,w=0.95,arch=False)
panels(b,0,2,8.1,10.5,w=0.8,arch=True,ts=[0.08,0.92])
panels(b,0,5,0.95,3.3,w=1.7,doors=(4,))      # plate-glass storefront + entry
a,c=b.edges()[0]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0]); d=(math.cos(yaw),math.sin(yaw))
for k in range(8):
    t=0.04+0.92*k/7; x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
    b.box("trim",x+n[0]*0.12,y+n[1]*0.12,3.7,10.75,0.42,0.24,yaw=yaw)  # pilasters
b.porch(0,width_frac=0.92,h=3.55,depth=1.15) # storefront awning (photo)
# rear west + party-wall sides: sparse windows, fire-escape read
panels(b,2,3,4.6,6.8,w=1.0); panels(b,2,2,1.2,2.8,w=0.9,doors=(0,))
panels(b,1,4,4.8,6.8,w=1.0); panels(b,4,4,4.8,6.8,w=1.0)
for i in range(5):
    b.box("accent",-17.6,-2.5+i*1.6,2.0+i*1.05,2.18+i*1.05,1.4,1.7)  # fire escape steps
finish(b,11.0,11.72,
 ["Text+photos: stucco Georgian E facade 7 bays, pilasters/entablature, outer fanlights, storefront+flagstone+awning, 3-story front/2-story rear hip-flat, W addition, brick rear"],
 ["3rd-story front extent (54ft) approximated within rectangular footprint; party-wall sides modelled with sparse windows though joined to neighbours; no Overture height (est. 11.45)",
  "Render1->2 + independent-review render3 recorded in README.md"],
 az=AZ,height_note="No Overture height; 3-story front eave 11.0 estimated, rear 7.6 (18ft lodge room)")
