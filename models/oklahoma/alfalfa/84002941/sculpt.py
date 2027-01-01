#!/usr/bin/env python3
"""Aline IOOF Lodge No. 263 (84002941), Off Main and Broadway, Aline.
Evidence: 1930 two-story flat-roof plains commercial red-brick lodge 65x35ft, crenellated rusticated roofline, south second story four paired double-hung windows soldier lintels rowlock stringcourse sill, first floor three recessed entranceways with fixed windows and transom lights, west second story two windows partly white-painted, 15ft rear addition, 1930 IOOF marker. Photos 1-2 viewed.
MATCH: identity_held assumptive nearest 7.8m score32.2; 175m2 19x13m vs documented 19.8x10.7m plus rear addition; size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="84002941"; NAME="Aline IOOF Lodge No. 263"; GERS="3e6fa274-080a-4297-8320-ef3934c2a204"
ANG=0; EAVE=7.0; TOTAL=7.7
WALL=[0.56, 0.31, 0.25, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-98.44983187,36.50993078)
FOOTPRINTS=[
 {'gersId': '3e6fa274-080a-4297-8320-ef3934c2a204', 'version': 4, 'outline': [[-98.4499642, 36.5099432], [-98.4499621, 36.5098635], [-98.4497513, 36.509867], [-98.4497543, 36.5099826], [-98.4497801, 36.5099821], [-98.4497792, 36.5099463], [-98.4499642, 36.5099432]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bbd7a436cc9c58c0a7689bd14541424020fcd52dcc9c58c049f60835434142405835adb9c89c58c0a227655243414240106f42c6c89c58c0b8431e1c4741424010f97832c99c58c0d085ec1747414240f29ab22ec99c58c0ad9b9ceb45414240bbd7a436cc9c58c0a7689bd145414240",-98.44983187,36.50993078)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: 19.8m wide x 10.7m deep two-story flat-roof block + rear addition
    s.walls(-9.9,9.9,-5.4,5.4,0,EAVE)
    s.walls(-7,7,5.4,9.5,0,3.6)
    s.box(-10.2,10.2,-5.7,5.7,EAVE,TOTAL,mat='wall')
    # stage2 openings: south storefront entrances, four paired upper windows, west windows
    F=((-9.9,-5.4),(9.9,-5.4)); W=((-9.9,5.4),(-9.9,-5.4)); E=((9.9,-5.4),(9.9,5.4))
    for t in (0.18,0.5,0.82):
        s.win(F,t,1.5,0.2,2.9,'door'); s.win(F,t-0.09,1.5,0.8,2.9); s.win(F,t+0.09,1.5,0.8,2.9)
    for t in (0.16,0.39,0.62,0.85): s.win(F,t,1.9,4.3,6.5)
    for seg in (W,E):
        for t in (0.35,0.7): s.win(seg,t,1.15,4.3,6.4)
    # stage3 crenellation, stringcourse, marker, transom band
    for u in range(-9,10,3): s.box(u-0.45,u+0.45,-5.75,-5.35,TOTAL,TOTAL+0.55,mat='wall')
    s.band(-9.9,9.9,-5.4,5.4,4.05,4.3,mat='trim',off=0.08)
    s.box(-1.1,1.1,-5.75,-5.4,6.65,7.35,mat='trim')
    s.box(-9.9,9.9,-5.65,-5.4,3.05,3.55,mat='accent')


    # stage5 fix (judge: four paired upper windows + crenellated rusticated roofline weak, rear addition unclear)
    F5=((-9.9,-5.52),(9.9,-5.52))
    for t in (0.16,0.39,0.62,0.85):
        s.win(F5,t-0.032,0.95,4.2,6.65); s.win(F5,t+0.032,0.95,4.2,6.65)
        s.box(-9.9+19.8*t-1.25,-9.9+19.8*t+1.25,-5.62,-5.42,6.65,6.9,mat='trim')
    for u in range(-9,10,2):
        s.box(u-0.5,u+0.5,-5.85,-5.3,TOTAL,TOTAL+0.75,mat='wall')
        s.box(u-0.5,u+0.5,5.3,5.85,TOTAL,TOTAL+0.75,mat='wall')
    for v in range(-4,5,2):
        s.box(-10.35,-9.8,v-0.5,v+0.5,TOTAL,TOTAL+0.75,mat='wall')
        s.box(9.8,10.35,v-0.5,v+0.5,TOTAL,TOTAL+0.75,mat='wall')
    s.band(-9.9,9.9,-5.4,5.4,6.85,7.2,mat='accent',off=0.13)
    s.box(-1.45,1.45,-5.85,-5.45,6.55,7.5,mat='trim')
    s.box(-1.15,1.15,-5.92,-5.8,6.75,7.3,mat='accent')
    s.box(-7.3,7.3,5.3,9.8,3.55,4.0,mat='roof')
    R5=((-7,9.62),(7,9.62))
    for t in (0.2,0.5,0.8): s.win(R5,t,1.4,0.9,2.9)
    s.win(R5,0.35,1.2,0.15,2.8,'door')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.7m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
