#!/usr/bin/env python3
"""MANUAL bespoke: Fortin Ranch House (100011583), 191 Ant Flat Rd, Trego.
NPS Text/Photos PDFs return 150x90 not-digitized placeholder PNG (1965 bytes,
checked 2026-12-17). Evidence: Historic Montana text ('front-gabled National
style farmhouse', built by 1911, white house) + photograph viewed (2019
listing photo, front elevation): 2-storey white clapboard front-gable,
steep gable roof w/ boxed eaves + returns, 2 upper front windows, brick
chimney at left eave, full-width 1-storey front porch with low-pitch red
metal roof, small central porch gablet, porch posts on clapboard/stone
piers, central door recessed, right porch bay enclosed w/ green curtains/
windows, left bay screened/tarped in photo (modeled open w/ post).
FOOTPRINT: Overture ML parallelogram 10.1 (front) x 12.81m rotated ~38deg;
fits house+porch (porch 2.6m + main 10.2m deep). Front = SW short edge
[-8.18,0.27]-[-2.16,-7.84] (width matches photo proportion; orientation
inferred, flagged). Heights by photo proportion: eave 5.7m, ridge 8.4m;
Overture ML height 2.79m rejected as impossible for 2 storeys.
Local: u SE along front, v NE inward."""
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
 {'gersId':'00e6a772-ab44-488e-bdc1-eaca2910f9bc','version':4,
  'outline':[[-114.8629724,48.7091802],[-114.8628904,48.7091068],[-114.8627496,48.7091753],[-114.8628316,48.7092487],[-114.8629724,48.7091802]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100011583", "00e6a772-ab44-488e-bdc1-eaca2910f9bc"
EU=(0.596,-0.803); EV=(0.803,0.596); ORIGIN=(-5.17,-3.79)  # front edge midpoint
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
EAVE, RIDGE = 5.7, 8.4
def build():
    footprint(GERS)
    # main block v=2.6..12.81, width u=-4.3..4.3 (porch wider, full footprint width)
    corners=[T(-4.3,2.6),T(4.3,2.6),T(4.3,12.81),T(-4.3,12.81)]
    B=Builder(corners); g=B.g
    faces={"front":S(-4.3,2.6,4.3,2.6),"se":S(4.3,2.6,4.3,12.81),
           "rear":S(4.3,12.81,-4.3,12.81),"nw":S(-4.3,12.81,-4.3,2.6)}
    for seg in faces.values():
        B.wall(seg[0],seg[1],EAVE,"wall",0,0)
        B.strip(seg[0],seg[1],0,0.45,"trim",0.06)  # foundation
    # gable roof, ridge along v (front-gabled), overhangs; gable triangles front/rear
    for sgn in (-1,1):
        g.quad("roof",P(T(sgn*4.75,2.25),EAVE),P(T(sgn*4.75,13.15),EAVE),
               P(T(0,13.15),RIDGE),P(T(0,2.25),RIDGE),u=5,v=3,normal=[0,1,0])
    for v in (2.6,12.81):
        g.triangle("wall",P(T(-4.3,v),EAVE),P(T(4.3,v),EAVE),P(T(0,v),RIDGE))
    f=faces["front"]
    def at(u): return (u+4.3)/8.6
    # upper front: 2 windows (photo), lower front behind porch: door centre-right, windows
    for u in (-1.9,1.9):
        B.rect(f[0],f[1],at(u),0.95,3.9,5.35,mat="roof",mullions=1)
    B.door(f[0],f[1],at(0.7),w=1.0,h0=0.45,h1=2.6,transom=False)
    for u in (-2.6,2.9):
        B.rect(f[0],f[1],at(u),1.15,1.15,2.75,mat="roof",mullions=1)
    # side elevations: 3 windows/floor (inferred regular farmhouse fenestration)
    for name in ("se","nw"):
        seg=faces[name]
        for v in (5.2,7.7,10.2):
            t=(v-2.6)/10.21 if name=="se" else 1-(v-2.6)/10.21
            B.rect(seg[0],seg[1],t,0.95,3.9,5.35,mat="roof",mullions=1)
            B.rect(seg[0],seg[1],t,0.95,1.15,2.75,mat="roof",mullions=1)
    # rear: door + 2 upper, 2 lower windows (inferred)
    r=faces["rear"]
    B.door(r[0],r[1],0.5,w=1.0,h0=0.15,h1=2.45,transom=False)
    for t in (0.25,0.75):
        B.rect(r[0],r[1],t,0.95,3.9,5.35,mat="roof",mullions=1)
        B.rect(r[0],r[1],t,0.95,1.15,2.75,mat="roof",mullions=1)
    # full-width porch v=0..2.6, u=-5.05..5.05: posts on piers, low red roof, gablet
    old=B.c; B.c=T(0,1.3)
    pf=S(-5.05,0,5.05,0)
    for u in (-4.85,-1.7,1.7,4.85):
        c=T(u,0.18); B.column(c[0],c[1],0.95,2.95,r=0.11,square=True)
        g.box("trim",[c[0],0.48,-c[1]],[0.42,0.95,0.42],yaw=math.atan2(-EU[1],EU[0]))
    # porch skirt walls between piers (clapboard, photo) leaving centre entry open
    for u0,u1 in [(-5.05,-1.05),(1.05,5.05)]:
        seg=S(u0,0,u1,0); B.wall(seg[0],seg[1],0.95,"wall",0,0)
    # enclosed right porch bay windows (green in photo -> accent)
    B.rect(pf[0],pf[1],(3.1+5.05)/10.1,2.6,1.05,2.85,mat="roof",trim=True,mullions=2)
    # porch roof: low hip-ish shed sloping to front, red metal (roof mat is grey;
    # use accent-red via separate box slabs) - build with roof quads + fascia
    g.quad("accent",P(T(-5.35,-0.35),3.05),P(T(5.35,-0.35),3.05),P(T(5.35,2.7),3.65),P(T(-5.35,2.7),3.65),u=5,v=2,normal=[0,1,0])
    for sgn in (-1,1):
        g.triangle("accent",P(T(sgn*5.35,-0.35),3.05),P(T(sgn*5.35,2.7),3.65),P(T(sgn*4.3,2.7),3.65))
    B.strip(pf[0],pf[1],2.82,3.08,"trim",0.30)
    # central porch gablet
    g.triangle("wall",P(T(-1.15,-0.1),3.08),P(T(1.15,-0.1),3.08),P(T(0,-0.1),3.75))
    for sgn in (-1,1):
        g.quad("accent",P(T(sgn*1.3,-0.25),3.05),P(T(sgn*1.3,1.6),3.35),P(T(0,1.6),3.95),P(T(0,-0.25),3.75),u=2,v=1,normal=[0,1,0])
    B.steps(pf[0],pf[1],0.5,w=1.9,top=0.45,n=3)
    B.c=old
    # brick chimney at NW eave near front (photo left), rising past ridge line
    c=T(-4.55,4.2); g.box("accent",[c[0],6.4,-c[1]],[0.62,4.6,0.62],yaw=math.atan2(-EU[1],EU[0]))
    g.box("trim",[c[0],8.75,-c[1]],[0.78,0.18,0.78],yaw=math.atan2(-EU[1],EU[0]))
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Fortin Ranch House",GERS,B,
      [0.90,0.88,0.82,1],[0.38,0.36,0.34,1],[0.55,0.22,0.16,1],EAVE,RIDGE,
      "Manual bespoke; NPS Text/Photos PDFs are not-digitized placeholder PNGs, so sculpted from Historic Montana text (front-gabled National style farmhouse, by 1911) + front photograph viewed (labelled). White clapboard 2-storey front-gable, full-width porch with red metal roof + central gablet, brick chimney. Footprint parallelogram fits house+porch; front orientation inferred. Overture height rejected. No generator, no photo textures.",
      texture="clapboard")
