#!/usr/bin/env python3
"""Merrill's Store (72000688), Jackson and Lexington Sts., Carrollton.
Evidence: 2-story common-bond brick store ~24 ft frontage x ~90 ft depth; facade 3 sets of double doorways (center stepped), tin sidewalk roof/awning on 4 chamfered wood posts, 2nd-floor pair of windows with arched voussoir headers, brick corbels/molding/recessed panels/dentiled cornice raised parapet; east side window+door 1st, 5 windows 2nd (rear 2 bricked); west side windows + large transomed loading doorway, 5 symmetric 9/6 windows 2nd; rear door each level, 2 windows flanking upper door, iron grille vent, anchor irons; 2 side chimneys. Text+Photos PDF read/viewed.
MATCH: 35d230dd score 43.5, 13.7 m, named 'Merrill Museum' name-sim 0.69; outline 9.8x28.0 m matches 7.3x27.4 m store + sidewalk awning.
Frame: u width 7.3m at 0deg, v depth 27.4m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000688"; NAME="Merrill's Store"; GERS="35d230dd-b135-48f1-9202-c7bcd2deb562"
ANG=0; EAVE=7.4; TOTAL=8.2; W=7.3; D=27.4
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.5, 0.5, 0.52, 1]; ACCENT=[0.17, 0.21, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-89.9194536,33.5073188)
FOOTPRINTS=[
 {'gersId': '35d230dd-b135-48f1-9202-c7bcd2deb562', 'version': 2, 'outline': [[-89.9194036, 33.5074455], [-89.9195061, 33.5074448], [-89.9195036, 33.5071921], [-89.919401, 33.5071928], [-89.9194036, 33.5074455]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c7743282d77a56c04e8061f9f3c040403efe1c30d97a56c03c4382f3f3c0404079a3a025d97a56c01025b5abebc0404038ba4a77d77a56c0226294b1ebc04040c7743282d77a56c04e8061f9f3c04040",-89.9194536,33.5073188)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (north facade at +v)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.band(-W2,W2,-D2,D2,EAVE,TOTAL,mat='wall')  # parapet perimeter only
    s.box(-W2+0.4,W2-0.4,-D2+0.4,D2-0.4,TOTAL-0.5,TOTAL-0.3,mat='roof')  # flat roof hidden
    s.box(-W2-0.15,W2+0.15,D2-0.1,D2+0.25,EAVE,TOTAL+0.55,mat='wall')  # raised front parapet
    s.box(-1.6,1.6,D2-0.1,D2+0.3,TOTAL+0.55,TOTAL+1.05,mat='wall')  # stepped center
    # Openings/features
    for t in (0.18,0.5,0.82): s.win(F,t,1.7,0.1,3.1,'door')
    s.win(F,0.3,1.05,4.4,6.9,'arch'); s.win(F,0.7,1.05,4.4,6.9,'arch')
    for t in (0.14,0.32,0.5): s.win(Rt,t,1.0,4.4,6.8)  # east 2nd floor
    for t in (0.68,0.86): s.win(Rt,t,1.0,4.4,6.8,mat='wall')  # rear pair bricked up
    s.win(Rt,0.82,1.1,0.1,2.9,'door'); s.win(Rt,0.6,1.0,1.1,3.0)
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(Lf,t,1.0,4.4,6.8)  # west 5 symmetric 9/6
    s.win(Lf,0.3,2.2,0.1,3.4,'door')  # west transomed loading doorway
    s.win(Lf,0.3,2.2,3.45,3.85)
    s.win(Bk,0.5,1.3,0.1,2.9,'door'); s.win(Bk,0.5,1.3,4.2,6.6,'door')
    s.win(Bk,0.18,1.0,4.4,6.8); s.win(Bk,0.82,1.0,4.4,6.8); s.win(Bk,0.5,0.8,7.3,8.0,'disc')
    # Features/materials (stage-5)
    s.roof_shed_v(-W2-0.4,W2+0.4,D2,D2+2.3,3.85,3.35,mat='roof')  # tin awning
    for u in (-W2+0.3,-W2/3,W2/3,W2-0.3):  # 4 chamfered posts
        s.box(u-0.1,u+0.1,D2+1.95,D2+2.15,0,3.4,mat='trim')
    s.band(-W2,W2,-D2,D2,7.05,7.4,mat='trim')  # dentiled cornice
    s.brackets(((-W2,D2+0.28),(W2,D2+0.28)),7.05,n=13)  # brick corbels
    for u in (-2.4,0,2.4): s.box(u-0.85,u+0.85,D2+0.24,D2+0.34,EAVE+0.15,TOTAL+0.4,mat='trim')  # recessed panels
    for seg in (Lf,Rt):
        for t in (0.25,0.75): s.win(seg,t,0.45,6.9,7.35,'disc')  # anchor irons
    s.chimney(-W2-0.35,2,5.5,9.3,0.95); s.chimney(W2+0.35,-4,5.5,9.3,0.95)
    s.steps(F,0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
