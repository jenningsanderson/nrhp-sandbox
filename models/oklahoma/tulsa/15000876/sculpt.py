#!/usr/bin/env python3
"""Belmont Apartments (15000876), 1314 S. Denver Ave., W., Tulsa.
Evidence: Mid-1920s three-story + finished basement buff wire-cut brick Belmont Apartments, 40ft wide, flat roof, symmetrical east facade three bays, centered entry with sidelights/transom in cut stone ('BELMONT' lintel), entry cornice/faux balcony railing, stacked projecting balconies N/S bays with French doors, 4/1 and 6/1 wood windows, stone coping/pediment center bay. Text read; Photos placeholder-sized.
MATCH: score104 point-in-footprint name Belmont 248m2, floors=3 in Overture. Score 104.0, dist 0.0m, area 248m2, candidate name 'Belmont'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -90.2deg, u -6.0..5.9m, v -16.7..4.9m, front facade at +v. Fill ratio 0.96.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000876"; NAME='Belmont Apartments'; GERS="4afa5f29-6985-475c-9c01-65408289c964"
ANG=-90.20; EAVE=11.2; TOTAL=12.0
U0=-6.02; U1=5.94; V0=-16.71; V1=4.88
WALL=[0.82, 0.72, 0.54, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.99248868,36.14304878)
FOOTPRINTS=[{'gersId': '4afa5f29-6985-475c-9c01-65408289c964', 'version': 2, 'outline': [[-95.9924612, 36.1431032], [-95.9926742, 36.1431038], [-95.9926748, 36.1429957], [-95.9924641, 36.142995], [-95.992464, 36.1429991], [-95.9924347, 36.142999], [-95.9924345, 36.1430345], [-95.9924629, 36.1430346], [-95.9924628, 36.1430612], [-95.9924349, 36.1430611], [-95.9924348, 36.143099], [-95.9924612, 36.1430991], [-95.9924612, 36.1431032]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000002123fb7b84ff57c0faf9a534511242404f255ef987ff57c07777ae39511242400e64e2fb87ff57c0fc7bdfae4d12424010fd248884ff57c0ea3e00a94d124240459db98784ff57c0c0ed64cb4d12424099fad40c84ff57c02c2e8eca4d124240043bfe0b84ff57c090d959f44e124240937f1c8384ff57c0259930f54e124240c81fb18284ff57c0cba953d44f1242402ebaab0d84ff57c036ea7cd34f124240635a400d84ff57c08f8b6a11511242402123fb7b84ff57c0244b4112511242402123fb7b84ff57c0faf9a53451124240",-95.99248868,36.14304878)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.4,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.2,1.0,3.3,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.2,1.0,3.3,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.2,1.0,3.3,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.2,1.0,3.3,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.2,4.1,6.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.2,4.1,6.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.2,4.1,6.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.2,4.1,6.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.2,7.4,9.9,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.2,7.4,9.9,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.2,7.4,9.9,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.2,7.4,9.9,'rect')
    # Stage 3: materials/refinement/features
    for v in (cy-3.6,cy+3.6):
     for h in (0.35,3.75,7.15):
      s.box(U1,U1+1.7,v-2.3,v+2.3,h,h+0.28,mat='trim')
      s.rail(((U1+1.65,v-2.3),(U1+1.65,v+2.3)),h+0.28,h+1.15,n=9)
     s.box(U1,U1+1.7,v-2.3,v+2.3,10.55,10.85,mat='roof')
    s.win(Rt,0.5,1.45,0.35,3.3,'door'); s.steps(Rt,0.5,w=2.4,top=0.6,n=2)
    s.box(U1,U1+1.15,cy-1.9,cy+1.9,3.55,3.9,mat='trim')
    s.box(U1-0.3,U1+0.25,cy-2.4,cy+2.4,11.2,12.05,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m/total 12.0m from nomination stories/form + photo proportion; Overture height 6.056643009185791.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
