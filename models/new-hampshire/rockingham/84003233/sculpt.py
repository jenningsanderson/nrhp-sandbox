#!/usr/bin/env python3
"""Sanborn Seminary (84003233), 178 Main St., Kingston.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). 1883 High Victorian Gothic, 2.5-story pressed brick/limestone, steep hip roof banded colored slate, central west entry tower above roofline with gabled portico on clustered colonnettes, 2 pointed-arch windows tower 2nd level, facade 2 bays each side of tower (2 pointed windows 1st,3 2nd per bay), limestone water table/sillcourse, corbelled/bracketed cornice, 4 gable dormers front, 3 side/rear. Photo west elevation viewed.
MATCH: Chosen 3cd8e14a name-sim 1.00 'Sanborn Seminary', 484.7m2, dist43.9m (NRHP point offset NE on campus); rejected c791b62f 2846m2 modern school block west and 0d49cf80 Swasey Gymnasium north by name/size. Confident by exact name.
Frame: u width 26m at 86deg, v depth 24m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003233"; NAME="Sanborn Seminary"; GERS="3cd8e14a-08cc-45a7-9ce1-ac5c43b4d5be"
ANG=86; EAVE=10.5; TOTAL=18; W=26; D=24
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-71.053872458, 42.938810725)
FOOTPRINTS=[{'gersId': '3cd8e14a-08cc-45a7-9ce1-ac5c43b4d5be', 'version': 1, 'outline': [[-71.0537475, 42.9389217], [-71.0539573, 42.9389326], [-71.053966, 42.9388423], [-71.0540352, 42.9388459], [-71.0540398, 42.9387984], [-71.0539747, 42.938795], [-71.0539843, 42.938696], [-71.0537734, 42.938685], [-71.0537642, 42.93878], [-71.0537375, 42.9387786], [-71.0537329, 42.938826], [-71.0537567, 42.9388272], [-71.0537475, 42.9389217]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000079af5a9970c351c09b8015962e78454059b8510974c351c0fa1285f12e7845402446cf2d74c351c0fb4c07fc2b7845404d350e5075c351c0e93d3a1a2c784540ac6b596375c351c0c1c4c48b2a784540eed34c5274c351c0fc523f6f2a784540d6bf907a74c351c06971c630277845404399fc0571c351c0751f80d426784540852c66df70c351c0c7116bf1297845406744696f70c351c0a397ace529784540080e1e5c70c351c037514b732b784540371cf1bf70c351c0314c5c7d2b78454079af5a9970c351c09b8015962e784540",-71.053872458,42.938810725)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13,13,-9,8,0,EAVE); s.roof_hip(-13,13,-9,8,EAVE,14.2,5.5,over=0.45)
    s.walls(-2.3,3,8,13.5,0,13.8); s.pyramid(0.35,10.7,3.1,3.2,13.8,17.6)
    s.walls(-2.8,2.5,-11.2,-9,0,7)
    for u in (-10.5,-7,-4.8,5.2,7.5,10.5):
     s.win(((-13,8),(13,8)),(u+13)/26,1.15,2.0,5.2,'gothic'); s.win(((-13,8),(13,8)),(u+13)/26,1.15,6.0,9.4,'gothic')
    for u in (-1.1,1.8): s.win(((-2.3,13.5),(3,13.5)),(u+2.3)/5.3,1.2,6.2,10.2,'gothic')
    s.win(((-2.3,13.5),(3,13.5)),0.5,2.0,0.7,4.6,'door')
    for v in (-6,-2,2,5):
     s.win(((13,8),(13,-9)),(8-v)/17,1.1,2,5.2,'gothic'); s.win(((13,8),(13,-9)),(8-v)/17,1.1,6,9.4,'gothic')
     s.win(((-13,-9),(-13,8)),(v+9)/17,1.1,2,5.2,'gothic'); s.win(((-13,-9),(-13,8)),(v+9)/17,1.1,6,9.4,'gothic')
    for u in (-9.5,-5,6,10): s.dormer(u,7.2,'N',10.2,w=1.5,h=2.0,depth=1.6)
    s.band(-13,13,-9,8,1.15,1.55,mat='trim',off=0.1); s.band(-13,13,-9,8,5.55,5.85,mat='trim',off=0.08)
    s.band(-13,13,-9,8,10.0,10.5,mat='trim',off=0.12); s.brackets(((-13,8.4),(13,8.4)),10.0,n=16)
    s.box(-2.6,3.3,13.5,15.2,4.7,5.0,mat='roof'); s.column(-2.2,14.9,0.7,4.7,0.16); s.column(2.9,14.9,0.7,4.7,0.16)
    s.steps(((-2.3,13.5),(3,13.5)),0.5,w=3.0,top=0.7,n=4); s.cyl(0.35,10.7,0.09,17.6,18.3,mat='trim'); s.chimney(-8,0,12,15.2,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 18m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
