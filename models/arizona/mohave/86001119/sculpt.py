#!/usr/bin/env python3
"""Dennis, Foster S., House (86001119), Second and Park, Kingman.
Evidence: 1889 Queen Anne Cottage adobe house 45x55ft 1 story, plaster+various shingles decorative shingles, steep gable corrugated-metal roof open jerkinheads on gable ends, discrete rectangular windows (boarded 1984), entry through enclosed wood-frame porch single 1-lite/3-panel door, rock foundation, c.1916 frame additions south+west. Form+photo read/viewed.
MATCH: Point-in-footprint score90 dist0 area227m2 (45x55ft=230m2); margin 76.8. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.9m at -2.3deg, v depth 14.0m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001119"; NAME="Dennis, Foster S., House"; GERS="ac0a9f96-37d8-4aa7-bdc3-1566e4db7f34"
ANG=-2.3; EAVE=4.1; TOTAL=7.4; W=17.9; D=14.0
WALL=[0.62, 0.56, 0.48, 1]; ROOF=[0.55, 0.54, 0.52, 1]; ACCENT=[0.34, 0.29, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-114.05677697,35.18729470)
FOOTPRINTS=[
 {'gersId': 'ac0a9f96-37d8-4aa7-bdc3-1566e4db7f34', 'version': 4, 'outline': [[-114.0566795, 35.1872143], [-114.0566743, 35.1873184], [-114.0567814, 35.187322], [-114.0567803, 35.1873448], [-114.05687, 35.1873478], [-114.0568763, 35.1872209], [-114.0566795, 35.1872143]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a2b60da3a0835cc0f9eb5fa3f697414084413e8da0835cc033f8a00cfa9741405a01744ea2835cc021e9d32afa974140a7e3d649a2835cc0af8916eafa974140e88711c2a3835cc020fd4003fb974140b81a7edca3835cc05850bddaf6974140a2b60da3a0835cc0f9eb5fa3f6974140",-114.05677697,35.18729470)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.22,1.0,1.05,2.85,'rect')
    s.win(F,0.78,1.0,1.05,2.85,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.0,1.05,2.85,'rect')
    s.win(Lf,0.5,1.0,1.05,2.85,'rect')
    s.win(Lf,0.75,1.0,1.05,2.85,'rect')
    s.win(Rt,0.25,1.0,1.05,2.85,'rect')
    s.win(Rt,0.5,1.0,1.05,2.85,'rect')
    s.win(Rt,0.75,1.0,1.05,2.85,'rect')
    s.win(Bk,0.33,1.0,1.05,2.85,'rect')
    s.win(Bk,0.67,1.0,1.05,2.85,'rect')
    # Stage 3: materials/refinement + documented features
    s.box(-3.6,0.4,D2,D2+1.9,0,2.95,mat='wall'); s.roof_shed_v(-3.8,0.6,D2-0.1,D2+2.05,3.55,2.95,over=0.15)  # enclosed porch
    s.win(F,0.41,1.05,0.25,2.5,'door')
    s.chimney(3.5,0,5.6,7.7,0.65)
    # Stage 5 fix: resolved jerkinheads; decorative shinglework; rock foundation
    for sx in (-1,1):
        s.roof_hip(min(sx*(W2-2.3),sx*W2),max(sx*(W2-2.3),sx*W2),-D2,D2,5.9,TOTAL,2.6,over=0.35)  # clipped jerkinhead cap
        for h in (4.35,4.95,5.55): s.band(min(sx*(W2-0.18),sx*W2),max(sx*(W2-0.18),sx*W2),-3.4,3.4,h,h+0.22,mat='accent',off=0.06)  # decorative shingles, gable end
    s.band(-W2,W2,-D2,D2,0,0.75,mat='accent',off=0.13)  # rock foundation
    s.band(-W2,W2,-D2,D2,2.95,3.6,mat='accent',off=0.05)  # shingle band vs plaster below
    s.box(-W2,-W2+4.2,-D2-1.7,-D2,0,2.7,mat='wall'); s.roof_shed_v(-W2,-W2+4.2,-D2-1.85,-D2,2.7,3.3,over=0.12)  # south frame addition
    s.win(F,0.41,1.15,0.25,2.6,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 7.4m from nomination form stories + photo proportion; Overture height 2.801074981689453 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
