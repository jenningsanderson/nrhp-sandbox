#!/usr/bin/env python3
"""Blaine County Courthouse (84002972), N. Weigle St., Watonga.
Evidence: 1906 four-story tan brick courthouse, large central dome with round windows, rusticated water table, light stone pedimental entry, triple-arch arcade on 3rd/4th floors above entry, modillion cornice, two-story south addition (not modelled separately).
MATCH: chosen GERS 4fd6d245-e886-489d-9a60-d284ac5fd7a2 v1, score 23.4, dist 16.6m, area 752.6m2, sources ['OpenStreetMap']. identity_held: nearest 16.6m score 23.4, second candidate 18m; size convergence for courthouse; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=40.7m at -89.4deg, v=18.5m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="84002972"; NAME='Blaine County Courthouse'; GERS="4fd6d245-e886-489d-9a60-d284ac5fd7a2"
ANG=-89.4; EAVE=13.0; TOTAL=19.0; W=40.7; D=18.5
WALL=[0.68, 0.55, 0.4, 1]; ROOF=[0.55, 0.58, 0.6, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-98.41123479,35.84600339)
FOOTPRINTS=[{'gersId': '4fd6d245-e886-489d-9a60-d284ac5fd7a2', 'version': 1, 'outline': [[-98.4113075, 35.8460994], [-98.4113686, 35.8461005], [-98.4113719, 35.845977], [-98.4113748, 35.8458668], [-98.4113098, 35.8458657], [-98.4113102, 35.8458525], [-98.411198, 35.8458505], [-98.4111976, 35.8458637], [-98.4111487, 35.8458628], [-98.4111462, 35.8459567], [-98.4111299, 35.8459563], [-98.4111284, 35.8460133], [-98.4111509, 35.8460137], [-98.4111487, 35.8460946], [-98.4112015, 35.8460955], [-98.4111963, 35.8462934], [-98.4113025, 35.8462953], [-98.4113075, 35.8460994]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000120000005f46b1dc529a58c0261532fc4cec41407ce6f6dc539a58c08b506c054dec4140943fceea539a58c087156ef948ec41408219f8f6539a58c0d762015d45ec41408ee156e6529a58c07127c75345ec4140b86004e8529a58c0b35e0ce544ec41408f8b6a11519a58c0126745d444ec4140650cbd0f519a58c0d12f004345ec4140bf12a342509a58c09573733b45ec4140fbb72638509a58c0822a244f48ec414019bac8f34f9a58c02e2cc94b48ec41403c1d7eed4f9a58c093bdef294aec4140244edd4b509a58c0e6bb4a2d4aec4140bf12a342509a58c03e29eed34cec41403ca41820519a58c079e57adb4cec41401e2f490a519a58c00be9955753ec4140d690b8c7529a58c01721866753ec41405f46b1dc529a58c0261532fc4cec4140",-98.41123479,35.84600339)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,EAVE+0.8,min(W,D)*0.32,over=0.35)  # low roof; TOTAL is dome top (stage5)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,1.0,2.8)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Lf,t,0.95,1.0,2.8); s.win(Rt,t,0.95,1.0,2.8)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,1.0,2.8)
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,4.15,6.05)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Lf,t,0.95,4.15,6.05); s.win(Rt,t,0.95,4.15,6.05)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,4.15,6.05)
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,7.4,9.3)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Lf,t,0.95,7.4,9.3); s.win(Rt,t,0.95,7.4,9.3)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,7.4,9.3)
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,10.65,12.5)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Lf,t,0.95,10.65,12.5); s.win(Rt,t,0.95,10.65,12.5)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,10.65,12.5)
    # STAGE3 features/materials
    s.cyl(0,0,5.0,12.7,15.4,mat='wall',seg=16); s.cone(0,0,5.45,15.4,18.75,mat='roof',seg=16); s.column(0,0,18.75,19.0,0.09,mat='accent'); s.win(F,0.5,2.2,0.3,3.6,'door'); s.box(-2.4,2.4,D2,D2+0.7,3.7,4.1,mat='trim'); [s.win(F,t,1.1,7.0,12.4) for t in (0.44,0.5,0.56)]
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.win(F,t,1.25,7.0,12.4,'arch') for t in (0.44,0.5,0.56)]
    s.pyramid(0,D2+0.4,2.7,0.55,4.1,5.05,mat='trim'); s.brackets(F,EAVE-0.05,n=28); s.band(-W2,W2,-D2,D2,0,1.15,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 19.0m from documented storeys + photo proportion; Overture height None noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
