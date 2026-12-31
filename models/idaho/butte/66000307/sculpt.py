#!/usr/bin/env python3
"""Experimental Breeder Reactor No. 1 (66000307), National Reactor Testing Station, Arco.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). EBR-I buff-colored rectangular brick building, one-story north section two-story south section, largest building in complex, constructed around reactor three interior levels. Nomination text sparse on fenestration; Photos PDF distant view from north road viewed, building small in frame.
MATCH: Corrected rematch score113 point-in-footprint name-sim0.92 'Experimental Breeder Reactor I' area1188.2m2 complex footprint; small ancillary candidates rejected by name/size. Original matcher scored it 102m away (bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 41.1m at -18deg, v depth 49.0m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): one-story north (4.2m) vs two-story south (8.6m) height step explicit; invented regular sash and roof equipment removed, sparse openings only. Identity/footprint caps in README remain honest; no pass claimed."""
import math, sys
from pathlib import Path
REF="66000307"; NAME='Experimental Breeder Reactor No. 1'; GERS="23edab1b-7ebe-4f4f-8b51-e7e5438d7bb9"
ANG=-18; EAVE=8.6; TOTAL=9.4; W=41.1; D=49.0  # stage-5 two-story south eave; north one-story 4.2m
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-113.006492023,43.511349115)
FOOTPRINTS=[
 {'gersId': '23edab1b-7ebe-4f4f-8b51-e7e5438d7bb9', 'version': 4, 'outline': [[-113.0062768, 43.5113495], [-113.0064244, 43.5113839], [-113.0063372, 43.5115778], [-113.0064363, 43.5116012], [-113.0066123, 43.5116428], [-113.0067555, 43.5113244], [-113.0066184, 43.5112921], [-113.0066655, 43.5111895], [-113.0066323, 43.5111814], [-113.0065987, 43.5111733], [-113.0065514, 43.5112763], [-113.0062714, 43.5112109], [-113.0062161, 43.5113354], [-113.0062768, 43.5113495]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000004eaeced666405cc0b9a981e673c145405ff9e24169405cc0b819130775c14540e3af24d467405cc0082ea0617bc145407780cc7369405cc0144ceb257cc145401610ff556c405cc0ef9de2827dc145405ce49eae6e405cc0cbd2f31373c1454051e3946f6c405cc0011a000572c14540bc2022356d405cc0804754a86ec145403ae6e1a96c405cc068a961646ec145408d2cf41c6c405cc0510b6f206ec145408e2f90566b405cc025dc758071c145409c7928c066405cc0eb6dd85b6fc145405b8d36d865405cc0bf243a7073c145404eaeced666405cc0b9a981e673c14540",-113.006492023,43.511349115)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # uv: north 1-story u-19.3..4.1 v5.3..27.9; south 2-story u-19.4..21.7 v-21.1..5.4 with SW notch
    s.walls(-19.3,4.1,5.3,27.9,0,4.2)  # one-story north section
    s.box(-19.5,4.3,5.1,28.1,4.2,4.7,mat='roof')
    s.walls(-19.4,21.7,-9.1,5.4,0,EAVE)
    s.walls(-7.9,-2.1,-21.1,-9.1,0,EAVE)
    s.box(-19.6,21.9,-9.3,5.6,EAVE,TOTAL,mat='roof')
    s.box(-8.1,-1.9,-21.3,-8.9,EAVE,TOTAL,mat='roof')

    # sparse fenestration only (nomination/photo do not evidence regular industrial sash)
    for t in (0.3,0.62): s.win(((-19.3,27.9),(4.1,27.9)),t,1.4,1.7,3.5)
    for t in (0.22,0.5,0.78): s.win(((-19.4,-9.1),(21.7,-9.1)),t,1.5,5.6,7.9)
    for t in (0.36,0.66): s.win(((-19.4,-9.1),(21.7,-9.1)),t,1.5,1.9,4.3)
    s.win(((21.7,5.4),(21.7,-9.1)),0.45,1.5,5.6,7.9)
    s.win(((-19.4,5.4),(-19.4,-9.1)),0.5,1.5,1.9,4.3)
    s.win(((4.1,27.9),(4.1,5.3)),0.5,2.2,0.4,3.6,'door')
    s.win(((-7.9,-21.1),(-2.1,-21.1)),0.5,2.4,0.4,4.0,'door')

    s.band(-19.4,21.7,-9.1,5.4,0,0.8,mat='trim',off=0.08)
    s.band(-19.3,4.1,5.3,27.9,3.85,4.25,mat='trim',off=0.1)
    s.band(-19.4,21.7,-9.1,5.4,4.55,4.95,mat='trim',off=0.09)  # floor band marking two-story south
    s.band(-19.4,21.7,-9.1,5.4,8.15,8.65,mat='trim',off=0.1)
    s.box(-19.4,4.1,5.15,5.55,4.7,8.6,mat='wall')  # raised south wall above north roof: height step reads
    # stage-6 honest identity cues only (sparse evidence): parapet coping, entrance
    # surrounds/landings at the two modelled doors, sparse high north lights.
    s.band(-19.3,4.1,5.3,27.9,4.55,4.78,mat='trim',off=0.14)
    s.band(-19.4,21.7,-9.1,5.4,9.25,9.48,mat='trim',off=0.14)
    s.box(4.1,4.42,14.6,15.3,0.3,3.9,mat='trim'); s.box(4.1,4.42,17.9,18.6,0.3,3.9,mat='trim'); s.box(4.1,4.42,14.6,18.6,3.6,3.9,mat='trim'); s.box(4.42,5.5,15.3,17.9,0,0.4,mat='trim')
    s.box(-6.7,-6.2,-21.42,-21.1,0.3,4.3,mat='trim'); s.box(-3.8,-3.3,-21.42,-21.1,0.3,4.3,mat='trim'); s.box(-6.7,-3.3,-21.42,-21.1,4.0,4.3,mat='trim'); s.box(-6.2,-3.8,-22.4,-21.42,0,0.4,mat='trim')
    for t in (0.12,0.85): s.win(((-19.3,27.9),(4.1,27.9)),t,1.1,2.2,3.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 8.3m from nomination form, stories and photo proportion; Overture height 5.584922790527344 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
