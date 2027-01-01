#!/usr/bin/env python3
"""State Armory (92000810), 590 Yampa Ave., Craig.
Evidence (text+photos): Two-story rectangular light/tan brick Mediterranean armory east front Yampa, symmetrical three-bay front recessed central bay triangular parapet cornice corbelled dark-brick arches STATE ARMORY terra cotta (lettering not modelled), central second three round-arch 9/9 windows, paired pilasters recessed double-door entrance sidelights/transoms steps, side bays stucco tower remnants paired flat-arch 9/9 second 9/1 first dark labels/lugsills stringcourse, north/south pilaster divisions flat-arch windows, bowstring truss roof rear, brick chimney SW. Photo 1 interior only viewed.
MATCH: score90 point-in dist0 margin56.8; footprint 29.7x15.8m. Museum candidate north rejected point-in.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=29.7m at -0.9deg, v=15.8m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000810"; NAME='State Armory'; GERS="7a748469-76d5-43d8-8c84-9c8e70440617"
ANG=-0.9; EAVE=7.4; TOTAL=8.6; W=29.7; D=15.8
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.4, 0.26, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-107.54760283333333,40.51571066666667)
FOOTPRINTS=[
 {'gersId': '7a748469-76d5-43d8-8c84-9c8e70440617', 'version': 4, 'outline': [[-107.547764, 40.5156406], [-107.5474127, 40.5156363], [-107.5474097, 40.515779], [-107.5476334, 40.5157817], [-107.5476348, 40.5157124], [-107.5477624, 40.515714], [-107.547764, 40.5156406]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000467bbc900ee35ac0b2bedc820042444090fa46cf08e35ac0b290ca5e00424440d8c0b1c208e35ac0577bd80b05424440a0ccf56c0ce35ac009b07e2205424440b209d5720ce35ac022122add024244409f7e068a0ee35ac0700b96ea02424440467bbc900ee35ac0b2bedc8200424440",-107.54760283333333,40.51571066666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2-6,-D2,D2,EAVE,8.3,mat='roof'); s.box(W2-6,W2,-D2,D2,EAVE,TOTAL,mat='roof')
    #STAGE2
    for t in (0.42,0.5,0.58): s.win(Rt,t,0.85,4.6,6.9,'arch')
    for t in (0.16,0.26,0.74,0.84):
        s.win(Rt,t,0.9,4.6,6.7,'arch'); s.win(Rt,t,0.9,1.2,3.4,'arch')
    s.win(Rt,0.5,1.9,0.35,3.3,'door')
    for seg in (F,Bk):
        for t in (0.15,0.35,0.55,0.75,0.9):
            s.win(seg,t,1.0,4.6,6.7,'arch'); s.win(seg,t,1.0,1.2,3.4,'arch')
    #STAGE3
    s.box(W2-0.4,W2+0.25,-2.2,2.2,7.4,9.3,mat='wall')
    s.box(W2-0.3,W2+0.2,-D2,-D2+3.2,7.4,8.9,mat='accent'); s.box(W2-0.3,W2+0.2,D2-3.2,D2,7.4,8.9,mat='accent')
    s.band(-W2,W2,-D2,D2,7.0,7.4,mat='accent',off=0.12); s.band(-W2,W2,-D2,D2,3.75,4.05,mat='accent',off=0.1)
    s.steps(Rt,0.5,w=2.6,top=0.5,n=3)
    s.chimney(-W2+1.2,-D2+1.2,7.8,9.6,0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4/total 8.6m two-story armory, parapet 9.3m; Overture 4.76m rejected.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
