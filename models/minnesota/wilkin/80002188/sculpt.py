#!/usr/bin/env python3
"""Wolverton Public School (80002188), N. 1st St., Wolverton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
Wolverton School: two-story buff-brick, two rectangular wings (north 1906, south 1917) joined by recessed central hall, both wings hipped roofs (old medium hip, new low pyramidal), crosswise gable connecting wing roofs, front double doorway with arched window above, double-sash windows (old wing with transoms), stone sills/brick lintels, stone vs concrete foundations (photo: tall chimney, regular classroom windows).
MATCH: Point-in GERS af6c9c2b score90 area401m2 bbox16.0x24.9m; margin 80.1.
Chosen GERS af6c9c2b-0672-4ee8-89d8-da91badfdac5 v2 score 90.0 dist 0.0m area 401.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 24.9m at 90deg, v depth 16.0m, front facade at +v, centre offset (0.0,-0.0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002188"; NAME='Wolverton Public School'; GERS="af6c9c2b-0672-4ee8-89d8-da91badfdac5"
ANG=90; EAVE=8.2; TOTAL=11.0; W=24.9; D=16.0; CU=0.0; CV=-0.0
WALL=[0.76, 0.62, 0.42, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-96.73547450,46.56533550)
FOOTPRINTS=[
 {'gersId': 'af6c9c2b-0672-4ee8-89d8-da91badfdac5', 'version': 2, 'outline': [[-96.735579, 46.565448], [-96.735579, 46.565223], [-96.73537, 46.565223], [-96.73537, 46.565448], [-96.735579, 46.565448]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f627f1b9132f58c058cb9d9960484740f627f1b9132f58c038f92d3a59484740691d554d102f58c038f92d3a59484740691d554d102f58c058cb9d9960484740f627f1b9132f58c058cb9d9960484740",-96.73547450,46.56533550)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    # two wings along u, recessed centre
    s.walls(U0,U0+9.5,V0,V1,0,EAVE); s.roof_hip(U0,U0+9.5,V0,V1,EAVE,TOTAL,inset=3.2,over=0.4)
    s.walls(U1-9.5,U1,V0,V1,0,EAVE); s.pyramid(U1-4.75,0,5.1,(V1-V0)/2+0.35,EAVE,TOTAL-1.1)
    s.walls(U0+9.5,U1-9.5,V0+1.2,V1-1.2,0,EAVE-0.6)
    s.roof_gable(U0+8,U1-8,V0+1.2,V1-1.2,EAVE-0.6,TOTAL-0.7,axis='v',over=0.3)
    for t in (0.1,0.22,0.34,0.66,0.78,0.9):
        s.win(F,t,1.25,1.3,3.7); s.win(F,t,1.25,4.9,7.5)
        s.win(Bk,t,1.25,1.3,3.7); s.win(Bk,t,1.25,4.9,7.5)
    s.win(F,0.5,1.8,0.2,3.3,'door'); s.win(F,0.5,1.4,4.6,7.2,'arch')
    for seg in (Lf,Rt):
        for t in (0.3,0.55,0.8):
            s.win(seg,t,1.2,1.3,3.7); s.win(seg,t,1.2,4.9,7.5)
    s.chimney(U1-3.0,-2.5,9.2,12.2,0.95)
    s.band(U0,U1,V0,V1,0,0.9,mat='trim',off=0.07)
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.0m from nomination storeys/form + photo proportion; Overture height 9.018915176391602 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
