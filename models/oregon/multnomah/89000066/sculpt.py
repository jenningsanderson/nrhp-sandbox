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
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'07aeae70-40f7-4bcf-a46f-efe375fd8fd9','version':1,
  'outline':[[-122.6779417,45.5200414],[-122.6780852,45.5197764],[-122.6777114,45.519677],[-122.6775679,45.519942],[-122.6779417,45.5200414]]},
]
footprints.use(FOOTPRINTS, name='Bedell Building')
from _oregon_helpers import T
from _oregon_finish import finish
REF="89000066"; AZ=215
# Evidence: Text Sec.7 read + Photos viewed (west street level, west full
# elevation). 1925 Bedell Building, 12 stories on 100x100ft lot, steel frame
# terra cotta, early-skyscraper base/attic/shaft/capital, west (6th Ave)
# 7 bays + south (Alder) 8 bays above base, base 5 bays each elevation,
# 2-story fluted pilasters + entablature over base, belt course between
# 3rd/4th, outer bays read as corner towers, north/east party walls.
# Footprint rotated square 31.4m sides = text lot exactly.
b=B(REF, wall=(0.82,0.76,0.66), roof=(0.42,0.40,0.37), trim=(0.90,0.85,0.74),
    accent=(0.55,0.48,0.38))
b.colors.update({"glass":(0.28,0.36,0.40),"dark":(0.35,0.31,0.27)})
# u=ESE along south facade, v=NNE; west=-u, south=-v; origin footprint centre
t=T(b,1.8,-4.0,-20.6)
S=31.2; TOP=54.0
t.walls(0,0,S,S,TOP,mat="wall")
t.slab(0,0,S-1.2,S-1.2,TOP+0.15,mat="roof")
# capital: projecting cornice + attic band top 2 floors
t.box(0,-S/2-0.18,TOP-1.1,TOP+0.35,S+0.5,0.45,"trim")
t.box(-S/2-0.18,0,TOP-1.1,TOP+0.35,0.45,S+0.5,"trim")
t.box(0,S/2+0.12,TOP-1.0,TOP+0.3,S+0.3,0.35,"trim")
t.box(S/2+0.12,0,TOP-1.0,TOP+0.3,0.35,S+0.3,"trim")
# base entablature (over 2-story base) + belt course 3rd/4th, W+S
for h0,h1 in [(8.6,9.6),(13.4,13.95)]:
    t.box(0,-S/2-0.14,h0,h1,S+0.3,0.34,"trim")
    t.box(-S/2-0.14,0,h0,h1,0.34,S+0.3,"trim")
# corner towers: slightly projecting outer bays W+S corners
t.box(-S/2+1.9,-S/2-0.22,9.6,TOP-1.1,4.4,0.5,"wall")
t.box(S/2-1.9,-S/2-0.22,9.6,TOP-1.1,4.4,0.5,"wall")
t.box(-S/2-0.22,-S/2+1.9,9.6,TOP-1.1,0.5,4.4,"wall")
t.box(-S/2-0.22,S/2-1.9,9.6,TOP-1.1,0.5,4.4,"wall")
# base: 5 bays each W/S, display glass + arched 2nd-floor windows, pilasters
for face in ("W","S"):
    for k in range(5):
        c=-12.4+k*6.2
        if face=="S":
            t.panel(c,-S/2,0,-1,0.3,4.6,w=4.4); t.panel(c,-S/2,0,-1,5.2,8.4,w=3.4,arch=True)
        else:
            t.panel(-S/2,c,-1,0,0.3,4.6,w=4.4); t.panel(-S/2,c,-1,0,5.2,8.4,w=3.4,arch=True)
    for k in range(6):
        c=-15.4+k*6.2
        if face=="S": t.box(c,-S/2-0.16,0,8.6,0.75,0.4,"trim")
        else: t.box(-S/2-0.16,c,0,8.6,0.4,0.75,"trim")
t.panel(-S/2,0,-1,0,0.05,4.8,w=2.6,arch=True,mat="door")  # west entrance bay
# shaft+capital: west 7 bays, south 8 bays, floors 3-12 paired sash
for fl in range(10):
    h0=10.4+fl*4.35; h1=h0+2.7
    if fl==0: h0,h1=10.2,12.9
    for k in range(7):
        c=-13.2+k*4.4
        for dc in (-0.72,0.72): t.panel(-S/2,c+dc,-1,0,h0,h1,w=1.05)
    for k in range(8):
        c=-13.65+k*3.9
        for dc in (-0.65,0.65): t.panel(c+dc,-S/2,0,-1,h0,h1,w=0.95)
# party walls north/east: sparse small windows only
for fl in range(0,10,2):
    h0=10.4+fl*4.35
    for c in (-10,0,10):
        t.panel(c,S/2,0,1,h0,h0+2.4,w=1.0); t.panel(S/2,c,1,0,h0,h0+2.4,w=1.0)
finish(b,TOP,TOP+0.35,
 ["Text Sec.7: 1925 12-story terra-cotta Bedell Building 100x100ft, base/attic/shaft/capital, west 7 bays + south 8 bays above 5-bay base, 2-story fluted pilasters + entablature, belt course 3rd/4th, outer bays as corner towers, N/E party walls",
  "Photos viewed: cream terra-cotta grid facade west, paired windows, strong cornice, storefront base with awnings (awnings not modelled)"],
 ["Awnings/signage in 1988 street photos omitted as later retail dressing; terra-cotta ornament simplified to bands/pilasters",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Top 54m for 12 stories (Overture heightM 58 includes rooftop structures); base 2 stories to 9.6m entablature")
