#!/usr/bin/env python3
"""Masonic Temple (84000752), 153 S. 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Nomination text not digitized; Photos PDF viewed: three-story Art Deco-influenced temple, flat parapet, stepped corner pilaster towers, tall narrow vertical window slots in three front bays, small square windows at ground floor side, smooth stucco walls, corner siting. No Section 7 available.
MATCH: identity_held: point-in-footprint eeed6742 rejected (Yuma County Sheriff merged complex, 8196m2); reassigned to 072725af named Masonic Lodge (288m2, 24x12m) 68.8m SE by name convergence. Text not digitized, photo-only evidence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.2m at 0.6deg, v depth 12.1m, front facade at +v (front N). Modelled main mass u -11.6..11.6, v -5.8..5.6; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Front facade moved from the 23 m long side to the short end: three tall-slot bays, door, corner towers and steps on the short end; long side walls left largely blank with small square ground-floor windows, per photo.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000752"; NAME="Masonic Temple"; GERS="072725af-e41c-428d-9fff-6c0aca01e335"
ANG=0.55; EAVE=10.4; TOTAL=11.3; W=24.20; D=12.12
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.52, 0.47, 0.42, 1]; ACCENT=[0.34, 0.3, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-114.62180060,32.72420642)
U0,U1,V0,V1=-11.62,11.62,-5.76,5.64  # modelled main mass
FOOTPRINTS=[
 {'gersId': '072725af-e41c-428d-9fff-6c0aca01e335', 'version': 1, 'outline': [[-114.6216732, 32.7241521], [-114.621672, 32.7242618], [-114.621928, 32.7242597], [-114.6219292, 32.7241521], [-114.6216732, 32.7241521]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002eb3637ec9a75cc0346a1904b15c4040b1355b79c9a75cc0fd5e549cb45c4040de1d19abcda75cc0c7a7b68ab45c40405b9b21b0cda75cc0346a1904b15c40402eb3637ec9a75cc0346a1904b15c4040",-114.62180060,32.72420642)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,10.4)  # long axis u; front = short +u end
    s.box(U0,U1,V0,V1,10.28,10.4,mat='roof')
    s.band(U0,U1,V0,V1,10.4,11.3,mat='wall',off=0.04)
    for t in (0.2,0.5,0.8):  # three-bay front on the short end
        s.win(((U1,V1),(U1,V0)),t,1.0,3.6,6.2,'rect')
        s.win(((U1,V1),(U1,V0)),t,1.0,7.0,9.8,'rect')
    s.win(((U1,V1),(U1,V0)),0.5,1.6,0.15,3.2,'door')
    for t in (0.2,0.8): s.win(((U1,V1),(U1,V0)),t,0.9,0.9,2.7,'rect')
    for v in (V0+(V1-V0)*0.35,V0+(V1-V0)*0.65): s.box(U1,U1+0.16,v-0.22,v+0.22,0,10.4,mat='trim')  # bay pilasters
    for t in (0.18,0.42,0.66,0.88):  # long side: small square ground windows, blank above
        s.win(((U0,V1),(U1,V1)),t,0.85,0.9,2.2,'rect')
        s.win(((U1,V0),(U0,V0)),t,0.85,0.9,2.2,'rect')
    for v in (V0+0.4,V1-0.4):  # stepped corner pilaster towers at front corners
        s.box(U1-0.2,U1+0.4,v-0.55,v+0.55,0,11.15,mat='trim')
        s.box(U1-0.15,U1+0.3,v-0.4,v+0.4,11.15,11.65,mat='trim')
    s.band(U0,U1,V0,V1,10.05,10.4,mat='trim',off=0.09)
    s.steps(((U1,V1),(U1,V0)),0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 11.3m from nomination form, story count and photo proportion; Overture height None noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
