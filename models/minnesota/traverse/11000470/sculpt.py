#!/usr/bin/env python3
"""District No. 44 School (11000470), off US 75, Taylor Township (Campbell vicinity).
Evidence: NPS nomination Section 7 read in full; Photos PDF not digitized (placeholder
image returned), so form is from text only. 1891 one-story wood-frame school, white
clapboards, asphalt-shingle gable roof, concrete-block foundation, three parts:
vestibule ~6x12ft at south front, schoolroom ~26x18ft, coal shed ~8x12ft shed-roofed
1914 addition at north rear (shiplap). Simple bell tower with bell on ridge at south
front, concrete-block chimney through ridge at north rear. Vestibule: paneled door +
screen door south, narrow window each sidewall, concrete landing, 'District 44' sign
and lamp above door. East/west schoolroom sides identical: three 2/2 double-hung
windows each (black storm sash). Coal shed small door east side. Noncontributing
privy nearby not modelled.
MATCH (assumptive, identity_held): GERS e34730b1-e788-4b93-995a-522bb1ce9b86 v4 score 19.0
dist 21.0m area 46.3m2, nearest candidate, only other candidate 162m
away; 10.3x4.46m N-S rectangle east of US 75 matches documented ~40x18ft (12.2x5.5m)
three-part plan scaled down (ML footprint undersize, flagged); too large for privy.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 4.46m at -1.7deg (E), v length 10.3m (+v=north/coal shed), front -v.
No procedural generator; explicit dimensions from evidence, parts scaled to footprint."""
import math, sys
from pathlib import Path
REF="11000470"; NAME="District No. 44 School"; GERS="e34730b1-e788-4b93-995a-522bb1ce9b86"
ANG=-1.7; EAVE=3.3; TOTAL=5.1; W=4.46; D=10.3
WALL=[0.93,0.91,0.86,1]; ROOF=[0.28,0.27,0.26,1]; ACCENT=[0.16,0.18,0.20,1]; TEXTURE="clapboard"
ANCHOR=(-96.493144425,46.00059055)
FOOTPRINTS=[{'gersId': 'e34730b1-e788-4b93-995a-522bb1ce9b86', 'version': 4, 'outline': [[-96.4931713, 46.0006377], [-96.4931752, 46.0005446], [-96.4931176, 46.0005434], [-96.4931136, 46.0006365], [-96.4931713, 46.0006377]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da345b1e901f58c084526ae514004740b0ccb62e901f58c03e986fd81100474040451f3d8f1f58c0449d5ece110047409f4d582c8f1f58c08a5759db14004740da345b1e901f58c084526ae514004740",-96.493144425,46.00059055)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + three-part massing (vestibule S narrower, schoolroom, coal shed N)
    s.walls(-1.5,1.5,-D2,-3.6,0,2.9)          # vestibule 12ft wide
    s.roof_gable(-1.5,1.5,-D2,-3.6,2.9,4.15,axis='v',over=0.28)
    s.walls(-W2,W2,-3.6,3.1,0,EAVE)           # schoolroom 18ft wide
    s.roof_gable(-W2,W2,-3.6,3.1,EAVE,TOTAL,axis='v',over=0.32)
    s.walls(-1.5,1.5,3.1,D2,0,2.55)           # coal shed 12ft wide
    s.roof_shed_v(-1.5,1.5,3.1,D2,3.0,2.45,over=0.25)
    # Stage 2: openings -- south door, vestibule side windows, 3 windows each schoolroom side
    South=((-1.5,-D2),(1.5,-D2))
    s.win(South,0.5,1.0,0.15,2.45,'door')
    VestE=((1.5,-D2),(1.5,-3.6)); VestW=((-1.5,-3.6),(-1.5,-D2))
    s.win(VestE,0.5,0.55,1.15,2.35); s.win(VestW,0.5,0.55,1.15,2.35)
    East=((W2,-3.6),(W2,3.1)); West=((-W2,3.1),(-W2,-3.6))
    for t in (0.22,0.5,0.78):
        s.win(East,t,0.95,1.05,2.75); s.win(West,t,0.95,1.05,2.75)
    CoalE=((1.5,3.1),(1.5,D2))
    s.win(CoalE,0.5,0.85,0.15,2.1,'door')
    # Stage 3: materials/refinement -- foundation, bell tower, chimney, sign, landing
    s.band(-W2,W2,-3.6,3.1,0.0,0.38,mat='trim',off=0.05)
    s.band(-1.5,1.5,-D2,-3.6,0.0,0.38,mat='trim',off=0.05)
    s.band(-1.5,1.5,3.1,D2,0.0,0.38,mat='trim',off=0.05)
    # simple bell tower on ridge at south front of schoolroom, bell visible as dark block
    s.box(-0.48,0.48,-3.95,-3.0,4.45,5.85,mat='wall')
    s.box(-0.30,0.30,-3.78,-3.18,4.95,5.55,mat='accent')
    s.pyramid(0,-3.48,0.68,0.68,5.85,6.65)
    s.chimney(0,2.55,4.35,5.75,0.55,mat='trim')  # concrete-block chimney, north ridge
    s.box(-0.75,0.75,-D2-0.09,-D2+0.02,2.52,2.82,mat='trim')  # 'District 44' sign (lettering not modelled)
    s.column(0,-D2-0.18,3.05,3.3,0.09,mat='accent')          # lamp above sign
    s.steps(((-1.5,-D2),(1.5,-D2)),0.5,w=1.7,top=0.28,n=2)  # concrete landing
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.1m (bell tower 6.65m) from one-story form + documented plan; Overture height 3.7m is ML estimate, not used as ridge.",photo_credit="NRHP nomination text (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
