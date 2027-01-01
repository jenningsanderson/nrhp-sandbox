#!/usr/bin/env python3
"""Patterson Hospital (95001417), 929 W. Willow Ave., Duncan.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1928 Patterson Hospital, three-story Plains Commercial white modular brick, 35 ft high, 38x100 ft excl. centrally projecting front/rear entrance wings, flat asphalt roof, cast-concrete parapet corbelling, 1/1 windows concrete lug sills (front 4/floor each side of wing), south entry stairs + small portico square brick columns + nameplate, rear ground entry metal awning. Photo viewed: 3-story brick block, regular windows, fire escape rear.
MATCH: Score 39.4 dist 0.6 m area 1243 m2 bbox 57x35 m far exceeds documented 30.5x11.6 m + wings: merged/oversize footprint; documented block modelled inside footprint, footprintProblem merged flagged, identity by point/size of main block.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -3.8deg, u -26.7..30.5 m, v -18.3..17.0 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001417"; NAME="Patterson Hospital"; GERS="d4472b84-ec3d-49a1-ad30-e074b0f444fd"
ANG=-3.79; EAVE=10.7; TOTAL=11.3; W=57.2; D=35.4
U0=-26.70; U1=30.52; V0=-18.33; V1=17.03
WALL=[0.8, 0.74, 0.66, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.45, 0.4, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-97.95944751,34.50122082)
FOOTPRINTS=[
 {'gersId': 'd4472b84-ec3d-49a1-ad30-e074b0f444fd', 'version': 4, 'outline': [[-97.9592795, 34.501366], [-97.9592845, 34.5013043], [-97.9597305, 34.5013288], [-97.9597386, 34.5012276], [-97.9596025, 34.5012201], [-97.959606, 34.5011761], [-97.9595433, 34.5011726], [-97.9595405, 34.5012079], [-97.9594002, 34.5012002], [-97.9594121, 34.5010527], [-97.9591291, 34.5010372], [-97.9591033, 34.5013563], [-97.9592795, 34.501366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000490ed8d5647d58c0c5a9d6c22c404140d2c3d0ea647d58c00eec42bd2a404140529e79396c7d58c07f45c88a2b4041405ded725b6c7d58c021edda39284041403baa9a206a7d58c086ccf0fa27404140e7c2482f6a7d58c0b784d7892640414024264d28697d58c05d537b6c2640414000ac8e1c697d58c0987f999427404140a8b118d0667d58c0d4df015427404140bf380202677d58c04809b07e224041401549055f627d58c02a0aaafc2140414015bfcef2617d58c0601278712c404140490ed8d5647d58c0c5a9d6c22c404140",-97.95944751,34.50122082)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: window grids re-seated on the documented 38x100 ft block
    # and its entrance wings (was floating on the merged-footprint bbox);
    # portico/nameplate on the south wing, corbelled parapet, rear awning.
    s=UVSculptor(PTS,T,_th)
    F1=((-15.2,5.8),(15.2,5.8)); B1=((15.2,-5.8),(-15.2,-5.8))
    Lf1=((-15.2,5.8),(-15.2,-5.8)); Rt1=((15.2,-5.8),(15.2,5.8))
    SW=((3.4,-8.6),(-3.4,-8.6)); RW=((-3.0,8.2),(3.0,8.2))
    s.walls(-15.2,15.2,-5.8,5.8,0,10.7)                       # 100x38 ft block
    s.box(-15.2,15.2,-5.8,5.8,10.7,11.3,mat='trim')           # parapet cap
    s.walls(-3.4,3.4,-8.6,-5.8,0,10.7)                        # south entrance wing
    s.box(-3.4,3.4,-8.6,-5.8,10.7,11.3,mat='trim')
    s.walls(-3.0,3.0,5.8,8.2,0,7.2)                           # rear entrance wing
    s.box(-3.0,3.0,5.8,8.2,7.2,7.55,mat='roof')
    for lvl in (1.6,5.0,8.4):
        for t in (0.07,0.16,0.25,0.34,0.66,0.75,0.84,0.93):   # 4/floor each side
            s.win(B1,t,1.0,lvl,lvl+1.9); s.win(F1,t,1.0,lvl,lvl+1.9)
        for t in (0.2,0.5,0.8):
            s.win(Lf1,t,1.0,lvl,lvl+1.9); s.win(Rt1,t,1.0,lvl,lvl+1.9)
        s.band(-15.2,15.2,-5.8,5.8,lvl-0.16,lvl,mat='trim',off=0.07)  # lug sills
    s.win(SW,0.5,1.7,0.9,3.4,'door')
    for lvl in (5.0,8.4):
        s.win(SW,0.3,0.95,lvl,lvl+1.9); s.win(SW,0.7,0.95,lvl,lvl+1.9)
    s.win(RW,0.5,1.4,0.15,2.9,'door')
    s.roof_shed_v(-2.2,2.2,8.2,9.3,3.25,2.95,over=0.02,mat='accent')  # rear awning
    s.box(-2.6,2.6,-10.3,-8.6,3.55,3.85,mat='trim')           # portico
    s.column(-2.25,-10.0,0.9,3.55,0.28,mat='wall'); s.column(2.25,-10.0,0.9,3.55,0.28,mat='wall')
    s.box(-2.6,2.6,-8.78,-8.58,3.95,4.65,mat='accent')        # nameplate panel
    s.band(-15.2,15.2,-5.8,5.8,10.15,10.7,mat='trim',off=0.12)  # corbelled parapet
    s.brackets(B1,10.15,n=16); s.brackets(F1,10.15,n=16)
    s.band(-15.2,15.2,-5.8,5.8,6.85,7.1,mat='accent',off=0.07)
    for lvl in (3.6,7.0):                                     # rear fire-escape platforms
        s.box(6.0,10.5,5.8,6.9,lvl,lvl+0.14,mat='accent')
        s.rail(((6.0,6.85),(10.5,6.85)),lvl+0.14,lvl+1.05,n=9)
    s.steps(SW,0.5,w=3.2,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.7m/total 11.3m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
