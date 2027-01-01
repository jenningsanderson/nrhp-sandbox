#!/usr/bin/env python3
"""Dawson Carnegie Library (85001770), 677 Pine St., Dawson, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1917-18 one-story Classical Revival Carnegie library, hipped asphalt roof, brown brick with gray limestone trim, seven-bay main facade, central pediment on limestone Ionic columns, recessed double-leaf entrance with transom/sidelights, rectangular windows between brick pilasters, raised basement windows. Front north (photo looking south).
MATCH: score 35.4 dist 4.6m, margin 11.8; 23.2x11.0m fits seven-bay library. Identity confident (nearest, road/address convergence). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 23.2m, v north depth 11.0m, rooted in Overture footprint bbox 23.2x11.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001770"; NAME='Dawson Carnegie Library'; GERS="cd9c7dc7-2792-4096-b4cb-a7fa207dcb25"
ANG=0.0; EAVE=4.6; TOTAL=6.8; W=23.21; D=10.99
U0=-11.61; U1=11.61; V0=-5.49; V1=5.49
WALL=[0.62, 0.48, 0.36, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.05568945,44.92870150)
FOOTPRINTS=[
 {'gersId': 'cd9c7dc7-2792-4096-b4cb-a7fa207dcb25', 'version': 4, 'outline': [[-96.0558367, 44.9286552], [-96.0555444, 44.9286518], [-96.0555422, 44.9287478], [-96.0558345, 44.9287512], [-96.0558367, 44.9286552]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a91a18d4920358c053a1702cde764640765e190a8e0358c08e2feb0fde7646401123df008e0358c0b09d3935e176464044dfddca920358c0750fbf51e1764640a91a18d4920358c053a1702cde764640",-96.05568945,44.92870150)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.0,over=0.45)
    # STAGE2 openings/features
    Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0)); Ef=((U1,V0),(U1,V1)); Wf=((U0,V1),(U0,V0))
    for i in range(7):
     t=(i+0.5)/7
     if i!=3: s.win(Nf,t,1.15,1.5,3.9)
     s.win(Sf,t,1.15,1.5,3.9)
    s.win(Nf,0.5,1.9,0.7,3.9,'door')
    for f in (Ef,Wf):
     for t in (0.3,0.7): s.win(f,t,1.1,1.5,3.9)
    # STAGE3 materials/refinement
    for u in (-1.9,1.9): s.column(u,V1+0.85,0.6,4.7,0.24,mat='trim')
    s.prism([(-3.2,V1+1.15),(3.2,V1+1.15),(0,V1+1.15)],4.7,6.0,mat='wall',cap='trim')
    s.box(-3.3,3.3,V1,V1+1.2,4.45,4.75,mat='trim')
    s.band(U0,U1,V0,V1,4.25,4.55,mat='trim',off=0.08)
    s.steps(((U1,V1),(U0,V1)),0.5,w=2.6,top=0.65,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
