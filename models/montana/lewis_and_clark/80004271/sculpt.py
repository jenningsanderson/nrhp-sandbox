#!/usr/bin/env python3
"""Bespoke rebuild: Evans Christmas Gift House, Helena (80004271). Bell-cast mansard Second Empire, olive walls. Evidence index+docstring. Footprint local(-3.7deg) x[-11.29,10.59] y[-5.96,6.75]; front east, rear kitchen wing west, south half-octagon bay, north two-story bay."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import rect_helpers, ModelSpec, write_model, run_rect_stages
import footprints
FOOTPRINTS=[
 {'gersId':'a0b57902-2ef9-4687-a2ae-ddc6125c5e8b','version':2,
  'outline':[[-112.0415512,46.5907202],[-112.0416876,46.5907262],[-112.0416962,46.5906331],[-112.0416557,46.5906313],[-112.041657,46.5906162],[-112.0415913,46.5906133],[-112.0415705,46.5906059],[-112.0415566,46.590607],[-112.0415273,46.5906165],[-112.0414821,46.5906166],[-112.0414822,46.5906269],[-112.0414102,46.5906271],[-112.0414105,46.5907062],[-112.0414608,46.5907061],[-112.0414608,46.5907135],[-112.0415304,46.5907134],[-112.0415512,46.5907202]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="80004271"; NAME="Evans, Christmas Gift, House"; GERS="a0b57902-2ef9-4687-a2ae-ddc6125c5e8b"
ANCHOR_LON=-112.04154597647059; ANCHOR_LAT=46.590658805882356  # sculpt origin (county index.yaml anchor, footprint ring vertex-mean)
PHI_DEG=-3.7  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.58, 0.6, 0.42, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.12, 0.15, 0.2, 1]; TEXTURE="brick"
EAVE=4.71; TOTAL=8.38
README=r"""# 80004271 Evans, Christmas Gift, House — sculpting candidate (rebuild from scratch)

404 N. Benton Ave., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "two-story bell-cast mansard roofed residence, French second empire style combined
  with high Victorian detailing"; rectangular plan, bays north and south.
- Full porch replaced by "pedimented portico that covers only the front entrance".
- Front "two 1-over-1 double-hung sash windows capped by round arches with keystones,
  left of main entrance, typical of all windows on the brick walled lower portion".
- "dormered bell-cast mansard roof, paired brackets and panels below eaves, dormers
  recessed at center of mansard slope... topped with cast-iron cresting".
- South one-story half-octagonal bay, single dormer vs two front dormers; north
  two-story bay with dormer above; rear kitchen/breakfast wing, single rear dormer.
- Restoration colours: "light olive green exterior walls, blue panels on trim band,
  yellow-gold highlighting trim" — approximated olive wall / cream trim / dark cresting
  (writer has one trim material; blue/gold not separable, flagged).

## Materials
Olive-painted brick texture, dark mansard, cream trim, dark glass/cresting accent.

## Anchor / footprint
GERS a0b57902-2ef9-4687-a2ae-ddc6125c5e8b, anchor (-112.041546, 46.5906588) verified.
Frame -3.7 deg; footprint local x[-11.29,10.59] y[-5.96,6.75]. Main block east,
rear wing west, south bay at angled footprint protrusion; portico built proud east
of footprint front line. Heights: brick eave 4.71 (Overture), mansard cap 8.05,
cresting 8.38 (photo ratio).

## Stages / improvements
1. Massing: main + wing bell mansards, south bay, north bay.
2. Openings: arched keystone windows, portico+pediment, dormers 2E/1S-bay/1W/1N/1S.
3. Refinement: bracket band + paired brackets, perimeter cresting, bay panel band, chimney.

## Gaps
South bay half-octagon approximated rectangular; bay cap merges into main mansard;
dormer cheeks/pediments simplified; NW 1930s stair enclosure not separately modeled;
rear wing fenestration inferred.
"""

B=None
C, edge, walls, band, slab, W, D, stairs, cyl, porch, dormer, chimney = rect_helpers(lambda: B)


MAIN=(-3.0,10.4,-3.4,5.9)    # main block, front east (+x)
WING=(-11.2,-3.0,-3.5,6.6)   # rear kitchen/breakfast wing west
SBAY=(-1.6,1.8,-5.9,-3.4)    # south one-story half-octagonal bay (angled approx)
NBAY=(6.0,10.4,5.9,6.7)      # north two-story bay strip
def stage1():  # massing: brick lower story, bell-cast mansard, wing, bays
    walls(MAIN,0,4.71)
    B.mansard_rect(MAIN[0],MAIN[1],MAIN[2],MAIN[3],4.71,8.05,2.2,bell=True)
    walls(WING,0,4.4); B.mansard_rect(WING[0],WING[1],WING[2],WING[3],4.4,7.4,2.0,bell=True)
    walls(SBAY,0,3.6); B.mansard_rect(SBAY[0],SBAY[1],SBAY[2],SBAY[3],3.6,5.6,0.9,bell=True)
    walls(NBAY,0,4.71)
def stage2():  # openings: arched keystone windows, portico, dormers (2 front, 1 bay, 1 rear)
    D("E",MAIN,0.42,1.25,0.5,3.1,double=True)
    for t in (0.14,0.28):  # two arched windows left of entrance (south of door on east face)
        W("E",MAIN,t,1.0,1.0,3.4,"arch")
    W("E",MAIN,0.72,1.0,1.0,3.4,"arch")
    for t in (0.2,0.45,0.7,0.9): W("S",MAIN,t,1.0,1.0,3.4,"arch")
    for t in (0.2,0.5,0.8): W("N",MAIN,t,1.0,1.0,3.4,"arch")
    for t in (0.25,0.55,0.85): W("S",WING,t,0.95,1.0,3.2,"arch"); W("N",WING,t,0.95,1.0,3.2,"arch")
    W("W",WING,0.5,0.95,1.0,3.2,"arch")
    for t in (0.25,0.5,0.75): W("S",SBAY,t,0.9,0.8,3.0,"arch")
    W("N",NBAY,0.5,1.0,1.0,3.4,"arch")
    porch((10.4,12.3,0.2,3.4),0.5,3.9,"E",posts=2,rail=True)   # pedimented portico, entry only
    B.gable(10.4,12.45,0.2,3.4,4.05,5.0,axis="x",over=0.12)
    dormer("E",MAIN,0.3,1.25,4.85,7.0); dormer("E",MAIN,0.68,1.25,4.85,7.0)
    dormer("S",SBAY,0.5,1.15,3.75,5.7)
    dormer("W",WING,0.5,1.25,4.55,6.7)
    dormer("N",MAIN,0.8,1.25,4.85,7.0)   # north bay dormer above
    dormer("S",MAIN,0.55,1.25,4.85,7.0)
def stage3():  # refinement: bracket/panel trim band, cast-iron cresting, bay relief panels
    band(MAIN,4.25,4.71,"trim",0.10)
    for i in range(16):  # paired brackets below eaves, east+south
        y=-3.1+i*0.58; B.box("trim",10.38,10.58,y,y+0.18,3.95,4.3)
        x=-2.7+i*0.82
        if x<10.2: B.box("trim",x,x+0.18,-3.58,-3.38,3.95,4.3)
    # cresting around mansard cap perimeter
    cap=(MAIN[0]+2.2,MAIN[1]-2.2,MAIN[2]+2.2,MAIN[3]-2.2)
    for i in range(24):
        x=cap[0]+(cap[1]-cap[0])*i/23
        B.box("accent",x-0.04,x+0.04,cap[2]-0.04,cap[2]+0.04,8.05,8.38)
        B.box("accent",x-0.04,x+0.04,cap[3]-0.04,cap[3]+0.04,8.05,8.38)
    for i in range(10):
        y=cap[2]+(cap[3]-cap[2])*i/9
        B.box("accent",cap[0]-0.04,cap[0]+0.04,y-0.04,y+0.04,8.05,8.38)
        B.box("accent",cap[1]-0.04,cap[1]+0.04,y-0.04,y+0.04,8.05,8.38)
    band(SBAY,0.25,0.7,"trim",0.05)  # decorative relief panel band on bay
    chimney(-6.0,1.5,6.4,8.4,0.75)


def build(stage):
    global B
    B=Builder([[-1,-1],[1,-1],[1,1],[-1,1]])
    stage1()
    if stage>=2: stage2()
    if stage>=3: stage3()
    # rotate local frame into plan (glTF x=east, z=-north), origin = anchor
    th=math.radians(PHI_DEG); c,s=math.cos(th),math.sin(th)
    for bucket in B.g.materials.values():
        p=bucket["positions"]; n=bucket["normals"]
        for i in range(0,len(p),3):
            u,v=p[i],-p[i+2]; p[i]=u*c-v*s; p[i+2]=-(u*s+v*c)
            nu,nv=n[i],-n[i+2]; n[i]=nu*c-nv*s; n[i+2]=-(nu*s+nv*c)
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'See sculpting README.md; candidate rebuild, not yet published to models-by-gers/index.', photo_credit='NRHP nomination (see README.md)')
def write(stage, slug):
    return write_model(SPEC, build(stage).g, HERE, slug, stage=stage)

if __name__=="__main__":
    run_rect_stages(REF, NAME, HERE, REPO, (1,2,3), 3, write, readme=README)
