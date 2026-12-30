#!/usr/bin/env python3
"""MANUAL bespoke: Belgrade City Hall and Jail (82000592), 1912, Fred Willson.
Read S7 + Photos pp.1,3,5 (captions 2,4,6, all 'looking east').
Evidence: rectangular 2-story semi-detached brick municipal, flat roof,
glazed earth-red facing brick common bond on street facade, common brick
side/back, cut sandstone sills street elevation, prism glass above large
plate-glass street windows, corbelled brick cornice, stepped parapet of
chimney-like castellated features, false-front parapet stepping down sides,
town lock-up concrete quoined into brickwork lower NE corner, castellated
Gothic western vernacular. Photo p.5 facade: arched ground openings, 6
segmental-arch upper windows, corbel/dentil cornice. Photo p.1 side: concrete
lock-up panel w/ 2 tall windows, arched ground windows/door, upper windows,
external fire stair to upper double door w/ small balcony. Bell cupola at
rear in p.1 is a neighbouring building, NOT modeled.
FOOTPRINT FLAG (MAJOR): Overture polygon is a 31x31m rotated square (44m
bbox) - the whole block corner incl. adjoining 1902 bank - vs nominated lot
80x50ft (24.4x15.2m). Model is the city hall only, 24x15m, facade along the
NE footprint edge, depth inward; SE portion of footprint (bank) left empty.
Heights: parapet 9.2m, castellations 10.15m by photo proportion (tall ground
floor + auditorium floor); Overture ML 6.08m rejected as too low for 2 tall
stories + parapet (flagged).
Local: u along facade SE->NW, v inward SW. Facade offset 2.2m inside NE edge.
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
 {'gersId':'d4503b43-6797-4130-b0bd-298e586946a7','version':2,
  'outline':[[-111.1763125,45.7757314],[-111.1766378,45.7758983],[-111.1768816,45.7756648],[-111.1765606,45.7754993],[-111.1763125,45.7757314]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "82000592", "d4503b43-6797-4130-b0bd-298e586946a7"
# NE edge midpoint ~(9.5,12.85); u axis NW, v axis SW (inward)
EU=(-0.804,0.587); EV=(-0.587,-0.804); ORIGIN=(10.8,11.1)  # facade centre, inside edge
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
PARAPET=9.2
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    U0,U1,V1=-12.0,12.0,15.0
    faces={"front":S(U0,0,U1,0),"nw":S(U1,0,U1,V1),"rear":S(U1,V1,U0,V1),"se":S(U0,V1,U0,0)}
    for name,seg in faces.items():
        h=PARAPET if name=="front" else 8.55
        B.wall(seg[0],seg[1],h,"wall",0,0)
        B.strip(seg[0],seg[1],0,0.55,"trim",0.06)            # stone base
        B.strip(seg[0],seg[1],4.55,4.8,"wall",0.10)          # floor band
    # flat roof slab behind parapet
    for (a,bb,c,d) in [(T(U0,0),T(U1,0),T(U1,V1),T(U0,V1))]:
        g.quad("roof",P(a,8.5),P(bb,8.5),P(c,8.5),P(d,8.5),u=6,v=4,normal=[0,1,0])
    # corbelled cornice: stepped strips + dentil row on front, plainer sides
    f=faces["front"]
    for h0,h1,off in [(8.35,8.62,0.16),(8.62,8.9,0.28),(8.9,PARAPET,0.20)]:
        B.strip(f[0],f[1],h0,h1,"wall",off)
    for i in range(34):
        B.rect(f[0],f[1],(i+0.5)/34,0.40,8.62,8.9,mat="wall",trim=False,mullions=0)
    for name in ("nw","rear","se"):
        seg=faces[name]; B.strip(seg[0],seg[1],8.25,8.55,"wall",0.18)
    # stepped castellated parapet blocks: corners + centre + intermediates (front)
    def parapet_block(u,w,h):
        # box in local coords via 4 wall faces + cap
        for seg in [S(u-w/2,-0.12,u+w/2,-0.12),S(u+w/2,-0.12,u+w/2,0.55),
                    S(u+w/2,0.55,u-w/2,0.55),S(u-w/2,0.55,u-w/2,-0.12)]:
            B.wall(seg[0],seg[1],h,"wall",PARAPET-0.1,0)
        a,bb,c,d=T(u-w/2,-0.12),T(u+w/2,-0.12),T(u+w/2,0.55),T(u-w/2,0.55)
        g.quad("trim",P(a,h),P(bb,h),P(c,h),P(d,h),u=1,v=1,normal=[0,1,0])
        B.rect(f[0],f[1],(u-U0)/(U1-U0),0.42,h-0.75,h-0.25,mat="accent",trim=False,mullions=0)
    for u,w,h in [(-11.1,1.9,10.4),(-5.6,1.4,9.95),(0,1.9,10.4),(5.6,1.4,9.95),(11.1,1.9,10.4)]:
        parapet_block(u,w,h)
    # corner pilasters front
    for u in (-11.7,11.7):
        B.rect(f[0],f[1],(u-U0)/24,0.85,0.55,8.35,mat="wall",trim=False,mullions=0)
    def at(u): return (u-U0)/(U1-U0)
    # front upper: 6 segmental-arch windows w/ sandstone sills
    for u in (-9.3,-6.2,-1.9,1.9,6.2,9.3):
        B.arch(f[0],f[1],at(u),1.25,5.55,7.95)
    # front ground: arched openings - fire-hall arch W(NW), plate glass+prism, doors
    B.arch(f[0],f[1],at(-9.0),2.7,0.15,3.9,mat="accent")                    # large arch
    B.arch(f[0],f[1],at(9.2),2.2,0.15,3.9,mat="accent")
    for u in (-4.6,4.6):                                                    # plate glass + prism transom
        B.rect(f[0],f[1],at(u),3.1,0.75,3.15,mullions=2)
        B.rect(f[0],f[1],at(u),3.1,3.25,3.95,mat="trim",trim=False,mullions=3)  # prism glass band
    B.door(f[0],f[1],at(0),w=1.7,h0=0.15,h1=3.15,double=True,transom=True)
    B.steps(f[0],f[1],at(0),w=2.4,top=0.3,n=2)
    for u in (-7.0,7.0):
        B.door(f[0],f[1],at(u),w=1.15,h0=0.15,h1=2.9,transom=True)
    # NW side (photo p.1): concrete lock-up panel near front corner, windows, fire stair
    nw=faces["nw"]
    def atv(v): return v/V1
    # lock-up concrete panel: overlay trim on front portion of side, ground floor
    seg=S(U1,0.2,U1,5.6); B.wall(seg[0],seg[1],3.6,"trim",0,0.07)
    for v in (1.7,3.9):
        B.rect(nw[0],nw[1],atv(v),1.15,0.85,3.15,mullions=0)
    for v in (7.2,10.6,13.4):
        B.arch(nw[0],nw[1],atv(v),1.15,0.7,3.3)
    for v in (2.2,5.2,11.8,13.8):
        B.arch(nw[0],nw[1],atv(v),1.05,5.6,7.7)
    # upper double door + balcony + fire stair (accent iron)
    B.door(nw[0],nw[1],atv(8.8),w=1.6,h0=4.95,h1=7.35,double=True,transom=False)
    # balcony platform + diagonal stair as stepped boxes outside NW face
    def out_box(u,v,w,d,h0,h1,mat="accent"):
        # axis-aligned in local uv: build via g.box with yaw from EU angle
        c=T(u,v); yaw=math.atan2(-EU[1],EU[0])
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[w,h1-h0,d],yaw=yaw)
    out_box(U1+0.55,8.8,1.1,2.2,4.8,4.95)
    for i in range(9):
        out_box(U1+0.55,10.1+i*0.42,0.95,0.44,4.55-i*0.5,4.7-i*0.5)
    out_box(U1+0.95,8.8,0.08,2.2,5.75,5.85)   # balcony rail
    out_box(U1+0.95,11.9,0.08,4.0,2.9,3.0)    # stair rail approx
    # rear: plain common-brick, regular windows, door
    r=faces["rear"]
    for u in (-9,-5.4,-1.8,1.8,5.4,9):
        B.arch(r[0],r[1],at(-u) if False else (U1-u)/24,1.1,5.6,7.7)
        B.arch(r[0],r[1],(U1-u)/24,1.1,0.9,3.2)
    B.door(r[0],r[1],0.5,w=1.2,h0=0.15,h1=2.9,transom=False)
    # SE party-wall side (against bank): few windows high
    se=faces["se"]
    for v in (4.5,9.5):
        B.arch(se[0],se[1],1-v/V1,1.05,5.6,7.7)
    B.arch(se[0],se[1],1-7/V1,1.1,0.9,3.2)
    # chimney stacks behind parapet (photo p.1 small stacks)
    for u,v in [(-10.5,2.5),(10.8,12.5)]:
        c=T(u,v); yaw=math.atan2(-EU[1],EU[0])
        g.box("wall",[c[0],9.3,-c[1]],[0.8,1.7,0.8],yaw=yaw)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Belgrade City Hall and Jail",GERS,B,
      [0.55,0.32,0.25,1],[0.36,0.34,0.32,1],[0.18,0.22,0.26,1],PARAPET,10.4,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Earth-red brick, flat roof, corbelled cornice, stepped castellated parapet 10.4m, parapet 9.2m by photo proportion (Overture ML 6.08m rejected, flagged); concrete lock-up NW side, fire stair. Footprint is whole block incl bank - model is 24x15m city hall along NE edge (major mismatch flagged). No generator, no photo textures.",
      texture="brick")
