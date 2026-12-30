#!/usr/bin/env python3
"""MANUAL bespoke St Richard's Church 80002414. Read S7 + Photos pp1,3,5,7 (captions 2,4,6,8).
S7: 2-story gabled Gothic brick, wood doors/windows, cedar shingle roof, wood/shingle steeple ~60ft, 12x12ft garage door back wall c1965, 6x10ft front entry, vault ridge 28ft interior, Gothic windows ~6x11ft multi-color stained glass.
Photo p5 front: projecting center tower, rose window, open Gothic belfry w X-rail, steep spire+cross, tall Gothic nave windows, buttress piers, corbelled eaves, tall+small chimneys on side. p7 rear/side: garage door rear gable, 3 tall side windows, exterior chimney, small shed. p1/3 interior balcony/vault/tracery.
Footprint ML axis rect 20.26x13.16m (likely bbox incl tower/chimney); nave modeled 17.5x11m + projecting west tower within bbox. Front orientation west assumed from long E-W axis (captions no direction; flagged). Total 18.29m=60ft text, eave5.4 ridge10.6."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))

import math,sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from manual_lib import Builder,footprint,write_model,P
import footprints
FOOTPRINTS=[
 {'gersId':'efd2078c-b697-4fbe-abf9-11550e23f31f','version':4,
  'outline':[[-114.186173,48.373875],[-114.186173,48.373994],[-114.186447,48.373994],[-114.186447,48.373875],[-114.186173,48.373875]]},
]
footprints.use(FOOTPRINTS)

REF,GERS="80002414","efd2078c-b697-4fbe-abf9-11550e23f31f"
def build():
 pts,_=footprint(GERS);B=Builder(pts);g=B.g;E,R=5.4,10.6
 # nave x -8..9.5, y -5.5..5.5
 faces={"west":([-8,-5.5],[-8,5.5]),"south":([-8,-5.5],[9.5,-5.5]),"east":([9.5,5.5],[9.5,-5.5]),"north":([9.5,5.5],[-8,5.5])}
 for seg in faces.values():
  B.wall(seg[0],seg[1],E,"wall");B.strip(seg[0],seg[1],0,0.7,"roof",0.07)
  B.strip(seg[0],seg[1],4.95,5.4,"wall",0.16) # corbelled eave
  for i in range(28):B.rect(seg[0],seg[1],(i+0.5)/28,0.22,5.05,5.3,mat="wall",trim=False,mullions=0)
 B.roof_quad("roof",([-8.35,-5.85],E),([9.85,-5.85],E),([9.85,0],R),([-8.35,0],R))
 B.roof_quad("roof",([9.85,5.85],E),([-8.35,5.85],E),([-8.35,0],R),([9.85,0],R))
 for x in (-8,9.5):g.triangle("wall",P([x,-5.5],E),P([x,5.5],E),P([x,0],R))
 # side windows + buttress piers
 for name in ("south","north"):
  seg=faces[name]
  for x in (-4.2,-0.2,3.8,7.4):
   t=(x+8)/17.5 if name=="south" else (9.5-x)/17.5
   B.gothic(seg[0],seg[1],t,1.55,1.05,4.45)
  for x in (-6.4,-2.2,1.8,5.6,8.9):
   t=(x+8)/17.5 if name=="south" else (9.5-x)/17.5
   B.rect(seg[0],seg[1],t,0.65,0.2,5.0,mat="wall",trim=False,mullions=0)
 # front west flanking windows, rear garage door + vent
 w=faces["west"]
 for t in (0.16,0.84):B.gothic(w[0],w[1],t,1.5,1.05,4.45)
 e=faces["east"];B.rect(e[0],e[1],0.5,3.66,0.05,3.66,mat="roof",mullions=3)
 for h in (0.9,1.8,2.7):B.rect(e[0],e[1],0.5,3.66,h,h+0.09,mat="trim",trim=False,mullions=0)
 B.disc(e[0],e[1],0.5,0.7,8.2,mat="accent",ring=True)
 # tower x -10.05..-6.45 y -1.8..1.8 brick to 9.2
 tf=[([-10.05,-1.8],[-10.05,1.8]),([-10.05,-1.8],[-6.45,-1.8]),([-6.45,1.8],[-10.05,1.8])]
 for seg in tf:
  B.wall(seg[0],seg[1],9.2,"wall");B.strip(seg[0],seg[1],8.75,9.2,"wall",0.18);B.strip(seg[0],seg[1],0,0.7,"roof",0.07)
 front=tf[0];B.gothic(front[0],front[1],0.5,1.7,0.1,3.35,mat="roof") # entry doors in arch
 B.rect(front[0],front[1],0.5,0.08,0.1,2.6,mat="trim",trim=False,mullions=0)
 B.disc(front[0],front[1],0.5,1.65,6.9,mat="accent",ring=True) # rose window
 for ang in range(6):
  pass
 B.steps(front[0],front[1],0.5,w=2.4,top=0.35,n=2)
 # open belfry: corner posts, arched accent panels, X-rail suggestion, cap
 for x,y in [(-9.95,-1.7),(-9.95,1.7),(-6.55,-1.7),(-6.55,1.7)]:B.column(x,y,9.2,12.35,r=0.17,square=True)
 for seg in [([-10.0,-1.75],[-10.0,1.75]),([-10.0,-1.75],[-6.5,-1.75]),([-6.5,1.75],[-10.0,1.75]),([-6.5,-1.75],[-6.5,1.75])]:
  B.gothic(seg[0],seg[1],0.5,1.9,10.15,12.25,mat="roof")
  B.rect(seg[0],seg[1],0.5,0.09,10.15,11.9,mat="trim",trim=False,mullions=0)
  B.strip(seg[0],seg[1],9.35,9.95,"trim",0.05)
  for t in (0.28,0.5,0.72):B.rect(seg[0],seg[1],t,0.16,9.4,9.9,mat="wall",trim=False,mullions=0)
 B.box("trim",-10.25,-6.25,-2.0,2.0,12.35,12.62)
 # spire pyramid + cross to 18.29
 apex=[-8.25,0]
 for a,b in [((-10.15,-1.9),(-10.15,1.9)),((-10.15,1.9),(-6.35,1.9)),((-6.35,1.9),(-6.35,-1.9)),((-6.35,-1.9),(-10.15,-1.9))]:
  g.triangle("roof",P(list(a),12.62),P(list(b),12.62),P(apex,17.85))
 g.box("trim",[-8.25,18.05,0],[0.09,0.55,0.09]);g.box("trim",[-8.25,18.12,0],[0.42,0.09,0.09])
 # tall exterior chimney south near rear + small roof chimney (p5/p7)
 B.box("wall",6.15,7.0,-6.15,-5.35,0,11.6);B.box("trim",6.05,7.1,-6.25,-5.25,11.45,11.75)
 B.chimney(-3.2,1.8,8.6,10.9,w=0.65)
 # small shed entry south rear (p7)
 B.box("wall",8.2,9.4,-6.5,-5.5,0,2.2)
 B.roof_quad("roof",([8.1,-6.65],2.2),([9.5,-6.65],2.2),([9.5,-5.4],2.75),([8.1,-5.4],2.75))
 return B
if __name__=="__main__":
 write_model(REF,"St. Richard's Church",GERS,build(),[0.48,0.25,0.18,1],[0.30,0.27,0.24,1],[0.25,0.35,0.55,1],5.4,18.29,"Manual bespoke S7+Photos pp1,3,5,7 viewed. Brick Gothic nave, projecting tower rose window/open belfry/spire 18.29m (60ft text), tall stained Gothic windows, buttresses, corbelled eaves, rear 12ft garage door, tall south chimney. ML bbox footprint, west-front orientation assumed flagged. No generator/photo textures.",texture="brick")
