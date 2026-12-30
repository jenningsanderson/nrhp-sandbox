#!/usr/bin/env python3
"""MANUAL bespoke: Lincoln Creek Snowshoe Cabin (01000037), 1931/1936, NPS rustic.
Read S7 + Photos pp.1,3,5,7 (captions 2,4,6,8: west+south, north+east,
interior east wall, interior west wall/door). Evidence: single-level reverse
saddle-notched log cabin, axe-cut ends, oakum chinking w/ wood poles, stained
brown, log-framed gable roof (text wood shakes; materials list/photo bright
metal), roofline extends 10ft in front creating large log-framed covered
porch (west gable end, photos), sill logs on stone piers, no foundation,
solid vertical-board entry door no fenestration (west wall under porch),
two small wood-framed windows (interior east wall one; second placed south).
Footprint OSM 'Patrol Cabin' 6.7x4.2m, long axis WNW-ESE; cabin 4.1m +
porch 2.6m fitted inside it (text 10ft=3.05m porch compressed, flagged).
Eave 2.55m ridge 4.35m (manifest total 4.2 area-default, photo proportion)."""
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
 {'gersId':'2aa3952c-e078-4341-a111-5dbb3509f091','version':1,
  'outline':[[-113.881076,48.497853],[-113.8811618,48.4978731],[-113.8811808,48.4978373],[-113.881095,48.4978173],[-113.881076,48.497853]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "01000037", "2aa3952c-e078-4341-a111-5dbb3509f091"
EU=(0.943,-0.332); EV=(0.332,0.943)  # u west->east along footprint, v south->north
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
U,V=3.35,2.1; CU=-0.75; EAVE,RIDGE=2.55,4.35; YAW=math.atan2(-EU[1],EU[0])
def build():
    pts,b=footprint(GERS)
    B=Builder([T(-U,-V),T(U,-V),T(U,V),T(-U,V)]); g=B.g
    def panel(seg,t,w,h0,h1,mat,off=0.10):
        B.poly(seg[0],seg[1],t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def box_uv(u,v,w,d,h0,h1,mat="wall"):
        c=T(u,v); g.box(mat,[c[0],(h0+h1)/2,-c[1]],[w,h1-h0,d],yaw=YAW)
    faces={"east":S(U,-V,U,V),"north":S(U,V,CU,V),"south":S(CU,-V,U,-V),"west":S(CU,V,CU,-V)}
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],2.45,"accent",0.32,0)         # dark chinking behind logs
        for i in range(9):                                 # horizontal log courses
            h=0.40+i*0.225
            B.strip(seg[0],seg[1],h,h+0.175,"wall",0.055+(i%2)*0.015)
    # saddle-notch corner log ends, alternating protrusion
    for (u,v) in [(U,V),(U,-V),(CU,V),(CU,-V)]:
        for i in range(5):
            h=0.52+i*0.45
            box_uv(u+(0.16 if u>0 else -0.16),v,0.42,0.24,h,h+0.20)
            box_uv(u,v+(0.16 if v>0 else -0.16),0.24,0.42,h+0.22,h+0.42)
    # gable triangles east + west cabin wall (under porch roof)
    for u in (U,CU):
        g.triangle("wall",P(T(u,-V),2.45),P(T(u,V),2.45),P(T(u,0),RIDGE-0.12))
        for i in range(4):  # log courses in gable, shortening
            h=2.55+i*0.38; half=V*(RIDGE-0.12-h)/(RIDGE-0.12-2.45)
            seg=S(u,-half,u,half); B.strip(seg[0],seg[1],h,h+0.16,"wall",0.05)
    # roof: steep gable extending west over porch, wide overhangs
    for sgn in (-1,1):
        B.roof_quad("roof",(T(-U-0.45,sgn*(V+0.45)),EAVE),(T(U+0.35,sgn*(V+0.45)),EAVE),
                    (T(U+0.35,0),RIDGE),(T(-U-0.45,0),RIDGE)) if sgn<0 else \
        B.roof_quad("roof",(T(U+0.35,sgn*(V+0.45)),EAVE),(T(-U-0.45,sgn*(V+0.45)),EAVE),
                    (T(-U-0.45,0),RIDGE),(T(U+0.35,0),RIDGE))
    box_uv(-0.05,0,7.6,0.22,RIDGE-0.02,RIDGE+0.10,"accent")  # ridge log
    # purlin ends protruding at west porch gable (photo p.1)
    for v in (-1.7,-0.85,0,0.85,1.7):
        h=RIDGE-(RIDGE-EAVE)*abs(v)/(V+0.45)-0.18
        box_uv(-U-0.22,v,0.55,0.16,h,h+0.16,"accent")
    # porch posts + beam + stone piers
    for v in (-1.85,1.85):
        c=T(-U+0.25,v); B.column(c[0],c[1],0.35,2.42,r=0.13,mat="wall")
        box_uv(-U+0.25,v,0.55,0.55,0,0.38,"trim")
    box_uv(-U+0.25,0,0.24,4.0,2.28,2.50,"wall")            # porch beam
    for v in (-1.85,1.85): box_uv(-1.95,v,2.5,0.18,2.24,2.46,"wall")  # side beams post->cabin
    for (u,v) in [(U-0.3,V-0.3),(U-0.3,-V+0.3),(CU+0.3,V-0.3),(CU+0.3,-V+0.3),(1.3,V-0.3),(1.3,-V+0.3)]:
        box_uv(u,v,0.55,0.55,0,0.40,"trim")                # stone piers, no foundation
    box_uv(1.3,0,4.3,4.35,0.28,0.42,"accent")              # sill/floor platform
    # solid vertical-board door, west wall offset south (interior photo)
    w=faces["west"]; panel(w,0.56,1.02,0.38,2.32,"trim",0.09)
    panel(w,0.56,0.88,0.42,2.26,"accent",0.12)
    for dt in (-0.22,0,0.22):
        panel(w,0.56+dt/4.2,0.045,0.42,2.26,"trim",0.14)
    # two small windows only: east gable wall + south wall
    B.rect(faces["east"][0],faces["east"][1],0.5,0.68,1.32,2.08,mullions=1)
    B.rect(faces["south"][0],faces["south"][1],0.45,0.68,1.32,2.08,mullions=1)
    # firewood stack under porch, south side (photo p.1)
    for row in range(4):
        for i in range(6-row//2):
            box_uv(-2.75+i*0.30,-1.78,0.26,0.55,0.42+row*0.24,0.64+row*0.24,
                   "wall" if (i+row)%2 else "accent")
    # stove pipe near east end (interior stove, east wall)
    c=T(2.55,0.55); g.cylinder("accent",[c[0],3.55,-c[1]],0.09,1.25,segments=10)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Lincoln Creek Snowshoe Cabin",GERS,B,
      [0.42,0.30,0.20,1],[0.56,0.53,0.48,1],[0.24,0.18,0.13,1],EAVE,RIDGE,
      "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Stained-brown saddle-notched log cabin (log courses+corner ends geometry), steep gable roof extending west over log-post porch, stone piers/no foundation, solid west door, two small windows (east+south), firewood under porch, stove pipe. Footprint 6.7x4.2m OSM Patrol Cabin (low-confidence match); porch 2.6m fitted in footprint vs text 10ft extension (flagged). Roof bright metal in photo vs wood shakes in text. No generator, no photo textures.",
      texture="clapboard")
