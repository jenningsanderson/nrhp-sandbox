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
 {'gersId':'ba5444fd-ce67-4a6d-abf9-b32a2e904b1f','version':1,
  'outline':[[-123.3264658,42.4377801],[-123.3266173,42.4378295],[-123.3267717,42.4375715],[-123.3266201,42.4375221],[-123.3264658,42.4377801]]},
]
footprints.use(FOOTPRINTS, name='Rogue Theatre')
from _oregon_tranche1_helpers import band, prism, cone, gable_prism
from _oregon_helpers import panels
from _oregon_finish import finish
REF="05000640"; AZ=140
# Text+photos: 1938 Art Deco/Streamline theatre, 2-story, stucco over
# concrete, facade faces north (short NE edge0 of rotated footprint
# 13.6x31.2m ~ 50x100ft lot), black/green/white tile facade framing
# 2-story signage+marquee, central vertical ROGUE sign tower w/ fan top,
# V-shaped marquee w/ two 7x16ft reader boards, green neon columns, red
# neon tower outline, recessed double entries flanking glass/tile ticket
# booth, poster boxes, wood sash windows either side of tower; plain tall
# stucco auditorium side walls, stepped facade parapet fins (photo).
b=B(REF, wall=(0.78,0.73,0.65), roof=(0.35,0.33,0.30), trim=(0.92,0.90,0.84), accent=(0.06,0.20,0.15))
b.colors["green"]=(0.08,0.42,0.28); b.colors["red"]=(0.62,0.14,0.12); b.colors["door"]=(0.20,0.16,0.12)
b.walls(9.2, mat="wall")
b.flat_roof(9.2)
band(b,8.95,9.45,"trim",0.12)
a,c=b.edges()[0]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
def fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
# black/green tile facade plane + stepped fins
x,y=fp(0.5,0.10); b.box("trim",x,y,0,10.6,L,0.22,yaw=yaw)   # light tile facade field (photo); dark fins frame it
x,y=fp(0.5,0.24); b.box("accent",x,y,9.9,10.6,L,0.10,yaw=yaw)  # black tile band at top
for t,h in [(0.04,10.9),(0.16,11.7),(0.84,11.7),(0.96,10.9)]:  # stepped fins, below sign tower (photo)
    x,y=fp(t,0.35); b.box("accent",x,y,0,h,0.70,0.9,yaw=yaw)
    x,y=fp(t,0.62); b.box("green",x,y,2.0,h-0.4,0.22,0.22,yaw=yaw)  # neon columns
# central vertical sign tower + fan top
x,y=fp(0.5,0.55); b.box("accent",x,y,6.2,18.4,2.6,0.85,yaw=yaw)
x,y=fp(0.5,1.02); b.box("trim",x,y,7.0,17.9,1.35,0.14,yaw=yaw)
x,y=fp(0.5,1.12); b.box("red",x,y,7.4,17.5,0.55,0.10,yaw=yaw)       # letter column (no text geometry)
for w,h in [(1.9,18.95),(1.3,19.25)]:  # stepped fan crest (photo), not a cylinder
    x,y=fp(0.5,0.55); b.box("green",x,y,18.4,h,w,0.7,yaw=yaw)
# V marquee: two angled reader boards meeting at front point
for sgn in (-1,1):
    x,y=fp(0.5+sgn*0.20,1.85)
    b.box("green",x,y,4.05,6.55,5.6,0.28,yaw=yaw+sgn*0.42)
    x,y=fp(0.5+sgn*0.20,2.02)
    b.box("trim",x,y,4.25,6.35,5.25,0.16,yaw=yaw+sgn*0.42)
x,y=fp(0.5,3.15); b.box("green",x,y,4.05,6.9,0.7,0.7,yaw=yaw)       # front R tower
x,y=fp(0.5,3.55); b.box("red",x,y,4.7,6.3,0.45,0.12,yaw=yaw)
# entries, ticket booth, poster boxes, upper sash windows
panels(b,0,2,0.05,3.5,w=1.7,mat="door",ts=[0.31,0.69])
x,y=fp(0.5,0.75); b.box("green",x,y,0,2.7,1.7,1.1,yaw=yaw)          # ticket booth
x,y=fp(0.5,1.35); b.box("glass",x,y,1.15,2.45,1.35,0.12,yaw=yaw)
panels(b,0,4,0.85,2.95,w=0.85,mat="trim",ts=[0.10,0.24,0.76,0.90]) # four poster boxes, two each side (text)
panels(b,0,4,7.0,8.75,w=0.85,ts=[0.20,0.33,0.67,0.80])              # sash either side of tower
# plain tall auditorium sides/rear (photos: blank stucco, no side windows)
b.box("roof",b.cx,b.cy,9.2,9.75,3.2,2.4,yaw=yaw)                    # low roof HVAC
finish(b,9.2,19.25,
 ["Text: 1938 2-story stucco-over-concrete theatre, facade north on 50x100ft lot; black/green/white tile facade framing 2-story signage/marquee; vertical ROGUE tower w/ fan top + red/gold neon outline; V marquee w/ two 7x16ft reader boards, green neon columns, front R; recessed double entries flanking glass/tile ticket booth, poster boxes, wood sash windows either side of tower; asphalt/composition roof, roof HVAC",
  "Photos viewed: stepped dark facade fins, tall central vertical sign, V reader-board marquee, plain tall stucco auditorium side wall (rear/side elevation)",
  "Footprint rotated rectangle 13.6x31.2m matches 50x100ft lot; facade = short NE edge0"],
 ["Sign lettering represented as coloured letter column (no text geometry/neon tubes); marquee underside lighting omitted; eave 9.2m estimated from 2-story auditorium+photo (Overture height null), sign total 19.25m from photo proportion"],
 az=AZ, height_note="Overture height null; eave 9.2m from 2-story auditorium volume/photo, total 19.25m sign tower/fan from photo proportion")
