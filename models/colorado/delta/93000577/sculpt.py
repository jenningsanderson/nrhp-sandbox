#!/usr/bin/env python3
"""Delta County Bank Building (93000577), 301 and 305 Main St., Delta, Colorado.
Evidence: NPS Section 7 + Photos viewed: 1892 Romanesque Revival red brick, sandstone accents, prominent square NE corner tower 3 stories pyramid wood-shingle roof on granite column, corner entrance, arched 2nd-story windows (2 east,3 north), dentil/bracket cornices, belt courses.
MATCH: score36.2 dist3.8 margin13.6; 25.3x15.1m two-lot bank block.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.9deg, W=25.3m D=15.1m centred CU=-2.73 CV=-1.51 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000577"; NAME='Delta County Bank Building'; GERS="9407ead1-9e94-4a4f-b1b4-e11a7d88891a"
ANG=0.9; EAVE=8.0; TOTAL=13.0; W=25.3; D=15.1; CU=-2.73; CV=-1.51
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.82, 0.74, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-108.07108703333334,38.74284148333333)
FOOTPRINTS=[
 {'gersId': '9407ead1-9e94-4a4f-b1b4-e11a7d88891a', 'version': 1, 'outline': [[-108.0710252, 38.7428968], [-108.0712605, 38.7428939], [-108.0712623, 38.7427574], [-108.0709714, 38.742761], [-108.0709782, 38.7428702], [-108.0710246, 38.7428696], [-108.0710252, 38.7428968]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000047cc47ad8b045bc0ca260a3e175f4340c83f33888f045bc0ee72b625175f434004fcbf8f8f045bc056eeaaac125f4340e37ca0cb8a045bc044dfddca125f4340a7ee25e88a045bc02416e75e165f4340898dc3aa8b045bc0a798de59165f434047cc47ad8b045bc0ca260a3e175f4340",-108.07108703333334,38.74284148333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)
    s.walls(CU+W2-5.2,CU+W2+0.4,CV+D2-5.2,CV+D2+0.4,0,10.6)
    s.pyramid(CU+W2-2.4,CV+D2-2.4,3.1,3.1,10.6,13.0)
    # STAGE2 openings/features
    for t in (0.28,0.72):
        s.win(F,t,1.9,4.6,7.4,'arch'); s.win(F,t,2.2,0.6,3.6)
    s.win(F,0.5,1.6,0.4,3.4,'door')
    for t in (0.22,0.5,0.78):
        s.win(Rt,t,1.8,4.6,7.4,'arch')
    for t in (0.18,0.38,0.62,0.82):
        s.win(Rt,t,1.3,0.9,3.6)
    for t in (0.3,0.6):
        s.win(Lf,t,1.3,1.2,3.6); s.win(Lf,t,1.3,4.8,7.2)
        s.win(Bk,t,1.3,1.2,3.6); s.win(Bk,t,1.3,4.8,7.2)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.55,8.0,mat='trim',off=0.14)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.05,4.3,mat='trim',off=0.09)
    s.column(CU+W2+0.2,CV+D2+0.2,0,3.8,0.28)
    s.win(F,0.93,1.1,5.0,7.2); s.win(Rt,0.93,1.1,5.0,7.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m two stories, total 13.0m tower pyramid, from photo proportion; no Overture height.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
