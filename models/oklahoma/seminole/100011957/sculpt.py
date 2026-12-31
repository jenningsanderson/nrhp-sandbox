#!/usr/bin/env python3
"""Van-Sanford Apartments (100011957), 501 N. Milt Phillips Avenue, Seminole.
Evidence: 1929 Jacobethan/colonial-style apartment house, 17 units, largest in Seminole; NPS PDFs not digitized, Oklahoma Historical Society + local history summaries used; brick, steep roof, regular apartment bays inferred, flagged. Tornado-damaged 2022, restoration from 2023.
MATCH: chosen GERS f09ca443-e15c-4421-b7a4-ddf374b9b85d v4, score 90.0, dist 0.0m, area 529.0m2, sources ['Microsoft ML Buildings']. awaiting judge; NPS not digitized, style-level evidence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=29.8m at 77.8deg, v=17.8m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="100011957"; NAME='Van-Sanford Apartments'; GERS="f09ca443-e15c-4421-b7a4-ddf374b9b85d"
ANG=77.8; EAVE=7.6; TOTAL=9.2; W=29.8; D=17.8
WALL=[0.48, 0.29, 0.22, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.84, 0.78, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-96.67124423,35.22822168)
FOOTPRINTS=[{'gersId': 'f09ca443-e15c-4421-b7a4-ddf374b9b85d', 'version': 4, 'outline': [[-96.6713488, 35.2281723], [-96.6713497, 35.2280518], [-96.6711771, 35.2280509], [-96.6711758, 35.2282042], [-96.6711624, 35.2282042], [-96.6711615, 35.2283203], [-96.6711937, 35.2283204], [-96.6711934, 35.2283599], [-96.6713392, 35.2283606], [-96.6713407, 35.2281722], [-96.6713488, 35.2281723]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005e0df560f72a58c0322dfbbf349d41407b6bbb64f72a58c0a06527cd309d4140be94cb90f42a58c064a99ac5309d414077b7578bf42a58c0a9e793cb359d414083932353f42a58c0a9e793cb359d414065355d4ff42a58c0a7c17e99399d414000b26bd6f42a58c03c81559a399d4140a19229d5f42a58c0e21bafe53a9d41407621b138f72a58c0f4588eeb3a9d414052befb3ef72a58c09e6d24bf349d41405e0df560f72a58c0322dfbbf349d4140",-96.67124423,35.22822168)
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
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(F,t,1.05,1.0,3.35)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Lf,t,0.95,1.0,3.35); s.win(Rt,t,0.95,1.0,3.35)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Bk,t,0.95,1.0,3.35)
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(F,t,1.05,4.7,7.1)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Lf,t,0.95,4.7,7.1); s.win(Rt,t,0.95,4.7,7.1)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Bk,t,0.95,4.7,7.1)
    # STAGE3 features/materials
    s.box(-1.8,1.8,D2,D2+0.9,0,3.6,mat='wall'); s.win(F,0.5,1.7,0.3,3.2,'door'); s.chimney(-W2*0.6,0,8.2,9.8,0.8); s.chimney(W2*0.6,0,8.2,9.8,0.8)
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    s.win(F,0.5,2.05,0.25,3.65,'arch'); s.box(-2.3,2.3,D2+0.85,D2+1.15,3.6,3.95,mat='trim')
    [s.box(x-0.4,x+0.4,D2,D2+0.3,0,EAVE,mat='trim') for x in (-W2+0.4,W2-0.4)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.2m from documented storeys + photo proportion; Overture height 5.18968391418457 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
