#!/usr/bin/env python3
"""Joy Lee Apartment Building and Annex (97000256), 317 Carolina Beach Ave., N., Carolina Beach.
Evidence: NPS PDFs not-digitized placeholders. NC HPO nomination extract (NH0628) + current description: 1945 two-story double-pile stuccoed concrete-block apartment building, east-facing (+v), fanciful concrete balustrades/walls, Art Deco centred portico over front entry added 1957, parapeted roof; 1948 two-story double-pile Modern Movement annex of four apartments with cantilevered roof; today bright yellow with aqua/white accents, seahorse sign (lettering/sign not modelled). Both contributing buildings modelled; annex orientation approximated in main frame.
MATCH: No candidate within 25 m. Chosen pair by address/size convergence: main candidate 1 (score 7.8, dist 32.2 m, 147.1 m2, long facade facing avenue) as primary GERS, annex candidate 2 (score 3.6, dist 36.4 m, 116.5 m2) SE of main; small 52.1 m2 candidate 0 rejected as pool/auxiliary structure. Identity held.
Frame: u width 14.7m at -73.5deg, v depth 10.0m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97000256"; NAME='Joy Lee Apartment Building and Annex'; GERS="cabe2631-5791-4d1b-949c-99ab5412d12c"
ANG=-73.5; EAVE=6.3; TOTAL=7.1; W=14.7; D=10.0
WALL=[0.95, 0.78, 0.28, 1]; ROOF=[0.55, 0.72, 0.7, 1]; ACCENT=[0.96, 0.96, 0.94, 1]; TEXTURE="stucco"
ANCHOR=(-77.8909876,34.0376773)
FOOTPRINTS=[{'gersId': 'cabe2631-5791-4d1b-949c-99ab5412d12c', 'version': 2, 'outline': [[-77.8910203, 34.0377513], [-77.8910635, 34.0376298], [-77.8909549, 34.0376033], [-77.8909117, 34.0377248], [-77.8910203, 34.0377513]]}, {'gersId': '77c30d6f-6d6f-43ef-900d-87480ec6a6ae', 'version': 2, 'outline': [[-77.8908719, 34.0374734], [-77.8907404, 34.0374352], [-77.8907079, 34.0375122], [-77.8908394, 34.0375503], [-77.8908719, 34.0374734]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009d24027a067953c0d470db08d504414032ca332f077953c0712da40dd1044140806db367057953c060dc572fd0044140ecc781b2047953c0c31f8f2ad40441409d24027a067953c0d470db08d5044140",-77.8909876,34.0376773)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)  # 1945 main block
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='wall')  # parapet cap
    # 1948 annex SE of main (offset u+24.8, v+11.8 from footprint anchors), rotated plan approx.
    ax,ay=24.8,11.8
    s.prism([(ax-6.0,ay-3.2),(ax+3.4,ay-6.2),(ax+6.0,ay+3.2),(ax-3.4,ay+6.2)],0,EAVE-0.25,mat='wall',cap='roof')
    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,1.25,0.9,2.6); s.win(F,t,1.25,3.9,5.7)
        s.win(Bk,t,1.25,0.9,2.6); s.win(Bk,t,1.25,3.9,5.7)
    s.win(F,0.5,1.6,0.15,2.8,'door'); s.win(F,0.5,1.4,3.9,5.7,'door')
    seg=((24.8+3.4,11.8-6.2),(24.8+6.0,11.8+3.2))  # annex east face
    for t in (0.22,0.5,0.78):
        s.win(seg,t,1.2,0.9,2.6); s.win(seg,t,1.2,3.9,5.7)
    for u in (-2.0,2.0):  # Deco centred portico
        s.column(u,D2+1.15,0.15,3.35,0.24)
    s.box(-2.7,2.7,D2,D2+1.7,3.35,3.85,mat='trim')
    s.box(-1.5,1.5,D2+0.2,D2+1.55,3.85,4.55,mat='trim')  # stepped Deco crest
    s.rail(((-W2+0.4,D2+0.55),(W2-0.4,D2+0.55)),3.15,4.0,n=15)  # concrete balustrade approx.
    s.cyl(W2+1.15,D2-0.6,0.85,0,6.0,mat='trim',seg=10)  # spiral-stair drum approx.
    s.band(-W2,W2,-D2,D2,5.95,6.3,mat='trim',off=0.10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 7.1m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
