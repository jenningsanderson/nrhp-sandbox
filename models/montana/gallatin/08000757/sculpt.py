#!/usr/bin/env python3
"""MANUAL bespoke Stateler Memorial Methodist Church 08000757. TEXT ONLY: Photos PDF NPS not-digitized placeholder viewed p1.
S7: raised 1-story modified square, cross-gable moderately pitched exposed eaves/rafter ends, smooth concrete block common bond, rusticated quoins/courses floor+gable, Gothic doorway/windows wood+concrete hoods/sills, large mullioned fixed windows diamond upper arch, square Norman NE tower castellated parapet, main facade east large Gothic window centered under front gable, tower entrance set back right/north double door stained transoms, louvered belfry, crenellated corners/midpoints, broken concrete steps iron rails, lower east paneled door+basement window; N/S symmetrical gable ends large central+smaller flanking 4/4, basement under each, small Gothic beside front gable + north tower, south rear door metal ramp modern, west 2 small stained Gothic + gable shelter modern +3 basement.
Footprint ML ~17.1x13.5 with NE recess matching set-back tower. Eave6.06 Overture retained, ridge9.2 tower11.0 estimated (manifest total12.39 not retained, flagged)."""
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
 {'gersId':'9bf55aeb-df42-48f4-b266-019b8790243e','version':4,
  'outline':[[-111.645201,45.8255344],[-111.6452017,45.8255606],[-111.6453947,45.825558],[-111.6453914,45.8254384],[-111.6451742,45.8254413],[-111.6451768,45.8255347],[-111.645201,45.8255344]]},
]
footprints.use(FOOTPRINTS)

REF,GERS="08000757","9bf55aeb-df42-48f4-b266-019b8790243e"
def build():
 pts,_=footprint(GERS);B=Builder(pts);g=B.g;E,R=6.06,9.2
 # main polygon walls (east recessed at NE tower)
 segs={"east":([8.6,-6.4],[8.6,3.0]),"step":([8.6,3.0],[6.6,3.0]),"towerE":([6.6,3.0],[6.6,6.87]),"north":([6.6,6.87],[-8.37,6.58]),"west":([-8.37,6.58],[-8.11,-6.64]),"south":([-8.11,-6.64],[8.74,-6.32])}
 for seg in segs.values():
  B.wall(seg[0],seg[1],E,"wall");B.strip(seg[0],seg[1],0,1.3,"wall",0.06)
  B.strip(seg[0],seg[1],1.3,1.55,"trim",0.12);B.strip(seg[0],seg[1],5.55,5.85,"trim",0.12) # rusticated courses
 # quoins at main corners
 for seg,t in [(segs["east"],0.03),(segs["east"],0.97),(segs["south"],0.03),(segs["west"],0.03),(segs["west"],0.97),(segs["north"],0.97)]:
  for h in [1.7,2.5,3.3,4.1,4.9]:B.rect(seg[0],seg[1],t,0.55,h,h+0.55,mat="trim",trim=False,mullions=0)
 # cross-gable roofs overlapping: ridge N-S x=0 (N/S gables) + ridge E-W y=-0.4 (east front gable)
 B.roof_quad("roof",([8.95,-6.75],E),([8.95,6.95],E),([0,6.95],R),([0,-6.75],R))
 B.roof_quad("roof",([-8.55,6.95],E),([-8.55,-6.75],E),([0,-6.75],R),([0,6.95],R))
 B.roof_quad("roof",([-8.55,-6.75],E),([8.95,-6.75],E),([8.95,-0.4],R),([-8.55,-0.4],R))
 B.roof_quad("roof",([8.95,6.95],E),([-8.55,6.95],E),([-8.55,-0.4],R),([8.95,-0.4],R))
 # gable triangles E/N/S/W (trim-ish concrete)
 g.triangle("wall",P([8.6,-6.4],E),P([8.6,3.0],E),P([8.6,-0.4],R))
 g.triangle("wall",P([-8.37,6.58],E),P([6.6,6.87],E),P([0,6.7],R))
 g.triangle("wall",P([8.74,-6.32],E),P([-8.11,-6.64],E),P([0,-6.5],R))
 g.triangle("wall",P([-8.11,-6.64],E),P([-8.37,6.58],E),P([-8.25,-0.4],R))
 # rafter ends under east/south eaves
 for seg in (segs["east"],segs["south"],segs["north"]):
  for i in range(20):B.rect(seg[0],seg[1],(i+0.5)/20,0.14,5.82,6.06,mat="roof",trim=False,mullions=0)
 # east large window + lower door/basement + small beside gable
 e=segs["east"];B.gothic(e[0],e[1],0.55,2.3,2.0,5.55)
 for t in (0.47,0.55,0.63):B.rect(e[0],e[1],t,0.08,2.0,5.0,mat="trim",trim=False,mullions=0)
 B.gothic(e[0],e[1],0.12,0.85,2.6,4.6);B.rect(e[0],e[1],0.82,0.95,0.15,1.25,mat="roof",mullions=0)
 B.rect(e[0],e[1],0.30,0.75,0.45,1.15,mat="accent",mullions=1)
 # N/S central+flanking + basement under each
 for name in ("north","south"):
  seg=segs[name]
  for t,w,h1 in [(0.5,2.0,5.5),(0.22,1.05,4.7),(0.78,1.05,4.7)]:
   B.gothic(seg[0],seg[1],t,w,2.0,h1);B.rect(seg[0],seg[1],t,0.85,0.4,1.15,mat="accent",mullions=1)
 # west 2 small + 3 basement + gable shelter
 w=segs["west"]
 for t in (0.35,0.65):B.gothic(w[0],w[1],t,0.9,2.8,4.9)
 for t in (0.25,0.5,0.75):B.rect(w[0],w[1],t,0.8,0.4,1.15,mat="accent",mullions=1)
 B.box("wall",-9.6,-8.2,1.2,3.2,0,2.3)
 B.roof_quad("roof",([-9.75,1.05],2.3),([-9.75,3.35],2.3),([-8.1,2.2],3.15),([-8.1,2.2],3.15))
 g.triangle("wall",P([-9.6,1.2],2.3),P([-9.6,3.2],2.3),P([-9.6,2.2],3.15))
 # NE tower x2.8..6.6 y3.0..6.87, walls above main to parapet 10.4, castellations 11.0
 tf=[([6.6,3.0],[6.6,6.87]),([6.6,6.87],[2.8,6.87]),([2.8,6.87],[2.8,3.0]),([2.8,3.0],[6.6,3.0])]
 for seg in tf:
  B.wall(seg[0],seg[1],10.4,"wall",E,0);B.strip(seg[0],seg[1],9.9,10.4,"trim",0.14)
 B.box("roof",2.8,6.6,3.0,6.87,10.25,10.42)
 for x,y in [(2.95,3.15),(6.45,3.15),(6.45,6.72),(2.95,6.72),(4.7,3.1),(4.7,6.77),(2.9,4.95),(6.5,4.95)]:
  B.box("wall",x-0.32,x+0.32,y-0.32,y+0.32,10.4,11.0)
 te=tf[0];B.gothic(te[0],te[1],0.5,1.8,1.25,3.9,mat="roof") # double door arch
 B.rect(te[0],te[1],0.5,0.08,1.25,3.3,mat="trim",trim=False,mullions=0)
 B.gothic(te[0],te[1],0.5,1.25,7.6,9.7,mat="accent") # louvered belfry
 for h in (8.0,8.45,8.9,9.35):B.rect(te[0],te[1],0.5,1.1,h,h+0.1,mat="trim",trim=False,mullions=0)
 B.steps(te[0],te[1],0.5,w=2.6,top=1.25,n=5)
 tn=tf[1];B.gothic(tn[0],tn[1],0.5,0.85,3.2,5.2);B.gothic(tn[0],tn[1],0.5,1.25,7.6,9.7,mat="accent")
 for h in (8.0,8.45,8.9,9.35):B.rect(tn[0],tn[1],0.5,1.1,h,h+0.1,mat="trim",trim=False,mullions=0)
 # south rear door + ramp
 s=segs["south"];B.rect(s[0],s[1],0.88,1.0,1.25,3.35,mat="roof",mullions=0)
 B.box("trim",5.2,8.6,-7.6,-6.9,0.55,0.75)
 return B
if __name__=="__main__":
 write_model(REF,"Stateler Memorial Methodist Church",GERS,build(),[0.72,0.68,0.60,1],[0.32,0.30,0.28,1],[0.35,0.45,0.55,1],6.06,11.0,"Manual bespoke TEXT ONLY (Photos PDF NPS placeholder). Concrete-block raised church, cross-gable, east large Gothic window, set-back NE Norman castellated tower 11m, N/S central+flanking Gothic windows with basement lights, west small stained windows, modern ramp/shelter. Eave Overture 6.06 retained; ridge/tower estimated. No generator/photo textures.",texture="ashlar")
