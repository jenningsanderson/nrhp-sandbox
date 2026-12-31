#!/usr/bin/env python3
"""Stockbrands and Kemmerer Department Store (85003146), 100 E. Rutledge, Yates Center.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1904 two-story red-brick commercial building SE corner Main/Rutledge, diagonal NW corner entrance, ~75ft EW x150ft NS, north+west fronts brick/stone trim, 1st plate-glass display windows+transoms in cast-iron frame: 5 bays north (4 display, easternmost 2 doorways), west 5 display bays then 50ft plain brick then 25ft south section doorway between displays; 2nd round-arched 1/1 windows clustered/single stone crowns+stringcourse, corbelled brick cornice/parapet, flat roof, rear S/E rough sandstone. Photo north/west viewed, sign band 'LIGHT HARDWARE COMPANY' (lettering not modelled).
MATCH: Chosen GERS score 90.0 point-in-footprint dist 0 area 859.5m2 margin 52.8 over eastern neighbour 9a32a584 sharing east wall (adjacent building, rejected); footprint 21.6EWx40.9NS with diagonal NW corner cut matching nomination vs stated 75x150ft approx. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u=EW width 21.6m, v=NS depth 40.9m (footprint axes ~cardinal, angle 0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003146"; NAME="Stockbrands and Kemmerer Department Store"; GERS="030c6725-cc92-4dd9-ab09-d807407e92f1"
ANG=0.0; EAVE=9.6; TOTAL=10.1; W=21.6; D=40.9
WALL=[0.56, 0.28, 0.21, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.2, 0.23, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-95.73221658,37.88110424)
FOOTPRINTS=[
 {'gersId': '030c6725-cc92-4dd9-ab09-d807407e92f1', 'version': 1, 'outline': [[-95.7323233, 37.880891], [-95.7320829, 37.8808885], [-95.7320771, 37.8812568], [-95.7322817, 37.8812587], [-95.7323179, 37.8812262], [-95.7323233, 37.880891]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000053e68b62deee57c09d2b4a09c1f042407e5d3c72daee57c0147651f4c0f04240a2a9e859daee57c056b0d705cdf04240653d10b4ddee57c061e8c715cdf04240a0b1e54bdeee57c06eb02605ccf0424053e68b62deee57c09d2b4a09c1f04240",-95.73221658,37.88110424)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); Wf=((-W2,-D2),(-W2,D2)); E=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # footprint polygon with diagonal NW corner (u=EW, v=NS)
    PTS2=[(-W2,-D2),(W2,-D2),(W2,D2),(-W2+3.9,D2),(-W2,D2-3.6)]
    s.prism(PTS2,0,EAVE,mat='wall',cap='roof')
    # Stage 2: openings/features
    north=((-W2+3.9,D2),(W2,D2)); diag=((-W2,D2-3.6),(-W2+3.9,D2)); west=((-W2,-D2),(-W2,D2-3.6))
    s.win(diag,0.5,1.8,0.1,3.9,'door'); s.win(diag,0.5,1.2,6.0,8.7,'arch')
    for t in (0.14,0.36,0.58,0.80): s.win(north,t,3.1,0.55,4.3)
    s.win(north,0.95,1.1,0.1,3.6,'door')
    for t in (0.10,0.24,0.38,0.52,0.66,0.80,0.93): s.win(north,t,1.15,6.0,8.7,'arch')
    for t in (0.93,0.845,0.76,0.675,0.59): s.win(west,t,3.0,0.55,4.3)  # five west display bays (north end)
    s.win(west,0.10,1.2,0.1,3.6,'door'); s.win(west,0.035,2.2,0.55,4.3); s.win(west,0.17,2.2,0.55,4.3)
    for t in (0.97,0.90,0.83,0.76,0.69,0.62,0.55,0.13,0.06): s.win(west,t,1.15,6.0,8.7,'arch')
    for t in (0.25,0.5,0.75):
        s.win(E,t,1.0,6.0,8.4,'arch'); s.win(S,t,1.0,6.0,8.4,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,8.75,9.05,mat='trim',off=0.09)  # stone stringcourse over arches (approx on diagonal)
    s.band(-W2,W2,-D2,D2,9.25,EAVE,mat='wall',off=0.14)  # corbelled brick cornice/parapet
    s.box(-W2+3.9,W2,D2,D2+0.10,4.45,5.35,mat='trim')  # north sign band, lettering not modelled
    s.box(-W2-0.10,-W2,-D2+18,D2-3.6,4.45,5.35,mat='trim')  # west sign band
    s.box(-W2+0.3,W2-0.3,-D2+0.3,D2-0.3,EAVE,EAVE+0.18,mat='roof')  # flat roof behind parapet
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 10.1m from nomination dimensions/form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
