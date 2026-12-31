#!/usr/bin/env python3
"""Thompson Mortuary Chapel (82000348), 737 Main St., Gooding, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1939 one-story Art Moderne mortuary, 35ft Main St frontage x 90ft side, irregular rectangle with projections, lower brick front outset with rounded corners and curved glass-block windows in recessed bays, centred glass/sidelighted entry between multi-light steel casements, concrete steps with streamlined rails, round metal marquee with deco crest, inset string courses, taller plain-stucco main block set back. Photo viewed from northeast.
MATCH: Chosen 9d7ba897 v2 score13.1 dist26.9m area797.7m2: only candidate within 400m, identity by elimination, assumptive/merged flagged (outline 23x43.6m contains more than the 10.7x27.4m chapel; also second candidate for Trinity 82000349, duplicate-GERS flag - Trinity sculpted on its own nearest 37229ac0, this GERS used here). Rejected all others 400m+ away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 10.7m at 90deg, v depth 27.4m.
STAGE-5 RE-ROOT (match-bug correction): corrected top candidate eab669fb v2 score21.1 dist18.9m area479.2m2 replaces wrong footprint ~60-150m from NRHP point. Identity check: outline E-W depth 27.8m~documented 90ft side; front east to Main St. Anchor=vertex-mean [-114.7133565, 42.93786675].
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000348"; NAME='Thompson Mortuary Chapel'; GERS="eab669fb-58d0-49d4-9615-50fddf99a435"
ANG=-90; EAVE=4.3; TOTAL=5.6; W=10.7; D=27.4
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.52, 0.32, 0.24, 1]; ACCENT=[0.55, 0.68, 0.66, 1]; TEXTURE="stucco"  # wall=plain stucco main block, roof=brick front, accent=glass block
ANCHOR=(-114.7133565,42.93786675)
FOOTPRINTS=[
 {'gersId': 'eab669fb-58d0-49d4-9615-50fddf99a435', 'version': 2, 'outline': [[-114.713514, 42.937993], [-114.713512, 42.937776], [-114.713307, 42.937777], [-114.713307, 42.93778], [-114.713173, 42.937781], [-114.713174, 42.937917], [-114.713432, 42.937916], [-114.713433, 42.937994], [-114.713514, 42.937993]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003ecf9f36aaad5cc03f709527107845406d533c2eaaad5cc0a27c410b09784540814067d2a6ad5cc072f8a41309784540814067d2a6ad5cc0e36bcf2c09784540f9d85da0a4ad5cc0b4e7323509784540e1968fa4a4ad5cc064ae0caa0d784540dffab0dea8ad5cc09432a9a10d784540c7b8e2e2a8ad5cc010ecf82f107845403ecf9f36aaad5cc03f70952710784540",-114.7133565,42.93786675)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,4.0,0,TOTAL-0.7)  # taller plain-stucco main block set back
    s.walls(-W2,W2,4.0,D2,0,EAVE,mat='roof')  # lower brick front outset
    s.box(-W2,W2,-D2,4.0,TOTAL-0.7,TOTAL-0.45,mat='trim')
    s.box(-W2,W2,4.0,D2,EAVE-0.18,EAVE,mat='trim')
    s.walls(W2,W2+1.8,-D2,-D2+6.0,0,3.6)  # garage/morgue outset, right rear (reduced)
    s.walls(-W2-1.6,-W2,-2.0,5.0,0,3.6)  # family-room outset, left (reduced)
    for sx in (-1,1):  # rounded front corners with curved glass-block wrap
     s.cyl(sx*(W2-0.9),D2-0.9,0.92,0,EAVE,mat='roof',seg=14)
     s.cyl(sx*(W2-0.9),D2-0.9,0.97,1.0,3.5,mat='accent',seg=14)
    F=((-W2,D2),(W2,D2))
    s.win(F,0.5,1.7,0.5,3.4,'door')
    for t in (0.27,0.73): s.win(F,t,1.7,1.2,3.4)  # multi-light steel casements flanking entry
    for t in (0.25,0.5,0.75):
     s.win(((-W2,D2),(-W2,-D2)),t,1.4,1.4,3.6)
     s.win(((W2,-D2),(W2,D2)),t,1.4,1.4,3.6)
    for h in (3.55,3.78,4.0): s.band(-W2,W2,4.0,D2,h,h+0.13,mat='trim',off=0.1)  # inset string courses
    s.cyl(0,D2+0.7,2.1,3.55,3.78,mat='trim',seg=16)
    s.box(-0.5,0.5,D2+0.5,D2+0.9,3.78,4.35,mat='accent')
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 5.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
