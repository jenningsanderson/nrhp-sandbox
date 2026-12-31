#!/usr/bin/env python3
"""Square Schoolhouse (80000305), SR 156 and Ledge Farm Rd., Nottingham.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). c.1850 two-story gable frame schoolhouse 28ft6 x 40ft7, gable facade to Square, three-bay facade centre door + attic window, three bays each side, rear two windows/floor, Greek Revival pilastered doorway with transom/shallow pediment, corner pilasters, wide frieze/cornice, 6/6 sash, granite slab foundation, asphalt roof. Photo 1 viewed.
MATCH: assumptive (nearest <=25m; exact size convergence). Chosen 9c027dc8 v4 score16.8 dist23.2m area105.0, 12.5x8.5m vs nominated 12.37x8.69m (107.6m2) - exact size convergence at SR156/Ledge Farm corner; nearest candidate, assumptive flagged. Others >=112m rejected by distance. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -43.7deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000305"; NAME="Square Schoolhouse"; GERS="9c027dc8-6e31-4025-bde0-22ec19a79fae"
ANG=-43.7; EAVE=6.2; TOTAL=9.1
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.10912015,43.10327095)
FOOTPRINTS=[
 {'gersId': '9c027dc8-6e31-4025-bde0-22ec19a79fae', 'version': 4, 'outline': [[-71.1092112, 43.1032566], [-71.1091349, 43.1032038], [-71.1090291, 43.1032853], [-71.1091054, 43.1033381], [-71.1092112, 43.1032566]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d816f950fdc651c04f0c2483378d45408b96f210fcc651c056e938c8358d4540fdb33055fac651c02bd4e473388d45404a343795fbc651c024f7cf2e3a8d4540d816f950fdc651c04f0c2483378d4540",-71.10912015,43.10327095)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.3,4.3,-6.3,6.3,0,6.2)
    s.roof_gable(-4.3,4.3,-6.3,6.3,6.2,9.1,axis='v',over=0.35)
    s.band(-4.3,4.3,-6.3,6.3,0,0.45,mat='accent',off=0.08)  # granite slab foundation

    F=((-4.3,-6.3),(4.3,-6.3)); Bk=((4.3,6.3),(-4.3,6.3))
    Lf=((-4.3,6.3),(-4.3,-6.3)); Rt=((4.3,-6.3),(4.3,6.3))
    for u in (-2.7,2.7):
        s.win(F,(u+4.3)/8.6,0.95,1.05,3.15); s.win(F,(u+4.3)/8.6,0.95,3.85,5.85)
    s.win(F,0.5,1.9,3.85,5.85); s.win(F,0.5,1.15,0.15,2.85,'door')
    s.win(F,0.5,0.8,6.9,8.15)  # attic gable window
    for t in (0.2,0.5,0.8):
        s.win(Lf,t,0.9,1.05,3.15); s.win(Lf,t,0.9,3.85,5.85)
        s.win(Rt,t,0.9,1.05,3.15); s.win(Rt,t,0.9,3.85,5.85)
    for u in (-2.2,2.2):
        s.win(Bk,(4.3-u)/8.6,0.95,1.05,3.15); s.win(Bk,(4.3-u)/8.6,0.95,3.85,5.85)

    s.band(-4.3,4.3,-6.3,6.3,5.8,6.2,mat='trim',off=0.1)  # wide frieze/cornice
    for u in (-4.3,4.3): s.box(u-0.22,u+0.22,-6.5,-6.1,0.4,5.9,mat='trim')  # corner pilasters
    s.box(-1.05,1.05,-6.62,-6.28,2.9,3.35,mat='trim')  # shallow door pediment
    for u in (-0.85,0.85): s.box(u-0.14,u+0.14,-6.55,-6.28,0.1,2.95,mat='trim')
    s.chimney(0.0,-2.8,8.2,10.0,w=0.8,mat='accent')
    s.steps(F,0.5,w=1.7,top=0.4,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.1m two stories + steep gable from photo proportion; Overture height 5.05m is below eave, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
