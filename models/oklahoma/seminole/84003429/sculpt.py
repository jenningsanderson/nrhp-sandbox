#!/usr/bin/env python3
"""Seminole County Courthouse (84003429), S. Wewoka St., Wewoka.
Evidence: 1927 two-story red brick courthouse, stone detailing, six Ionic columns alternating five central window bays supporting stone entablature/frieze inscription, frilled cornice, stone entrance frame, medallions, narrow crosshatched-stone side windows, 1939 WPA south addition, partial attic.
MATCH: chosen GERS eeab38fb-47fe-420e-98ee-2216dfd8f172 v2, score 64.3, dist 0.2m, area 1370.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. awaiting judge; name-similarity match.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=55.4m at -90.0deg, v=24.7m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="84003429"; NAME='Seminole County Courthouse'; GERS="eeab38fb-47fe-420e-98ee-2216dfd8f172"
ANG=-90.0; EAVE=8.8; TOTAL=10.0; W=55.4; D=24.7
WALL=[0.46, 0.25, 0.2, 1]; ROOF=[0.34, 0.32, 0.32, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-96.49104190,35.15806199)
FOOTPRINTS=[{'gersId': 'eeab38fb-47fe-420e-98ee-2216dfd8f172', 'version': 2, 'outline': [[-96.4908436, 35.1578083], [-96.4908444, 35.1583166], [-96.4911023, 35.1583163], [-96.4911021, 35.1582066], [-96.4911199, 35.1582066], [-96.4911195, 35.1579167], [-96.4911018, 35.1579168], [-96.4911016, 35.157808], [-96.4908436, 35.1578083]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000dc5c46fb691f58c0c8c4f70f339441402f5ba1fe691f58c0fbb4e5b743944140625f57386e1f58c03d7661b543944140ce9f80376e1f58c07481261d409441408c3a29826e1f58c07481261d4094414062bb7b806e1f58c002ff4a9d369441406e803e366e1f58c097be219e36944140d9c067356e1f58c00a86730d33944140dc5c46fb691f58c0c8c4f70f33944140",-96.49104190,35.15806199)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,1.0,3.95)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Lf,t,0.95,1.0,3.95); s.win(Rt,t,0.95,1.0,3.95)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,1.0,3.95)
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,5.3,8.3)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Lf,t,0.95,5.3,8.3); s.win(Rt,t,0.95,5.3,8.3)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,5.3,8.3)
    # STAGE3 features/materials
    s.box(-W2*0.42,W2*0.42,D2,D2+1.2,8.0,8.9,mat='trim'); [s.column(x,D2+0.9,0,8.0,0.28) for x in (-11,-6.6,-2.2,2.2,6.6,11)]; s.win(F,0.5,2.4,0.3,3.8,'door'); s.steps(F,0.5,w=4.0,top=0.6,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.column(x,D2+0.9,0,8.0,0.36) for x in (-11,-6.6,-2.2,2.2,6.6,11)]
    s.box(-W2*0.44,W2*0.44,D2+0.55,D2+1.3,8.15,8.75,mat='trim'); s.brackets(F,8.85,n=30)
    [s.win(F,t,0.95,6.55,7.5,'disc') for t in (0.3,0.7)]; s.box(-1.7,1.7,D2,D2+0.35,0,4.15,mat='trim'); s.win(F,0.5,2.4,0.25,3.85,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 10.0m from documented storeys + photo proportion; Overture height 9.50998592376709 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
