#!/usr/bin/env python3
"""Shoup Building (78001081), Center and Main Sts., Salmon, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Three-story local brick commercial block, upper cut-stone segmental arches/sills, brick cornice red-white band, stone plaque (lettering not modelled), side brick segmental arches, rear warehouse/addition in envelope, remodeled storefront. Photo front/side from southeast, narrow front long side flat roof.
MATCH: Chosen top candidate 574577a3 (634.5 m2, point-in-footprint, 0.0 m): merged commercial envelope at Center/Main; three-story narrow-front Shoup block modelled at evidence size 12.0x32.0 m in the front (SW) portion, rear warehouse/addition envelope left empty. Rejected 210dc085 (263.6 m2 sliver, 5.5 m) and 9aa33ebc (1003.1 m2 merged, 12.2 m). Address/point cluster on Main St is imprecise - merged/assumptive flagged. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `574577a3-63b9-4b33-9bc5-d4dac1f6f0cd` v2, score 90.0, dist 0.0 m, area 634.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.893380437, 45.175054913), never the NRHP point.
Frame: u width 12.0m at 152deg, v depth 32.0m, front facade at +v; model centre offset OU=0.0 OV=1.1 within footprint envelope.
Anchor = footprint ring vertex-mean (-113.893380437, 45.175054913), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001081"; NAME="Shoup Building"; GERS="574577a3-63b9-4b33-9bc5-d4dac1f6f0cd"
ANG=152; EAVE=10.2; TOTAL=11.0; W=12.0; D=32.0
WALL=[0.62, 0.32, 0.22, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-113.893380437,45.175054913)
FOOTPRINTS=[
 {'gersId': '574577a3-63b9-4b33-9bc5-d4dac1f6f0cd', 'version': 2, 'outline': [[-113.8931166, 45.1751984], [-113.8933133, 45.175275], [-113.8934649, 45.1750819], [-113.8933778, 45.1750478], [-113.8934136, 45.1750024], [-113.8934604, 45.1750208], [-113.8935264, 45.174937], [-113.8933705, 45.174876], [-113.8931166, 45.1751984]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f12087d228795cc0e027b3e66c9646403d258c0b2c795cc0386744696f964640ee6767872e795cc08f4f6d15699646403c7e141a2d795cc04e1e60f7679646404e733cb02d795cc05a5c887a66964640599187742e795cc0540fe2146796464035875a892f795cc020eeea5564964640842d76fb2c795cc07a6d365662964640f12087d228795cc0e027b3e66c964640",-113.893380437,45.175054913)
T,_th=uv_transform(ANG)
OU=0.0; OV=1.1  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: FOUR upper front bays (photo), strong dark storefront, rear demoted.
    s.walls(-W2,W2,1.5,D2,0,EAVE)
    s.walls(-W2,W2,-D2,1.5,0,6.4)
    s.box(-W2-0.2,W2+0.2,1.3,D2+0.2,EAVE,TOTAL-0.3,mat='roof')
    s.box(-W2-0.18,W2+0.18,-D2-0.18,1.7,6.4,6.9,mat='roof')
    s.band(-W2,W2,1.5,D2,TOTAL-0.32,TOTAL,mat='trim',off=0.16)
    s.band(-W2,W2,1.5,D2,EAVE-0.95,EAVE-0.62,mat='accent',off=0.11)
    s.band(-W2,W2,1.5,D2,EAVE-0.58,EAVE-0.3,mat='wall',off=0.11)
    s.band(-W2,W2,-D2,1.5,5.7,6.05,mat='accent',off=0.11)
    s.brackets(((-W2,D2+0.22),(W2,D2+0.22)),EAVE+0.05,n=11)
    s.brackets(((W2+0.22,1.5),(W2+0.22,D2)),EAVE+0.05,n=11)
    for t in (0.14,0.38,0.62,0.86):  # four segmental-arch bays, both upper floors
        s.win(F,t,0.95,3.95,6.05,'arch',mat='roof'); s.win(F,t,0.95,7.2,9.15,'arch',mat='roof')
    for t in (0.2,0.5,0.8): s.win(F,t,2.5,0.45,3.15,mat='roof')  # storefront glazing
    s.win(F,0.5,1.3,0.12,3.0,'door')
    s.box(-W2,W2,D2,D2+0.28,3.2,3.62,mat='trim')  # storefront sign/entablature band
    for u in (-W2+0.25,-2.0,2.0,W2-0.25):
        s.box(u-0.22,u+0.22,D2,D2+0.3,0,3.2,mat='trim')  # storefront piers
    s.box(-1.15,1.15,D2,D2+0.2,6.4,7.15,mat='trim')  # stone plaque
    for seg in (((-W2,1.5),(-W2,D2)),((W2,D2),(W2,1.5))):
        for t in (0.18,0.5,0.82):
            s.win(seg,t,0.95,3.95,6.05,'arch',mat='roof')
            s.win(seg,t,0.95,7.2,9.15,'arch',mat='roof')
            s.win(seg,t,0.95,0.9,3.0,'arch',mat='roof')
    for seg in (((-W2,-D2),(-W2,1.5)),((W2,1.5),(W2,-D2))):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,0.95,3.6,5.6,'arch',mat='roof'); s.win(seg,t,0.95,0.9,2.9,'arch',mat='roof')
    for t in (0.3,0.5,0.7): s.win(Bk,t,0.95,3.6,5.6,'arch',mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 11.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
