#!/usr/bin/env python3
"""Healdton Armory (94000280), Jct. of Fourth and Franklin Sts., Healdton.
Evidence: Healdton Armory WPA 1935-36: 140x125 ft one-story red brick cast-concrete detail, south drill hall barrel roof, north flat-roof offices/garage, stepped castellated entry bay segmental arch, pilasters pediment caps, narrow vertical steel multi-light windows, vehicle doors west. Photos viewed.
MATCH: Score 90.0 point-in margin 59.8, 1562m2 vs 140x125ft=1625m2. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 41.9m at -89.8deg, v depth 38.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000280"; NAME='Healdton Armory'; GERS="d6e7fa48-9e46-4b54-92b7-573bfb703e94"
ANG=-89.84; EAVE=6.2; TOTAL=8.2; W=41.92; D=38.02
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.48749560,34.23372403)
FOOTPRINTS=[{'gersId': 'd6e7fa48-9e46-4b54-92b7-573bfb703e94', 'version': 4, 'outline': [[-97.4872258, 34.2335266], [-97.4872271, 34.2339058], [-97.4876214, 34.2339048], [-97.4876208, 34.2337407], [-97.4876396, 34.2337407], [-97.4876389, 34.2335256], [-97.4872258, 34.2335266]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001e311fb52e5f58c07fdf1a33e41d4140650e93ba2e5f58c020ac10a0f01d41401a756330355f58c04f30ad97f01d41405c36df2d355f58c0401f1b37eb1d4140028fb97c355f58c0401f1b37eb1d414079f0c979355f58c0af63b72ae41d41401e311fb52e5f58c07fdf1a33e41d4140",-97.48749560,34.23372403)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2*0.82,W2*0.82,-D2,D2,EAVE,TOTAL,2.2,over=0.25)
    s.band(-W2,W2,-D2,D2,EAVE-0.3,EAVE+0.3,mat='trim',off=0.1)
    s.box(-W2,W2,-D2,-D2*0.05,EAVE-0.2,EAVE+0.4,mat='wall')
    # Stage 2: openings/features
    for t in (0.125, 0.375, 0.625, 0.875):
        if abs(t-0.5)>0.08 or 1.6>3.5: s.win(F,t,1.15,1.6,4.8,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        s.win(Lf,t,1.0,1.6,4.8,'rect'); s.win(Rt,t,1.0,1.6,4.8,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.0,1.6,4.8,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.box(-2.6,2.6,D2-0.3,D2+0.5,0,8.6,mat='wall')
    s.win(F,0.5,2.0,0.15,3.6,'arch')
    for u in (-W2+1.2,-W2*0.45,W2*0.45,W2-1.2): s.box(u-0.45,u+0.45,D2,D2+0.35,0,6.9,mat='trim')
    s.band(-W2,W2,-D2,D2,5.7,6.05,mat='trim',off=0.1)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
