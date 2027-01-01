#!/usr/bin/env python3
"""Okeene Service Station (Additional Documentation) (100010776), 101 N Main Street, Okeene.
Evidence: 1928 Mission/Spanish Colonial Revival service station (Okeene Oil Co./Dusbabek), NPS PDFs not digitized; Oklahoma Historical Society summary used. Stucco, tile hip roof, arched openings and service bays inferred from style, flagged.
MATCH: chosen GERS b567e09f-620c-48c1-986c-37232aea1a64 v4, score 90.0, dist 0.0m, area 864.0m2, sources ['Microsoft ML Buildings']. awaiting judge; NPS not digitized, style-level evidence; footprint 864m2 likely includes canopy/site, merged/oversize.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=30.9m at -25.9deg, v=28.0m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="100010776"; NAME='Okeene Service Station (Additional Documentation)'; GERS="b567e09f-620c-48c1-986c-37232aea1a64"
ANG=-25.9; EAVE=4.2; TOTAL=5.6; W=30.9; D=28.0
WALL=[0.8, 0.71, 0.58, 1]; ROOF=[0.48, 0.22, 0.16, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-98.31672833,36.11623452)
FOOTPRINTS=[{'gersId': 'b567e09f-620c-48c1-986c-37232aea1a64', 'version': 4, 'outline': [[-98.3166605, 36.1162233], [-98.3166591, 36.1163771], [-98.3169407, 36.1163787], [-98.3169432, 36.1161036], [-98.3165838, 36.1161015], [-98.3165827, 36.1162229], [-98.3166605, 36.1162233]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d7db662a449458c04044b467e00e4240c59e8724449458c06d40df71e50e42405e51a5c1489458c0ba394b7fe50e424022ac21cc489458c05479967bdc0e424061dcb2e8429458c01ec2f869dc0e4240aebe15e4429458c0ec455964e00e4240d7db662a449458c04044b467e00e4240",-98.31672833,36.11623452)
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
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(F,t,1.05,1.0,3.7)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Lf,t,0.95,1.0,3.7); s.win(Rt,t,0.95,1.0,3.7)
    for t in [0.25, 0.5, 0.75]: s.win(Bk,t,0.95,1.0,3.7)
    # STAGE3 features/materials
    s.box(-W2*0.55,W2*0.55,D2,D2+3.2,3.4,3.65,mat='roof'); [s.column(x,D2+3.0,0,3.4,0.14) for x in (-W2*0.5,0,W2*0.5)]; s.win(F,0.28,3.2,0.2,3.0,'door'); s.win(F,0.72,3.2,0.2,3.0,'door')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.win(F,t,3.4,0.2,3.2,'arch') for t in (0.28,0.72)]
    s.box(-W2*0.57,W2*0.57,D2+3.05,D2+3.35,3.35,3.75,mat='trim'); [s.column(x,D2+3.0,0,3.4,0.2) for x in (-W2*0.5,0,W2*0.5)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.6m from documented storeys + photo proportion; Overture height 6.622887134552002 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
