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
 {'gersId':'36a7cf7f-1f31-450b-9022-6f8531127017','version':1,
  'outline':[[-122.6815593,45.5176643],[-122.6811903,45.5175662],[-122.681051,45.5178234],[-122.681229,45.5178708],[-122.6813234,45.5178959],[-122.6814199,45.5179216],[-122.6815593,45.5176643]]},
]
footprints.use(FOOTPRINTS, name='Heathman Hotel')
from _oregon_helpers import finish,panels,band,T
REF="14000879"; AZ=290
# Text: 11-story, U plan from 3rd (N lightwell), S facade Salmon 9 bays, W Park
# similar paired windows, tapestry brick deep red-black, terra-cotta/GFRC 2-story
# base cream, belt above 3rd, sheet-metal belt above 9th, 2-story capital
# decorative header-bond panels, sheet-metal cornice, central entries S/W,
# storefronts+awnings. Photos: cream base, dark red shaft, white belts/cornice.
# Footprint ~30.5x30.5 rotated: e0 S, e5 W, e1 E party, e2-4 N lightwell step.
# Height 36.9.
b=B(REF,wall=(0.45,0.22,0.18),roof=(0.30,0.28,0.27),trim=(0.90,0.86,0.78),accent=(0.18,0.18,0.20))
b.colors["base"]=(0.88,0.84,0.75)
b.walls(7.6,mat="base"); b.walls(36.2,7.6,mat="wall"); b.flat_roof(36.2)  # iter3 indep: footprint flat roof, was offset slab sticking NW
band(b,7.35,7.95,"trim",0.18); band(b,29.9,30.35,"trim",0.14); band(b,35.7,36.55,"trim",0.26)
for f in range(9):                     # floors 3-11
 h0=8.6+f*3.05
 panels(b,0,18,h0,h0+1.8,w=0.62)       # iter3: S 9 bays paired windows (photo)
 panels(b,5,16,h0,h0+1.8,w=0.62)       # iter3: W paired bays
 panels(b,1,6,h0,h0+1.8,w=0.9)         # E party/lightwell
panels(b,0,9,4.6,6.9,w=1.1); panels(b,5,8,4.6,6.9,w=1.1)   # 2nd casements base
panels(b,0,5,0.3,3.9,w=3.4,doors={2}); panels(b,5,5,0.3,3.9,w=3.4,doors={2})
# iter3 indep: dark storefront awnings S/W + capital panels floors 10-11 (photo)
import math as _m
for e in (0,5):
 a,c=b.edges()[e]; n,L=b.outward(a,c); yaw=_m.atan2(c[1]-a[1],c[0]-a[0])
 for k in range(5):
  tt=(k+1)/6; x=a[0]+(c[0]-a[0])*tt+n[0]*0.85; y=a[1]+(c[1]-a[1])*tt+n[1]*0.85
  b.box("accent",x,y,3.95,4.18,L/6-0.5,1.7,yaw=yaw)
 panels(b,e,9 if e==0 else 8,31.75,32.75,w=2.2,mat="trim")  # capital panels between floors 10/11
finish(b=b,ref=REF,az=AZ,eave=36.2,total=36.9,
 evidence=["Text: 11-story tapestry brick, 9-bay S, paired W, cream terra-cotta 2-story base, belts above 3rd/9th, capital panels, cornice, central entries, N lightwell U-plan",
           "Photos viewed: dark red shaft over cream base, white belts, awnings, corner S/W view"],
 gaps=["Capital header-bond panels as belt/cornice only; awnings not separate"],
 mismatch="Footprint stepped N edge = lightwell; matches U-plan description")
