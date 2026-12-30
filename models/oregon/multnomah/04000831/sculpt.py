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
 {'gersId':'048e15ad-c245-407c-a19a-815d55072b83','version':1,
  'outline':[[-122.676317,45.5193086],[-122.6761754,45.5195708],[-122.6765381,45.5196669],[-122.6766797,45.5194047],[-122.676317,45.5193086]]},
]
footprints.use(FOOTPRINTS, name='Hotel Alder')
from _oregon_helpers import finish,panels,band,T
REF="04000831"; AZ=20
# Text: 1911 Commercial, 4-story+mezzanine, quarter-block 100x100ft, primary
# facades Alder S + Fourth E similar reinforced concrete skim coat, pilasters
# 5 bays (outer slimmer), interior bays 4 windows exterior 3, 1/1 wood sash,
# recessed spandrel medallions, fluted Ionic sheet-metal pilaster ornament,
# dentil/egg-dart cornice, tall ground pedestal storefronts transoms.
# Photos: dark ground floor, grey upper grouped windows, strong cornice, corner.
# Footprint 30.2x31 rotated: e3 S, e0 E. Height 17.7.
b=B(REF,wall=(0.62,0.60,0.57),roof=(0.32,0.30,0.29),trim=(0.82,0.80,0.75),accent=(0.22,0.20,0.19))
b.colors["base"]=(0.25,0.23,0.22)
b.walls(5.4,mat="base"); b.walls(16.9,5.4,mat="wall"); b.flat_roof(16.9)  # iter3 indep: footprint flat roof, was inset slab trench
band(b,5.15,5.75,"trim",0.20); band(b,16.35,17.25,"trim",0.32)
for e in (3,0):
 for f in range(3):
  panels(b,e,15,6.6+f*3.55,8.9+f*3.55,w=0.85)  # iter3: 5 bays x 3 grouped windows (photo), was single dark panel/bay
 panels(b,e,5,0.3,4.4,w=3.6)                   # storefronts
for e in (1,2):
 for f in range(3): panels(b,e,6,6.6+f*3.55,8.9+f*3.55,w=1.2)
# iter3 indep: pilaster strips + spandrel bands S/E, fire escape E (photos 1-3)
import math as _m
for e in (3,0):
 a,c=b.edges()[e]; n,L=b.outward(a,c); yaw=_m.atan2(c[1]-a[1],c[0]-a[0])
 for k in range(6):
  tt=k/5; x=a[0]+(c[0]-a[0])*tt+n[0]*0.10; y=a[1]+(c[1]-a[1])*tt+n[1]*0.10
  b.box("trim",x,y,5.4,16.4,0.55,0.22,yaw=yaw)
 for f in range(3): panels(b,e,5,6.05+f*3.55,6.5+f*3.55,w=3.4,mat="trim")
a,c=b.edges()[0]; n,L=b.outward(a,c); yaw=_m.atan2(c[1]-a[1],c[0]-a[0])
for h in (6.2,9.75,13.3):
 tt=0.82; x=a[0]+(c[0]-a[0])*tt+n[0]*0.65; y=a[1]+(c[1]-a[1])*tt+n[1]*0.65
 b.box("accent",x,y,h-0.12,h,4.6,1.15,yaw=yaw)
finish(b=b,ref=REF,az=AZ,eave=16.9,total=17.7,
 evidence=["Text: 4-story+mezzanine quarter-block, S/E 5-bay pilaster facades grouped windows, spandrel medallions, dentil cornice, tall storefront pedestal",
           "Photos viewed: dark base, grey upper floors, grouped windows, projecting cornice at SE corner"],
 gaps=["Window grouping as wide panels; lightwells U-plan upper floors not cut"],
 mismatch=None)
