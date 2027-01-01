#!/usr/bin/env python3
"""Hominy Armory (94000482), 201 N. Regan St., Hominy.
Evidence read/viewed: Section 7 + photo: Hominy Armory WPA 1935-37 single-story randomly laid rusticated sandstone, rolled asphalt roofs concrete coping, barrel-roofed drill hall axis parallel N Regan + flat-roofed admin/garage east, projecting pediment portal with eagle bas-relief + National Guard Armory plaque + Thunderbird sign, pediment pilasters, groups of four elongated windows flanking portal, south four garage doors + drill hall overhead door with crossed-rifles relief, curving parapet + flat-topped piers.
MATCH: score 90 point-in-footprint area 1538.9m2 extents 42.2x37.6m, margin 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 42.2m at 179.3deg, v depth 37.6m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="94000482"; NAME='Hominy Armory'; GERS="99fbe882-3ac6-44d8-af14-aae624644aa2"
ANG=179.3; EAVE=6.2; TOTAL=9.0; W=42.2; D=37.6
WALL=[0.72, 0.63, 0.5, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.39577206,36.41700761)
FOOTPRINTS=[
 {'gersId': '99fbe882-3ac6-44d8-af14-aae624644aa2', 'version': 4, 'outline': [[-96.3960348, 36.4171238], [-96.3960397, 36.4167841], [-96.3955851, 36.4167798], [-96.395581, 36.4170613], [-96.3955649, 36.4170611], [-96.3955641, 36.4171194], [-96.3960348, 36.4171238]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000fc8458a2581958c00eb10b5064354240bbdae5b6581958c0147f6f2e593542403cd22a44511958c014515d0a59354240d17af832511958c0b0f6c14362354240833c71ef501958c08677144262354240303e16ec501958c079c3222b64354240fc8458a2581958c00eb10b5064354240",-96.39577206,36.41700761)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE,mat='roof')  # flat admin roof/coping
    s.roof_gable(-W2,-W2+19,-D2,D2,EAVE,TOTAL,axis='v',over=0.3)  # barrel drill hall (gable approx)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.143, 0.286, 0.429, 0.571, 0.714, 0.857): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.143, 0.286, 0.429, 0.571, 0.714, 0.857): s.win(Bk,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-2.2,2.2,-D2-0.8,-D2,0,8.0,mat='wall')  # pediment portal (simplified pediment)
    s.box(-1.4,1.4,-D2-0.95,-D2-0.8,5.6,6.8,mat='accent')  # eagle/plaque relief band
    for u in (-W2+1.2,-5.5,5.5,W2-1.2): s.box(u-0.7,u+0.7,-D2-0.35,-D2,0,7.4,mat='wall')  # pediment pilasters/piers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination stories/dimensions + photo proportion; Overture height 5.293242454528809 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
