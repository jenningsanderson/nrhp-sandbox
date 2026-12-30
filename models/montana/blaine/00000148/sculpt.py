#!/usr/bin/env python3
"""MANUAL bespoke: Lodgepole Community Hall (00000148), 1936, Fort Belknap.
Read S7 (+continuation) + Photos pp.1,3,5,7,9, captions 2,4,6,8,10.
Evidence: one-story multi-sided log dance hall, rectangular center with
front (S, stage rear N) and back wings, CANTED walls where wings join,
small triangular pent roofs over cants, moderately pitched gable over
center, lower gables over wings, wood shingles, exposed rafter tails,
square-notched logs COVERED ca.1960s by fiberboard siding (photos show
horizontal siding, log only where damaged), concrete foundation, tall
brick chimney from rear wing, small corrugated-metal vestibule over
paired front doors, doors at SE cant + near rear NW corner, rectangular
wood four-light windows spaced just below eaves. Interior ceiling 18ft.
Footprint: Microsoft ML polygon (rot ~7deg) 21.4x24.0m cross plan but
square-stepped corners -- canted walls simplified away; model restores
cants inside the same bbox (flagged). Overture height 4.55m = center eave.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'9448d3b6-6c62-4bb1-b0cc-86caf6be1d4e','version':4,
  'outline':[[-108.5328787,48.0344046],[-108.5328896,48.034464],[-108.533071,48.0344492],[-108.5330601,48.0343897],[-108.5331113,48.0343856],[-108.5330934,48.0342877],[-108.5330449,48.0342917],[-108.5330342,48.0342333],[-108.5328519,48.0342482],[-108.532862,48.0343037],[-108.5328075,48.0343082],[-108.5328259,48.0344089],[-108.5328787,48.0344046]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "00000148", "9448d3b6-6c62-4bb1-b0cc-86caf6be1d4e"
ANG = math.radians(7)
def T(u,v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0,v0,u1,v1): return T(u0,v0), T(u1,v1)
def build():
    pts,b = footprint(GERS); B=Builder(pts); g=B.g
    # canted outline (u east, v north), heights per edge
    O=[(-7.0,-12.0),(6.65,-12.0),(6.65,-8.3),(10.0,-5.45),(10.7,5.42),(6.77,8.7),
       (6.77,12.05),(-6.83,12.05),(-6.83,8.7),(-10.0,5.45),(-10.67,-5.45),(-7.0,-8.3)]
    H=[3.55,3.55,3.9,4.55,3.9,3.55,3.55,3.55,3.9,4.55,3.9,3.55]
    for i in range(len(O)):
        a,bb=S(*O[i],*O[(i+1)%len(O)])
        B.wall(a,bb,0.35,"roof",0,0.05)                 # concrete foundation
        B.wall(a,bb,H[i],"wall",0.35,0)
        B.strip(a,bb,H[i]-0.22,H[i],"trim",0.16)        # eave / rafter-tail shadow band
    def gable(u0,u1,v0,v1,eave,ridge,axis):
        e=0.4
        if axis=="u":  # ridge along u, gable ends E/W
            vm=(v0+v1)/2
            B.roof_quad("roof",(T(u0-e,v1+e),eave),(T(u1+e,v1+e),eave),(T(u1+e,vm),ridge),(T(u0-e,vm),ridge))
            B.roof_quad("roof",(T(u1+e,v0-e),eave),(T(u0-e,v0-e),eave),(T(u0-e,vm),ridge),(T(u1+e,vm),ridge))
            for u in (u0,u1): g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,vm),ridge))
        else:          # ridge along v, gable ends N/S
            um=(u0+u1)/2
            B.roof_quad("roof",(T(u1+e,v0-e),eave),(T(u1+e,v1+e),eave),(T(um,v1+e),ridge),(T(um,v0-e),ridge))
            B.roof_quad("roof",(T(u0-e,v1+e),eave),(T(u0-e,v0-e),eave),(T(um,v0-e),ridge),(T(um,v1+e),ridge))
            for v in (v0,v1): g.triangle("wall",P(T(u0,v),eave),P(T(u1,v),eave),P(T(um,v),ridge))
    gable(-10.67,10.7,-5.45,5.42,4.55,7.05,"u")          # center
    gable(-6.83,6.77,5.45,12.05,3.55,5.65,"v")            # rear (N) wing
    gable(-7.0,6.65,-12.0,-5.45,3.55,5.65,"v")            # front (S) wing
    # triangular pent roofs over the four canted corners
    for (p1,p2,apex,corner) in [((6.65,-8.3),(10.0,-5.45),(6.65,-5.45),(10.7,-5.45)),
                         ((10.7,5.42),(6.77,8.7),(6.77,5.42),(10.7,5.42)),
                         ((-6.83,8.7),(-10.0,5.45),(-6.83,5.45),(-10.67,5.45)),
                         ((-10.67,-5.45),(-7.0,-8.3),(-7.0,-5.45),(-10.67,-5.45))]:
        B.roof_quad("roof",(T(*p1),3.92),(T(*p2),3.92),(T(*corner),4.62),(T(*apex),4.72))
        B.wall(T(*apex),T(*corner),4.72,"wall",3.85,0)  # clerestory infill above pent
        g.triangle("roof",P(T(*apex),4.72),P(T(*corner),4.62),P(T(*apex),5.7))  # valley flashing filler
    # four-light horizontal windows just below eaves
    def win(seg,t,w=1.85,h0=2.35,h1=3.3): B.rect(seg[0],seg[1],t,w,h0,h1,mullions=3)
    win(S(-7,-12,6.65,-12),0.28); win(S(-7,-12,6.65,-12),0.78)       # front gable end (p.3)
    win(S(-6.83,12.05,6.77,12.05),0.30); win(S(-6.83,12.05,6.77,12.05),0.72)  # rear end (p.1)
    for seg in [S(10.7,5.42,10.0,-5.45),S(-10.0,5.45,-10.67,-5.45)]:  # E/W center faces
        win(seg,0.30,w=1.1,h0=3.15,h1=4.0); win(seg,0.70,w=1.1,h0=3.15,h1=4.0)
    for seg in [S(6.65,-12,6.65,-8.3),S(-7,-8.3,-7,-12),S(6.77,12.05,6.77,8.7),S(-6.83,8.7,-6.83,12.05)]:
        win(seg,0.5,w=1.3)
    win(S(10.0,-5.45,6.65,-8.3),0.5,w=1.3)               # SE cant window above door zone (p.7)
    win(S(-6.83,8.7,-10.0,5.45),0.5,w=1.3); win(S(6.77,8.7,10.7,5.42),0.5,w=1.3); win(S(-7,-8.3,-10.67,-5.45),0.5,w=1.3)
    # corrugated vestibule over paired front doors (offset W, pp.3,7)
    vu=-3.6
    for a,bb in [S(vu-1.15,-13.35,vu+1.15,-13.35),S(vu-1.15,-12,vu-1.15,-13.35),S(vu+1.15,-13.35,vu+1.15,-12)]:
        B.wall(a,bb,2.55,"wall",0,0)
    B.roof_quad("roof",(T(vu-1.45,-13.6),2.6),(T(vu,-13.6),3.15),(T(vu,-11.9),3.15),(T(vu-1.45,-11.9),2.6))
    B.roof_quad("roof",(T(vu,-13.6),3.15),(T(vu+1.45,-13.6),2.6),(T(vu+1.45,-11.9),2.6),(T(vu,-11.9),3.15))
    g.triangle("trim",P(T(vu-1.3,-13.55),2.58),P(T(vu+1.3,-13.55),2.58),P(T(vu,-13.55),3.12))
    a,bb=S(vu-1.15,-13.35,vu+1.15,-13.35); B.door(a,bb,0.5,w=1.5,h0=0.1,h1=2.3,double=True,transom=False)
    B.door(*S(10.0,-5.45,6.65,-8.3),0.62,w=0.95,h0=0.1,h1=2.25,transom=False)   # SE cant door
    B.door(*S(-10.0,5.45,-10.67,-5.45),0.10,w=0.95,h0=0.1,h1=2.25,transom=False) # rear NW door
    # tall brick chimney, rear wing near center junction (p.9) + photo flues
    p=T(4.9,6.9); g.box("wall",[p[0],6.4,-p[1]],[0.72,3.8,0.72],yaw=-ANG)
    g.box("trim",[p[0],8.35,-p[1]],[0.9,0.16,0.9],yaw=-ANG)
    for (u,v,h) in [(-4.5,-7.5,6.3),(5.2,-6.8,6.1)]:
        p=T(u,v); g.cylinder("accent",[p[0],4.6,-p[1]],0.11,h-4.6,segments=8)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Lodgepole Community Hall",GERS,B,
      [0.68,0.62,0.54,1],[0.38,0.33,0.28,1],[0.23,0.19,0.16,1],4.55,8.43,
      "Manual bespoke from S7+Photos pp.1,3,7,9 viewed. Fiberboard siding over logs (1960s, as photographed), center eave 4.55m (Overture) ridge 7.05m, wing eave 3.55m ridge 5.65m, chimney 8.43m; canted walls restored inside ML footprint bbox. No generator, no photo textures.",
      texture="clapboard")
