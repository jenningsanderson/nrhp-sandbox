#!/usr/bin/env python3
"""Killicut--Way House (89002056), 2 Old House Ln., Nashua.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Killicut-Way House: 1.5-story Cape Cod, wood-shingle walls to near ground over plank exterior, fieldstone foundation obscured, asphalt gable roof, large central brick chimney with projecting top courses, windows/doors close under eaves, small rake/eave projection; south facade 3 bays, central vertical-board door with iron hinges + 4-light transom, 6/6 sash (orig 6/9); lower gable extension projecting rear of west side (borning room/pantry) with single 6/6 gable window; west main elevation 1 window south of projection + 3 attic windows; east gable door + 2 attic windows. Photo 1 south+east viewed.
MATCH: Chosen 59749349 125.5m2 dist21.6m score18.4, 12.4x9.7m main + west rear extension notch matching Cape+extension plan, nearest footprint, no competitor within 259m; 2 Old House Ln convergence by isolation/size/plan. Assumptive, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002056"; NAME="Killicut--Way House"; GERS="59749349-0e05-4136-9c7d-ea4cb01d4155"
ANG=0; EAVE=3.3; TOTAL=7.2
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.5, 0.3, 0.24, 1]; TEXTURE="shingle"  # dark asphalt roof (stage 5)
ANCHOR=(-71.47014875,42.731886383333325)
FOOTPRINTS=[
 {'gersId': '59749349-0e05-4136-9c7d-ea4cb01d4155', 'version': 2, 'outline': [[-71.4701921, 42.7318406], [-71.47004, 42.7318397], [-71.4700391, 42.7319268], [-71.4702147, 42.7319279], [-71.4702151, 42.7318917], [-71.4701915, 42.7318916], [-71.4701921, 42.7318406]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009b159ba017de51c04871e9f3ac5d4540f5f3a62215de51c00db55cecac5d4540d795e01e15de51c0708802c7af5d45404da665ff17de51c0d6c33cd0af5d45407725130118de51c05fdb91a0ae5d4540dcd6169e17de51c0ca1bbb9fae5d45409b159ba017de51c04871e9f3ac5d4540",-71.47014875,42.731886383333325)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-3.5,9.0,-5.2,4.6,0,3.3)  # Cape main, facade south -v
    s.roof_gable(-3.5,9.0,-5.2,4.6,3.3,7.2,axis='u',over=0.22)
    s.walls(-5.4,-3.5,0.6,4.6,0,2.7)  # lower west rear extension
    s.roof_gable(-5.4,-3.5,0.6,4.6,2.7,4.6,axis='v',over=0.2)

    F=((-3.5,-5.2),(9.0,-5.2))
    # stage 5: documented 3-bay south facade -- central door (u=2.75, under
    # the central chimney) flanked symmetrically by one 6/6 sash each side
    s.win(F,(2.75+3.5)/12.5,1.15,0.25,2.75,'door')
    for u in (0.0,5.5): s.win(F,(u+3.5)/12.5,1.0,1.05,2.95)
    E=((9.0,-5.2),(9.0,4.6))
    s.win(E,0.28,1.05,0.25,2.6,'door')
    for t in (0.38,0.62): s.win(E,t,0.85,4.3,5.9)
    W=((-3.5,4.6),(-3.5,-5.2))
    s.win(W,0.78,0.95,1.05,2.9)
    for t in (0.3,0.5,0.7): s.win(W,t,0.8,4.2,5.7)
    for t in (0.22,0.5,0.78): s.win(((9.0,4.6),(-3.5,4.6)),t,0.95,1.05,2.9)
    s.win(((-5.4,0.6),(-5.4,4.6)),0.5,0.9,1.0,2.5)

    s.chimney(2.75,-0.3,6.2,8.0,1.25,mat='accent')  # large central brick chimney
    s.box(2.0,3.5,-5.45,-5.15,2.8,3.05,mat='trim')  # 4-light transom head over central door
    s.steps(F,(2.75+3.5)/12.5,w=1.7,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 7.2m ridge (chimney 8.0m), 1.5-story Cape steep roof from photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
