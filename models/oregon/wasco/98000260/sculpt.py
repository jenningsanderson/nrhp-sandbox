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
from _or4_helpers import *
import footprints
FOOTPRINTS=[
 {'gersId':'2516f6fa-d23d-4fb2-b7ec-b22555254dbc','version':2,
  'outline':[[-121.1885206,45.6036798],[-121.1886638,45.6037008],[-121.1886933,45.6035994],[-121.1885527,45.6035785],[-121.1885206,45.6036798]]},
]
footprints.use(FOOTPRINTS, name='First Wasco County Courthouse')
REF="98000260"; AZ=150
# Evidence: First Wasco County Courthouse 1858-59, vernacular Federal,
# 2-story rectangular end-gabled late timber frame, ground plan 25x33ft,
# medium-pitch shingled gable roof boxed cornice, facade 3 regular bays
# central multi-light double-leaf entrance, 6/6 double-hung plain surrounds,
# simple porch full facade width extending 7ft, canopy on 4 slender posts,
# moved 1996 to W Second Pl, set back 12ft. Photos: white 2-story house-like
# courthouse, dark gable roof, full-width front porch, 3 bays up/down.
# HELD: footprint is 11.4x11.4m square (130m2) vs text 7.6x10.1m + 2.1m
# porch (~92m2) - oversize/contradicted width; sculpt true dims centred
# inside footprint, held for rematch per quality-over-count rule.
b=B(REF,wall=(0.93,0.91,0.86),roof=(0.30,0.28,0.26),trim=(0.97,0.96,0.92),accent=(0.60,0.57,0.52))
b.colors["brick"]=(0.55,0.32,0.26)  # indep: brick flue (text), was white wall colour
cx,cy=b.cx,b.cy; yaw=math.radians(-12)
body=rect(cx,cy-1.0,7.6,10.1,yaw); setpts(b,body)
b.walls(0.7,mat="accent"); b.walls(6.2,0.6,mat="wall"); band(b,6.2,6.55,"trim",0.16)
gable_prism(b,cx,cy-1.0,7.6,10.1,6.4,9.0,axis="y",over=0.25,yaw=yaw)  # end gable front; indep: boxed-cornice overhang reduced
cs,sn=math.cos(yaw),math.sin(yaw)
def L(x,y): return (cx+x*cs-y*sn, cy-1.0+x*sn+y*cs)
panels(b,2,3,4.0,5.6,w=0.85); panels(b,2,3,1.1,2.8,w=0.95,door_at=1)   # 3-bay facade; indep: 6/6 windows smaller
for _lx in (-2.5,0,2.5):
 _qx,_qy=L(_lx,5.12); b.box("trim",_qx,_qy,4.0,5.6,0.09,0.1,yaw=yaw); b.box("trim",_qx,_qy,4.76,4.84,0.85,0.1,yaw=yaw)  # 6/6 muntin crosses
panels(b,1,3,3.9,5.7,w=1.0); panels(b,1,3,1.0,2.9,w=1.0)
panels(b,3,3,3.9,5.7,w=1.0); panels(b,3,3,1.0,2.9,w=1.0)
panels(b,0,2,3.9,5.7,w=1.0)
# full-width porch 7ft deep, 4 slender posts, canopy roof (front = +y local)
cs,sn=math.cos(yaw),math.sin(yaw)
def L(x,y): return (cx+x*cs-y*sn, cy-1.0+x*sn+y*cs)
px,py=L(0,6.1)
b.box("roof",px,py,3.15,3.45,8.2,2.6,yaw=yaw)
for lx in (-3.5,-1.2,1.2,3.5):
 qx,qy=L(lx,7.1); b.box("trim",qx,qy,0,3.15,0.22,0.22)  # indep: slender posts (text)
b.box("accent",px,py,0,0.25,8.2,2.6,yaw=yaw)  # porch deck/steps
b.chimney(0,-2.5,h=9.6)
finish(REF,AZ,b,6.4,9.6,
 ["Text: vernacular Federal 2-story end-gabled timber frame 25x33ft, shingled medium gable boxed cornice, 3-bay facade central double-leaf door, 6/6 windows, full-width 7ft porch on 4 posts","Photos viewed: white 2-story, dark end-gable roof, full-width porch, 3 bays"],
 ["Sculpted at text dimensions centred in footprint, not stretched to square footprint"],
 "Footprint 11.4x11.4m square 130m2 contradicts text 25x33ft (7.6x10.1m) +7ft porch; width oversize by ~3.8m",
 held="Footprint oversize/contradicted: 11.4x11.4m square (130m2) vs nomination 25x33ft + 7ft porch (~92m2); rematch/re-digitize footprint before publishing as sited. Model sculpted at true text dimensions.")
