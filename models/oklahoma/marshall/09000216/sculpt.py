#!/usr/bin/env python3
"""United States Post Office Madill (09000216), 223 W. Lille Blvd., Madill.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1938-40 US Post Office Madill: 1.5-story Colonial Revival + basement, buff brick, hipped roof front/lobby giving way to flat rear, copper-plated louvered chimney at each ridge end (green oxidation), square plan + rear loading dock, semi-elliptical arched windows, dentiled cornice brickwork, symmetrical north front: two large windows flanking central glazed double doors with sidelights/transom, tapered stair (3 wide + platform + 5 steps). Photos 1-2 viewed: front/side, later canopy addition at side entrance not modelled as historic.
MATCH: nearest candidates 1540m2 (18.3m) and 1792m2 (25.7m) contradict square plan; 358.3m2 candidate at 27.2m SE chosen by size convergence, identity_held (no name evidence). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -12deg from east; model rect u[-9.5,9.5] v[-12.3,12.3] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000216"; NAME='United States Post Office Madill'; GERS="441552c9-17f2-410c-9814-c54bc25440b6"
ANG=-12; EAVE=4.9; TOTAL=7.6
U0,U1,V0,V1=-9.5,9.5,-12.3,12.3
WALL=[0.8, 0.68, 0.52, 1]; ROOF=[0.44, 0.4, 0.37, 1]; ACCENT=[0.35, 0.48, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-96.77283325,34.09017624)
FOOTPRINTS=[
 {'gersId': '441552c9-17f2-410c-9814-c54bc25440b6', 'version': 4, 'outline': [[-96.7728324, 34.0900881], [-96.7728182, 34.0901468], [-96.7727382, 34.0901336], [-96.7727002, 34.0902917], [-96.7728988, 34.0903245], [-96.7729358, 34.0901707], [-96.7728636, 34.0901588], [-96.7728788, 34.0900957], [-96.7728324, 34.0900881]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000082d20616763158c020a1c101880b41403bb077da753158c066eb2aee890b4140ad57ec8a743158c0a822707f890b414036278aeb733158c0d54cadad8e0b41408747872c773158c087c3d2c08f0b414016bab7c7773158c05ac7a7b68a0b41403491e398763158c02ab9d4528a0b41406471a4d8763158c04f818241880b414082d20616763158c020a1c101880b4140",-96.77283325,34.09017624)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,0,V1,EAVE,TOTAL,4.2,over=0.4)  # hipped front (north +v)
    s.box(U0,U1,V0,0,EAVE,EAVE+0.3,mat='roof')  # flat rear
    s.box(-4,4,V0-3.0,V0,0,3.2,mat='wall')  # rear loading dock
    s.win(F,0.24,2.7,1.3,4.2,'arch'); s.win(F,0.76,2.7,1.3,4.2,'arch')  # two large front windows
    s.win(F,0.5,2.2,0.7,3.9,'arch')  # central entrance
    [s.win(Lf,t,1.7,1.4,4.1,'arch') for t in (0.25,0.5,0.75)]
    [s.win(Rt,t,1.7,1.4,4.1,'arch') for t in (0.25,0.5,0.75)]
    [s.win(Bk,t,1.5,1.5,4.0,'arch') for t in (0.2,0.8)]
    s.chimney(-7.2,6.0,5.6,8.6,1.05,mat='accent'); s.chimney(7.2,6.0,5.6,8.6,1.05,mat='accent')  # copper ridge chimneys
    s.band(U0,U1,V0,V1,4.55,4.9,mat='trim',off=0.1)  # dentiled cornice
    s.steps(F,0.5,w=4.2,top=0.75,n=5)  # tapered entrance stair
    s.box(-2.6,2.6,V1,V1+1.6,0,0.35,mat='trim')  # entrance platform
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 7.6m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
