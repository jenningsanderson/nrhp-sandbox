#!/usr/bin/env python3
"""Grisso, W. E., Mansion (75001573), 612 Hwy. 9E, Seminole.
Evidence: 1926 Spanish-tradition golden-beige brick mansion, bright earth-color tile roof, two-story arched living-room windows, Moorish scalloped arches, portico arches on Corinthian capitals/spiral columns, baroque door moulding, attached garage wing in photo.
MATCH: chosen GERS e4bebe61-7223-4e90-b344-d8cde1ae856f v4, score 17.4, dist 22.6m, area 466.5m2, sources ['Microsoft ML Buildings']. identity_held: nearest 22.6m score 17.4; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=24.5m at 76.4deg, v=19.1m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="75001573"; NAME='Grisso, W. E., Mansion'; GERS="e4bebe61-7223-4e90-b344-d8cde1ae856f"
ANG=76.4; EAVE=7.0; TOTAL=9.4; W=24.5; D=19.1
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.62, 0.36, 0.24, 1]; ACCENT=[0.92, 0.88, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-96.66357041,35.24722473)
FOOTPRINTS=[{'gersId': 'e4bebe61-7223-4e90-b344-d8cde1ae856f', 'version': 4, 'outline': [[-96.6636629, 35.2471756], [-96.6636522, 35.2471754], [-96.6636544, 35.247101], [-96.6634657, 35.2470973], [-96.6634606, 35.247268], [-96.6635062, 35.2472689], [-96.6635037, 35.2473543], [-96.6636576, 35.2473573], [-96.6636629, 35.2471756]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000063c4f473792a58c0412f3773a39f4140c8ba1347792a58c018b08971a39f41402df64d50792a58c08ae76c01a19f414023e1d638762a58c0073763e2a09f4140cfcb7223762a58c075ac527aa69f41405e6cb5e2762a58c0b168df81a69f41409a1139d8762a58c03283424ea99f41407aefb95d792a58c0a3f66c67a99f414063c4f473792a58c0412f3773a39f4140",-96.66357041,35.24722473)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.35)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(F,t,1.05,1.0,3.05)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Lf,t,0.95,1.0,3.05); s.win(Rt,t,0.95,1.0,3.05)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Bk,t,0.95,1.0,3.05)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(F,t,1.05,4.4,6.5)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Lf,t,0.95,4.4,6.5); s.win(Rt,t,0.95,4.4,6.5)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Bk,t,0.95,4.4,6.5)
    # STAGE3 features/materials
    s.box(-W2*0.45,W2*0.15,D2,D2+2.2,3.4,3.7,mat='roof'); [s.column(x,D2+2.0,0,3.4,0.13) for x in (-W2*0.4,-W2*0.22,-W2*0.04,W2*0.12)]; [s.win(F,t,1.5,0.5,6.2) for t in (0.18,0.32)]; s.win(F,0.62,1.8,0.3,3.4,'door'); s.box(W2*0.45,W2,-D2,D2,0,3.6,mat='wall')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.win(F,t,1.65,0.45,6.35,'arch') for t in (0.18,0.32)]
    [s.column(x,D2+2.0,0,3.4,0.19) for x in (-W2*0.4,-W2*0.22,-W2*0.04,W2*0.12)]
    s.box(-W2*0.47,W2*0.17,D2+1.75,D2+2.35,2.85,3.45,mat='trim'); s.win(F,0.85,2.4,0.25,3.1,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.4m from documented storeys + photo proportion; Overture height 3.7829389572143555 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
