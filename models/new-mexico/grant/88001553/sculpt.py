#!/usr/bin/env python3
"""Fleming Hall (88001553), 10th St. NE of Bowden Hall, WNMU, Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1917 two-story painted brick California Mission Revival + basement, T-shaped, two hipped roofs asbestos shingles round tile seams exposed rafters, 1/1 double-hung square lower / round-top segmental-arch upper, continuous brick sills, recessed brick panels, raised brick entrance single door sidelites/transom. Photo south facade viewed.
MATCH: Exact name point-in-footprint score 115; T plan approximated main + rear wing. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 28m at 180deg, v depth 22m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001553"; NAME='Fleming Hall'; GERS="eecaa2e2-1257-47cb-950e-1de70a572497"
ANG=180; EAVE=7.6; TOTAL=9.8; W=28; D=22; CU=0; CV=0
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.42, 0.3, 0.24, 1]; ACCENT=[0.45, 0.32, 0.26, 1]; TEXTURE='brick'
ANCHOR=(-108.28247319, 32.77699385)
FOOTPRINTS=[
 {'gersId': 'eecaa2e2-1257-47cb-950e-1de70a572497', 'version': 4, 'outline': [[-108.2825979, 32.7770664], [-108.2826525, 32.7770613], [-108.2826362, 32.776901], [-108.2825553, 32.7769031], [-108.2825517, 32.7768544], [-108.282489, 32.776858], [-108.2823879, 32.7768636], [-108.2823904, 32.7769018], [-108.2823926, 32.7769241], [-108.2823155, 32.7769285], [-108.2823159, 32.7769329], [-108.2823291, 32.7770826], [-108.2823293, 32.7770852], [-108.2824191, 32.7770808], [-108.2824547, 32.7770781], [-108.2824588, 32.7771169], [-108.2825613, 32.777108], [-108.2825555, 32.77707], [-108.2825979, 32.7770664]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000013000000c59a801516125bc005696be9766340407de882fa16125bc05e3ea3be766340409bea24b616125bc0679df17d71634040ef33d36215125bc09c548f8f7163404078bbb95315125bc079e008f76f634040b41ebe4c14125bc067d13b157063404050d2b2a412125bc0f6b9354470634040142d2faf12125bc00d9aa78471634040796869b812125bc0b47cb83f72634040d9e9077511125bc0486aa164726340400369b57611125bc0dd578a897263404062cd12ae11125bc034a5507177634040f78ce9ae11125bc0521a20877763404002918f2713125bc0bd2c3762776340407fc6e0bc13125bc00af8904b77634040ea1d13ce13125bc09f550b917863404060a7fd7b15125bc0e0ba62467863404084f3a96315125bc0f3599e0777634040c59a801516125bc005696be976634040',-108.28247319,32.77699385)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(-7,7,-D2-6,-D2,0,EAVE); s.roof_hip(-7,7,-D2-6,-D2,EAVE,TOTAL-0.4,3.5)  # T rear wing + second hip roof
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,7.0,over=0.35)
    # Stage 2: openings/features
    for t in (0.071, 0.214, 0.357, 0.643, 0.786, 0.929): s.win(F,t,1.15,0.95,2.7,'rect')  # SQUARE lower 1/1 windows
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.0,0.95,2.7,'rect'); s.win(Rt,t,1.0,0.95,2.7,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.05,4.75,6.45,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,0.95,4.75,6.45,'arch'); s.win(Rt,t,0.95,4.75,6.45,'arch'); s.win(Bk,t,0.95,4.75,6.45,'arch')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,3.7,3.95,mat='trim',off=0.08); s.band(-W2,W2,-D2,D2,6.9,7.15,mat='trim',off=0.08)
    s.band(-W2,W2,-D2,D2,0.82,1.0,mat='trim',off=0.09); s.band(-W2,W2,-D2,D2,4.62,4.8,mat='trim',off=0.09)  # continuous sills
    for u in (-10,-6,-2,2,6,10): s.box(u-0.75,u+0.75,D2-0.02,D2+0.14,3.05,4.55,mat='trim')  # recessed panels between floors
    for tt in (0.2,0.5,0.8): s.win(((-7,-D2-6),(7,-D2-6)),tt,1.1,0.95,2.7,'rect'); s.win(((-7,-D2-6),(7,-D2-6)),tt,1.1,4.75,6.45,'arch')  # T rear wing openings
    for tt in (0.3,0.7): s.win(((7,-D2-6),(7,-D2)),tt,1.0,0.95,2.7,'rect'); s.win(((-7,-D2),(-7,-D2-6)),tt,1.0,4.75,6.45,'arch')
    s.steps(F,0.5,w=2.6,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.8m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
