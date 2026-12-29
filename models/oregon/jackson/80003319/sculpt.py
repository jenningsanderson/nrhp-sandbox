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
from _oregon_builder import B
from _oregon_helpers import panels, band
from _oregon_finish import finish
REF="80003319"; AZ=55
# Text+photos: TWO buildings, common wall, E front on Main St (edge0, SE out):
# S = 1909 First National Bank 60x30ft, golden-buff brick, granite rusticated
# base, brick pilasters w/ metal capitals, deep sheet-metal cornice S+E,
# parapet w/ granite-capped posts over pilasters; upper 3 (E) / 6 paired (S).
# N = 1910 Vaupel Store/Oregon Hotel ~56x100ft, buff upper front, plate-glass
# storefront, 4 sets of 3 casements+transoms upper, 5 pilaster strips.
# Footprint is a single 30.4x9.5m shallow rectangle: cannot hold both depths
# (60ft + 100ft) -> HELD for rematch; facade row sculpted on given footprint.
b=B(REF, wall=(0.76,0.62,0.42), roof=(0.34,0.31,0.28), trim=(0.74,0.64,0.48), accent=(0.45,0.36,0.26))
b.colors["stone"]=(0.58,0.56,0.52)
b.walls(1.15,mat="stone")            # granite rusticated base
b.walls(7.9,1.15,mat="wall")
band(b,3.85,4.2,"trim",0.13)         # patterned brick course over 1st level
band(b,7.15,7.55,"trim",0.13)
band(b,7.9,8.55,"accent",0.34)       # deep sheet-metal cornice
b.flat_roof(8.55)
# E front edge0: t<0.35 bank, t>0.35 Vaupel
panels(b,0,3,4.75,7.0,w=1.15,ts=[0.07,0.175,0.28])                 # bank upper
panels(b,0,3,0.35,3.55,w=1.9,ts=[0.07,0.175,0.28],doors={1})       # bank front
for g in (0.45,0.60,0.75,0.90):                                     # Vaupel 4x3 casements
    panels(b,0,3,4.85,6.95,w=0.78,ts=[g-0.035,g,g+0.035])
panels(b,0,4,0.3,3.6,w=2.6,ts=[0.45,0.60,0.75,0.90])   # plate glass (indep: was 2 full-bay brown doors; photo = glazed storefront+transoms)
# pilasters along front (bank 4 + Vaupel 5, merged rhythm) + parapet posts
a,c=b.edges()[0]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.015,0.12,0.23,0.335,0.385,0.525,0.675,0.825,0.975):
    x=a[0]+(c[0]-a[0])*t+n[0]*0.16; y=a[1]+(c[1]-a[1])*t+n[1]*0.16
    b.box("wall",x,y,1.15,7.9,0.62,0.34,yaw=yaw)  # indep: pilasters are buff brick like wall (photo), not dark brown
    b.box("trim",x,y,7.55,7.95,0.85,0.45,yaw=yaw)       # capital
    b.box("wall",x-n[0]*0.1,y-n[1]*0.1,8.55,9.35,0.62,0.5,yaw=yaw)  # parapet post
    b.box("stone",x-n[0]*0.1,y-n[1]*0.1,9.35,9.55,0.78,0.62,yaw=yaw)
# S side edge3 (bank, Pioneer St): 6 paired upper, 3 paired+door lower
panels(b,3,6,4.75,7.0,w=0.85)
panels(b,3,4,0.35,3.55,w=1.25,doors={0})
# rear edge2 + N edge1 plainer segmental windows
panels(b,2,8,4.8,6.9,w=0.95,arch=True)
panels(b,2,6,0.5,3.4,w=1.3)
panels(b,1,2,4.8,6.9,w=0.95)
finish(b,8.55,9.55,
 ["Text: 1909 bank (60x30ft, buff brick, granite base, pilasters, deep cornice, parapet posts) + 1910 Vaupel/Oregon Hotel (56x100ft, buff upper, plate-glass store, 4x3 casements, 5 pilasters), common wall, E front",
  "Photos viewed: SE corner/E elevations c.1920+1979, both facades, cornice+parapet posts, storefronts"],
 ["HELD: single shallow 30.4x9.5m footprint cannot represent two buildings of 60ft and 100ft depth; sculpted as combined E-front row on given footprint pending rematch/split",
  "Heights estimated (2 stories, no Overture height); fretwork/corbelling simplified to bands"],
 held=True,held_reason="Footprint mismatch: 2 contributing buildings (60x30ft bank + 56x100ft Vaupel) matched to one shallow 30.4x9.5m rectangle; depth/frontage cannot both be right - rematch/split needed",
 mismatch="footprint 30.4x9.5m vs text bank 18.3x9.1m + Vaupel 17.1x30.5m",
 az=AZ,height_note="2 stories both buildings; eave/cornice 8.55, parapet posts 9.55 estimated")
