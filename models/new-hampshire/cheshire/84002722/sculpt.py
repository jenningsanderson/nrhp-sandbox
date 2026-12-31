#!/usr/bin/env python3
"""Jones Hall (84002722), Church St., Marlow.
Evidence read/seen: NPS nomination Text (Section 7/inventory description) + Photos PDF viewed. 1792 meeting house, 2.5-story rectangular 42x48ft white clapboard on granite, Greek Revival doric corner pilasters, fully pedimented 3-bay facade, central double doors with gable hood on brackets + 3-step stoop, 8/8 ground windows, paired tall narrow slot-like 2/2 second-story windows above; 12x12ft steeple base atop roof inset from facade rising about 12ft above ridge with entablature, two-stage platform, railing, corner pedestals; north/south 3 bays (south centre entry with hood, fire escape), rear 8/8 + 16/16 + gable 16/12, exterior brick chimney. Photo 1 viewed: white hall, truncated steeple platform, slot windows, side fire-escape stair.
MATCH: ASSUMPTIVE identity_held: top candidate 45130ff5 223.9m2 dist10.4m score29.6 rectangular hall footprint at Church/Main Y; next 26.8m rejected. No name/address in Overture; identity_held flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -11deg, front/facade as coded.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002722"; NAME="Jones Hall"; GERS="45130ff5-9d20-42bd-bec7-7ab72974507e"
ANG=-11; EAVE=7.2; TOTAL=14.5
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.45, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-72.199291125, 43.116480100000004)
FOOTPRINTS=[{'gersId': '45130ff5-9d20-42bd-bec7-7ab72974507e', 'version': 4, 'outline': [[-72.1993774, 43.116554], [-72.199409, 43.1164352], [-72.1992049, 43.1164062], [-72.1991732, 43.116525], [-72.1993774, 43.116554]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f0236d99c20c52c0e71bd13deb8e4540cc61f71dc30c52c0360d4059e78e4540fdace8c5bf0c52c09c06fb65e68e4540570ff340bf0c52c04d158c4aea8e4540f0236d99c20c52c0e71bd13deb8e4540",-72.199291125,43.116480100000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-8.5,8.5,-6.7,6.7,0,7.2)
    s.roof_gable(-8.5,8.5,-6.7,6.7,7.2,10.9,axis='u',over=0.4)
    s.walls(3.6,7.3,-1.85,1.85,9.6,13.6)  # 12x12ft steeple base inset from facade (+u)
    s.box(3.4,7.5,-2.05,2.05,13.6,14.0,mat='trim')  # entablature/platform
#STAGE2
    F=((8.5,-6.7),(8.5,6.7))
    s.win(F,0.5,1.8,0.35,3.1,'door')
    for v in (-4.2,4.2):
        s.win(F,(v+6.7)/13.4,1.1,1.2,3.4)
        for dv in (-0.45,0.45): s.win(F,(v+dv+6.7)/13.4,0.55,4.3,6.7)  # paired slot windows
    for side in (6.7,-6.7):
        seg=((-8.5,side),(8.5,side))
        for u in (-5.5,0,5.5):
            if side<0 and u==0: s.win(seg,0.5,1.6,0.1,2.9,'door')
            else: s.win(seg,(u+8.5)/17,1.1,1.2,3.4)
            for du in (-0.45,0.45): s.win(seg,(u+du+8.5)/17,0.55,4.3,6.7)
    Bk=((-8.5,6.7),(-8.5,-6.7))
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.1,1.2,3.4)
    for t in (0.2,0.8): s.win(Bk,t,1.2,4.3,6.7)
    s.win(Bk,0.5,1.0,7.8,9.4)
    s.win(((7.3,-1.85),(7.3,1.85)),0.5,0.8,10.6,12.8,'arch')
#STAGE3
    for v in (-6.5,6.5): s.box(8.4,8.75,v-0.3,v+0.3,0,7.2,mat='trim')  # doric pilasters
    s.band(-8.5,8.5,-6.7,6.7,6.85,7.2,mat='trim',off=0.09)
    s.box(8.5,9.9,-1.5,1.5,3.5,3.75,mat='roof')  # entry hood
    s.brackets(((9.85,-1.5),(9.85,1.5)),3.5,n=3)
    s.rail(((3.6,-1.85),(7.3,-1.85)),14.0,14.5,n=7); s.rail(((3.6,1.85),(7.3,1.85)),14.0,14.5,n=7)
    s.rail(((7.3,-1.85),(7.3,1.85)),14.0,14.5,n=5)
    for u,v in ((3.6,-1.85),(3.6,1.85),(7.3,-1.85),(7.3,1.85)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,14.0,14.55,mat='trim')
    s.chimney(-8.9,1.2,0,11.6,w=0.85,mat='accent')  # exterior rear brick chimney
    s.steps(F,0.5,w=2.2,top=0.55,n=3)
    s.box(-3.2,-1.4,-7.6,-6.7,3.9,4.15,mat='trim')  # south fire-escape landing (stair simplified)
    s.rail(((-3.2,-7.6),(-1.4,-7.6)),4.15,5.1,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 14.5m from nomination description/photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
