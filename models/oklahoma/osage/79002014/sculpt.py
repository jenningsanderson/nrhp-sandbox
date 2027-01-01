#!/usr/bin/env python3
"""Blacksmith's House (79002014), 210 W. Main St., Pawhuska.
Evidence read/viewed: Section 7 + photo: 1872 Blacksmith's House, oldest in Pawhuska, sandstone blocks varying shapes/sizes, front two-story central entrance window either side, three second-story windows half hidden by sloping roof eave, chimney at each end serving fireplace, one-story native stone room at back, new roof after 1973 fire.
MATCH: score 38.6 dist 1.4m area 160.5m2 extents 13.8x11.7m, margin 10.5. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.8m at 84.7deg, v depth 11.7m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="79002014"; NAME="Blacksmith's House"; GERS="e9856cdc-a21b-4154-b03c-4d9514deac5d"
ANG=84.7; EAVE=5.2; TOTAL=7.4; W=13.8; D=11.7
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.34231844,36.66326366)
FOOTPRINTS=[
 {'gersId': 'e9856cdc-a21b-4154-b03c-4d9514deac5d', 'version': 4, 'outline': [[-96.3423762, 36.663218], [-96.3422459, 36.6632084], [-96.3422318, 36.6633322], [-96.3423621, 36.6633417], [-96.3423762, 36.663218]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000717bdd7de91558c02c0fd253e45442402aec585be71558c05c374a03e4544240ad293520e71558c01eb1cc11e8544240f4b8b942e91558c059c97d61e8544240717bdd7de91558c02c0fd253e4544240",-96.34231844,36.66326366)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,0.95,2.40,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Lf,t,0.95,0.95,2.40,'rect'); s.win(Rt,t,0.95,0.95,2.40,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,2.40,'rect')
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,3.55,4.75,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Lf,t,0.95,3.55,4.75,'rect'); s.win(Rt,t,0.95,3.55,4.75,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,3.55,4.75,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.walls(-W2+2,W2-2,D2,D2+3.2,0,3.0); s.roof_shed_v(-W2+2,W2-2,D2,D2+3.2,3.6,3.0,over=0.2)  # one-story rear stone room
    s.chimney(-W2+0.6,0,6.2,8.2,0.85); s.chimney(W2-0.6,0,6.2,8.2,0.85)  # end chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.4m from nomination stories/dimensions + photo proportion; Overture height 2.5797202587127686 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
