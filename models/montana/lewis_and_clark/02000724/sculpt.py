#!/usr/bin/env python3
"""Bespoke rebuild: Temple Emanu-El, Helena (02000724). Granite west front, buttressed square towers (onion domes removed, flat caps), keyhole+rose windows, 5-bay sides, hipped roof clipped gable east, stucco addition/garage east. Frame -29.7deg, footprint x[-22.57,10.2] y[-7.15,6.68]."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import rect_helpers, ModelSpec, write_model, run_rect_stages
import footprints
FOOTPRINTS=[
 {'gersId':'a1bba443-eab6-4fcb-8560-0017c169fe9c','version':2,
  'outline':[[-112.0322685,46.5898416],[-112.03258,46.5899644],[-112.0326705,46.5898562],[-112.0323613,46.5897345],[-112.0323382,46.5897512],[-112.0322825,46.5897293],[-112.0322407,46.5897794],[-112.0323007,46.589803],[-112.0322685,46.5898416]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="02000724"; NAME="Temple Emanu-El"; GERS="a1bba443-eab6-4fcb-8560-0017c169fe9c"
ANCHOR_LON=-112.03236787777777; ANCHOR_LAT=46.58981124444445  # sculpt origin (county index.yaml anchor, footprint ring vertex-mean)
PHI_DEG=-29.7  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.2, 0.2, 0.22, 1]; ACCENT=[0.35, 0.2, 0.14, 1]; TEXTURE="stone"
EAVE=9.45; TOTAL=12.4
README=r"""# 02000724 Temple Emanu-El — sculpting candidate (rebuild from scratch)

515 N. Ewing St., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "imposing rectangular structure eighty-five feet by forty feet";
  "distinctive keyhole windows and a subtly pointed arch over the entry";
  "original sanctuary rose to a height of thirty feet".
- "facade is of locally quarried granite trimmed in gray and red sandstone. The sides
  are of porphyry and gray sandstone" (single wall material; trim banding suggests it).
- "asphalt-shingled, hipped roof features a clipped gable end at the rear (east)";
  west front "large, arched entry flanked by buttressed square towers", each tower
  keyhole + rose window on front and outer side.
- Copper onion domes to 70 ft "removed during the historic period" — deliberately NOT
  modeled; flat tower caps as in nomination photos.
- "north and south elevations each contain five bays, separated by squared, decorative
  buttresses"; east concrete-block addition + garage, stuccoed, pre-1953.

## Materials
Granite/porphyry stone texture, sandstone trim, red-brown stained-glass accent,
dark asphalt roof.

## Anchor / footprint
GERS a1bba443-eab6-4fcb-8560-0017c169fe9c, anchor (-112.0323679, 46.5898112) verified.
Frame -29.7 deg (long axis WNW-ESE); footprint local x[-22.57,10.2] y[-7.15,6.68].
Main block + towers west, addition/garage east inside footprint. Heights inferred:
eave 9.45, ridge 12.4, towers 11.9 (30-ft sanctuary + photo proportions; ML 5.88
rejected as eave, flagged).

## Stages / improvements
1. Massing: sanctuary hip roof + clipped gable, twin towers flat caps, east addition.
2. Openings: arched entry/window, keyhole+rose on towers, 5-bay sides x3 levels, dormer.
3. Refinement: side buttresses, sandstone banding/cornices, tower corner buttresses, steps.

## Gaps
Keyhole profile approximated with arch; stained glass flat; Hebrew inscription
(removed 1930s) and cornerstone date not modeled; addition/garage split approximate;
metal rear stair simplified.
"""

B=None
C, edge, walls, band, slab, W, D, stairs, cyl, porch, dormer, chimney = rect_helpers(lambda: B)


MAIN=(-19.5,4.9,-6.1,6.1)     # sanctuary block (text 85x40ft=25.9x12.2)
TW1=(-22.5,-19.5,3.4,6.7); TW2=(-22.5,-19.5,-6.7,-3.4)  # buttressed square towers, west front
ADD=(4.9,10.2,-4.6,1.8)       # east stucco addition + garage (merged footprint)
def stage1():  # massing
    walls(MAIN,0,9.45)
    B.hip(MAIN[0],MAIN[1],MAIN[2],MAIN[3],9.45,12.4,4.5,over=0.4)
    B.gable(1.5,5.1,-6.1,6.1,9.45,12.0,axis="x",over=0.3)  # clipped gable rear (east) approx
    for tw in (TW1,TW2):
        walls(tw,0,11.9); slab((tw[0]-0.2,tw[1]+0.2,tw[2]-0.2,tw[3]+0.2),11.9,12.15,"roof")  # flat caps, domes removed
    walls(ADD,0,4.6); slab((ADD[0]-0.15,ADD[1]+0.15,ADD[2]-0.15,ADD[3]+0.15),4.6,4.85,"roof")
def stage2():  # openings: pointed-arch entry, keyhole+rose towers, 5-bay sides
    D("W",MAIN,0.5,2.0,0.4,4.6,double=True)
    W("W",MAIN,0.5,2.6,4.8,7.8,"arch")            # large arched window above entry
    for tw,side in ((TW1,"N"),(TW2,"S")):
        W("W",tw,0.5,1.15,4.6,8.2,"arch")         # keyhole window (arch approx)
        W("W",tw,0.5,1.35,8.9,10.25,"disc")       # rose above
        W(side,tw,0.5,1.15,4.6,8.2,"arch"); W(side,tw,0.5,1.35,8.9,10.25,"disc")
        W("W",tw,0.5,0.8,1.0,3.2,"arch")
    for face in "NS":                              # five bays each side
        for i in range(5):
            t=0.12+i*0.19
            W(face,MAIN,t,1.25,4.4,8.3,"arch")    # arched second level
            W(face,MAIN,t,1.05,1.2,3.6,"arch")    # first level
            W(face,MAIN,t,0.9,0.25,1.0)           # basement
    dormer("W",MAIN,0.5,1.5,9.5,11.6)             # pediment dormer between towers (approx)
    W("E",ADD,0.3,1.0,1.2,3.2); W("S",ADD,0.5,2.4,0.1,3.0)  # garage opening approx
    D("N",ADD,0.6,1.0,0.1,2.4)
def stage3():  # refinement: buttresses, sandstone banding, tower corner buttresses
    for face in "NS":
        for i in range(6):                         # squared decorative buttresses between bays
            x=MAIN[0]+(MAIN[1]-MAIN[0])*(0.025+i*0.19)
            y=MAIN[3] if face=="N" else MAIN[2]
            B.box("wall",x-0.32,x+0.32,y-0.35,y+0.35,0,8.6)
    band(MAIN,3.85,4.15,"trim",0.08); band(MAIN,8.9,9.45,"trim",0.12)  # sandstone bands/cornice
    for tw in (TW1,TW2):
        band(tw,3.85,4.15,"trim",0.08); band(tw,11.2,11.9,"trim",0.14)
        for (x,y) in [(tw[0],tw[2]),(tw[0],tw[3])]:  # west corner buttresses
            B.box("wall",x-0.45,x+0.25,y-0.35,y+0.35,0,9.5)
    stairs("W",MAIN,0.5,2.6,0.4,3)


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
