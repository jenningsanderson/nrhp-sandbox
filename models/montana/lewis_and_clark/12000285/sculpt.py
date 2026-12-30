#!/usr/bin/env python3
"""Bespoke rebuild: Unemployment Compensation Commission Building, Helena (12000285). TEXT-ONLY, 5-story L curtain wall + 1974 west wing + east tower. Footprint L x[-18.25,33.78] y[-14.28,14.09]. ML height 11.88 rejected vs 5-story text."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import rect_helpers, ModelSpec, write_model, run_rect_stages
import footprints
FOOTPRINTS=[
 {'gersId':'a13e1528-10d5-4d05-9ab1-c73e9154f919','version':2,
  'outline':[[-112.0173065,46.5847616],[-112.0174516,46.5847618],[-112.0174526,46.5845643],[-112.0174016,46.5845642],[-112.0174016,46.5845362],[-112.0173831,46.5845363],[-112.0172368,46.5845373],[-112.017237,46.5846275],[-112.016774,46.5846281],[-112.0167742,46.5846897],[-112.0167726,46.584792],[-112.0172496,46.5847928],[-112.0172496,46.5847615],[-112.0173065,46.5847616]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="12000285"; NAME="Unemployment Compensation Commission Building"; GERS="a13e1528-10d5-4d05-9ab1-c73e9154f919"
ANCHOR_LON=-112.01721409285713; ANCHOR_LAT=46.58466535  # sculpt origin (county index.yaml anchor, footprint ring vertex-mean)
PHI_DEG=0  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.62, 0.6, 0.56, 1]; ROOF=[0.3, 0.3, 0.3, 1]; ACCENT=[0.16, 0.24, 0.3, 1]; TEXTURE="ashlar"
EAVE=17.9; TOTAL=20.6
README=r"""# 12000285 Unemployment Compensation Commission Building — sculpting candidate

1315 Lockey Ave., Helena (Walt Sullivan Building). Candidate only; index untouched.
TEXT-ONLY: no Photos PDF in cache; bay counts/colours/proportions inferred from
Section 7 narrative + footprint. Provisional/low-confidence match (name agrees).

## Evidence (index.yaml + old docstring)
- "five-story L-shaped" building, originally rectangular, 1974 west wing;
  "corrugated aluminum panels, and corrugated aluminum vertical louvers";
  "concrete foundation and a flat, built-up roof".
- "heavy cornice projects above the original curtain wall building";
  "vertical tower... anchors the east end", rises ~one story above; continuous vertical
  ribbon of fixed lights near northern edge of tower east face; name lettering on tower
  north wall (blank panel modeled, lettering omitted).
- North ground central recessed; "vertical corrugated aluminum panels separate the
  three bays of ribbon windows on each floor"; "wide, solid aggregate band... separates
  each floor"; south louvers cover each floor of curtain wall; west 3 long bays +
  short bay, wide pilaster, covered SW entry projecting beyond footprint.

## Materials
Aggregate/concrete ashlar-textured wall, light aluminium trim/cornice/fins, dark
blue-grey curtain-wall glass accent, grey flat roof.

## Anchor / footprint
GERS a13e1528-10d5-4d05-9ab1-c73e9154f919, anchor (-112.0172141, 46.5846654) verified.
Axis-aligned L footprint 52.0x28.4 m x[-18.25,33.78] y[-14.28,14.09] matches text L.
Tower built slightly proud east (x to 34.6) and covered entry proud south, per text.
Heights: cornice 17.9 (5 stories), tower 20.6 (+~1 story); Overture ML 11.88 rejected
vs 5-story text, flagged. Grade slope (west/south reveal) not modeled; flat datum.

## Stages / improvements
1. Massing: east block, west wing, south projection, tower, cornice.
2. Openings: ribbon windows, spandrel bands, south glass, entries, tower ribbon/panel.
3. Refinement: corrugated fins, south louver fins, west pilaster, coping, entry canopy.

## Gaps
Text-only inference throughout; louver zigzag simplified to vertical fins; exact entry
locations inferred; OCR of Section 7 partly garbled in cache per index.
"""

B=None
C, edge, walls, band, slab, W, D, stairs, cyl, porch, dormer, chimney = rect_helpers(lambda: B)


EAST=(-1.75,33.7,-4.15,14.05)   # original block (east), north+east primary
WEST=(-18.2,-1.75,-11.2,10.65)  # 1974 west wing
PROJ=(-14.35,-1.75,-14.28,-11.2) # south projection of west wing
TOWER=(29.5,34.6,-1.0,9.0)      # east circulation tower, proud east (flagged)
FL=3.58                          # floor height, 5 stories to 17.9 cornice
def stage1():  # massing: L blocks, tower, flat roofs, heavy cornice
    walls(EAST,0,17.9); slab((EAST[0],EAST[1],EAST[2],EAST[3]),17.9,18.05,"roof")
    walls(WEST,0,17.9); slab((WEST[0],WEST[1],WEST[2],WEST[3]),17.9,18.05,"roof")
    walls(PROJ,0,14.3); slab((PROJ[0],PROJ[1],PROJ[2],PROJ[3]),14.3,14.45,"roof")
    walls(TOWER,0,20.6); slab((TOWER[0],TOWER[1],TOWER[2],TOWER[3]),20.6,20.75,"roof")
    band(EAST,17.35,17.95,"trim",0.35); band(WEST,17.35,17.95,"trim",0.35)  # heavy projecting cornice
def ribbon(face,r,t0,t1,floors=range(5)):
    for f in floors:
        W(face,r,(t0+t1)/2,(t1-t0)*abs((r[1]-r[0]) if face in "SN" else (r[3]-r[2])),
          f*FL+1.15,f*FL+2.75,mull=4)
def stage2():  # openings: ribbon windows, aggregate bands, louvers south, entries, tower ribbon
    for f in range(5):  # aggregate spandrel bands between floors
        band(EAST,f*FL+2.85,f*FL+3.58,"trim",0.05); band(WEST,f*FL+2.85,f*FL+3.58,"trim",0.05)
    ribbon("N",EAST,0.06,0.82); ribbon("N",WEST,0.08,0.92)
    ribbon("W",WEST,0.15,0.9); ribbon("E",PROJ,0.15,0.85,floors=range(4))
    for f in range(1,5):  # south curtain wall behind vertical louvers (upper 4)
        W("S",EAST,0.45,26.0,f*FL+1.15,f*FL+2.75,mull=8)
    D("N",WEST,0.5,2.2,0.1,3.4,double=True)     # 1974 wing entry, full-height glass
    D("N",EAST,0.35,2.0,0.1,3.0,double=True)    # recessed north ground entry (flush approx)
    D("S",PROJ,0.5,1.8,0.1,2.9,double=True)     # covered SW entry
    W("E",TOWER,0.82,1.1,0.6,19.6,mull=1)       # continuous vertical ribbon, tower east near north edge
    slab((TOWER[0],TOWER[1],TOWER[3],TOWER[3]+0.12),16.5,19.5,"trim")  # blank name panel, north tower wall
def stage3():  # refinement: corrugated panel fins, south louvers, pilasters, coping
    for i in range(15):  # vertical corrugated panels separating north ribbon bays
        x=-17.5+i*3.4
        if x<32: B.box("trim",x,x+0.28,10.6,10.85,0,17.35) if x<-1.75 else B.box("trim",x,x+0.28,14.0,14.25,0,17.35)
    for i in range(30):  # south vertical aluminum louvers (zigzag simplified to fins)
        x=0.5+i*1.05; B.box("trim",x,x+0.16,-4.55,-4.18,FL,17.35)
    B.box("trim",-18.45,-18.2,-2.0,2.0,0,17.9)  # wide solid pilaster, west
    band(PROJ,13.8,14.35,"trim",0.25)           # cornice extension + coping, south projection
    slab((-15.6,-11.2,-15.4,-14.28),3.3,3.5,"roof")  # covered entry corrugated roof, proud (text)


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
