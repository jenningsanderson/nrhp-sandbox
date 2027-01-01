#!/usr/bin/env python3
"""Russell Gulch I.O.O.F. Hall No. 47--Wagner and Askew (11000903), 81 Russell Gulch Rd., Russell Gulch.
Evidence (text-only (Photos PDF not digitized)): 1895 two-story masonry two-part commercial block 30x60ft flat roof, red brick south main facade, rubble stone remaining 2ft walls, storefront central recessed entry flanked plate-glass display windows transom band molded cornice brackets cast-iron pilasters, brick course at second-story sills, two sets 2/2 windows flanking centered stone IOOF plaque, corbelled brick cornice, east rear door+window, four brick chimneystacks east two west, west no fenestration, rear rubble stone upper door. Photos PDF not digitized.
MATCH: score90 point-in dist0 margin62.6; footprint 19.5x10.4m vs text 18.3x9.1m close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=19.5m at 93.9deg, v=10.4m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000903"; NAME='Russell Gulch I.O.O.F. Hall No. 47--Wagner and Askew'; GERS="a0eb6eeb-30d6-4838-9df3-a433dca93e9a"
ANG=93.9; EAVE=7.6; TOTAL=8.2; W=19.5; D=10.4
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.75, 0.7, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-105.534897075,39.780247925)
FOOTPRINTS=[
 {'gersId': 'a0eb6eeb-30d6-4838-9df3-a433dca93e9a', 'version': 1, 'outline': [[-105.5349497, 39.7801566], [-105.5348289, 39.7801629], [-105.5348445, 39.7803393], [-105.5349652, 39.7803329], [-105.5349497, 39.7801566]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000052a0aa9d3c625ac01861e52bdce34340299dfea23a625ac0b986be60dce3434083fc6ce43a625ac04ba47e28e2e34340e19fadde3c625ac015bfcef2e1e3434052a0aa9d3c625ac01861e52bdce34340",-105.534897075,39.780247925)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')
    #STAGE2
    s.win(Lf,0.22,2.6,0.7,3.1); s.win(Lf,0.78,2.6,0.7,3.1)
    s.win(Lf,0.5,1.5,0.15,3.1,'door')
    for t in (0.22,0.5,0.78): s.win(Lf,t,2.2,3.25,3.75)
    for t in (0.2,0.36,0.64,0.8): s.win(Lf,t,0.95,4.6,6.7,'arch')
    s.win(F,0.82,0.95,4.6,6.7,'arch'); s.win(F,0.82,1.05,0.15,2.5,'door')
    s.win(Rt,0.3,1.05,3.8,6.0,'door')
    #STAGE3
    s.band(-W2,W2,-D2,D2,3.85,4.2,mat='trim',off=0.12); s.band(-W2,W2,-D2,D2,7.15,7.65,mat='trim',off=0.16)
    s.box(-W2-0.12,-W2+0.12,-0.55,0.55,4.9,6.4,mat='accent')
    for u in (-7,-3.5,3.5,7): s.chimney(u,D2-0.7,7.6,9.0,0.75,mat='wall')
    for u in (-5,5): s.chimney(u,-D2+0.7,7.6,9.0,0.75,mat='wall')
    s.brackets(Lf,3.95,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/total 8.2m two-story commercial inferred; chimneys 9.0m.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
