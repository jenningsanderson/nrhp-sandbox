#!/usr/bin/env python3
"""Central School Auditorium and Gymnasium (96000274), 612 First Ave., Monte Vista.
Evidence (text+photos): 1938 Mission/Spanish Colonial Revival auditorium/gym 15017 sq ft faces north, vitrified red brick, multiple roofs behind 2ft parapet angled coping, buttressing curvilinear parapets round window, recessed multi-light bays, 3-bay north front central projecting entrance buttresses curvilinear parapet canopy 7 steps 3 doors. Photo 1 viewed (distant).
MATCH: point-in score90; chosen GERS 7fd698e0-c525-4f19-ba48-727560d7a8e9 v2 score90.0 dist0.0m area1027.5m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 43.0m at 90.3deg, v depth 32.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='96000274'; NAME='Central School Auditorium and Gymnasium'; GERS='7fd698e0-c525-4f19-ba48-727560d7a8e9'
ANG=90.3; EAVE=8.0; TOTAL=9.2; W=43.0; D=32.1
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-106.150363528, 37.579522736)
FOOTPRINTS=[{"gersId":'7fd698e0-c525-4f19-ba48-727560d7a8e9',"version":2,"outline":[[-106.150436, 37.579341], [-106.1504359, 37.5793311], [-106.1501445, 37.5793324], [-106.150146, 37.5795258], [-106.1501843, 37.5795257], [-106.1501857, 37.5797132], [-106.1501969, 37.5797132], [-106.1502417, 37.579713], [-106.1502651, 37.5797211], [-106.1502952, 37.5797209], [-106.1503297, 37.5797208], [-106.1503469, 37.5797125], [-106.1504013, 37.5797122], [-106.1504005, 37.5796045], [-106.1503999, 37.5795217], [-106.1504306, 37.5795215], [-106.1504302, 37.5794772], [-106.1504389, 37.5794772], [-106.1504387, 37.5794568], [-106.1505095, 37.5794565], [-106.1505089, 37.5793739], [-106.1504885, 37.579374], [-106.1504882, 37.5793407], [-106.1504797, 37.5793407], [-106.1504654, 37.5793408], [-106.150436, 37.579341]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001a000000070951bea0895ac0b01d8cd827ca42403da9e5bda0895ac02107808527ca4240274badf79b895ac0b0c1679027ca424004e8f7fd9b895ac01818c3e62dca4240da379c9e9c895ac08358ece52dca4240eb747ba49c895ac09e87c90a34ca42407a5d75d39c895ac09e87c90a34ca4240b5ff5c8f9d895ac074081c0934ca4240bb8e82f19d895ac08ca60e4d34ca4240bb2fc26f9e895ac06227614b34ca4240854776009f895ac0cd678a4a34ca424085a39a489f895ac08c4aea0434ca4240a831c62ca0895ac0ce0b660234ca424055336b29a0895ac0a60ef27a30ca424096f4e626a0895ac042695ec42dca424055d4aaa7a0895ac018eab0c22dca42402b55fda5a0895ac08a63134f2cca4240f5e27acaa0895ac08a63134f2cca42406023a4c9a0895ac0f0b8f2a32bca4240300f99f2a1895ac0317a6ea12bca424072d014f0a1895ac0f75388ec28ca4240247b849aa1895ac08c135fed28ca4240c55b4299a1895ac0f2de07d627ca4240908d9b75a1895ac0f2de07d627ca42407e0ba139a1895ac0869eded627ca4240070951bea0895ac0b01d8cd827ca4240',-106.150363528,37.579522736)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.55,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.55,"arch")
    s.win(Bk,0.12,1.05,0.9,3.55,"arch")
    s.win(Bk,0.88,1.05,0.9,3.55,"arch")
    s.win(Lf,0.18,1.0,0.9,3.55,"arch"); s.win(Rt,0.18,1.0,0.9,3.55,"arch")
    s.win(Lf,0.308,1.0,0.9,3.55,"arch"); s.win(Rt,0.308,1.0,0.9,3.55,"arch")
    s.win(Lf,0.436,1.0,0.9,3.55,"arch"); s.win(Rt,0.436,1.0,0.9,3.55,"arch")
    s.win(Lf,0.564,1.0,0.9,3.55,"arch"); s.win(Rt,0.564,1.0,0.9,3.55,"arch")
    s.win(Lf,0.692,1.0,0.9,3.55,"arch"); s.win(Rt,0.692,1.0,0.9,3.55,"arch")
    s.win(Lf,0.82,1.0,0.9,3.55,"arch"); s.win(Rt,0.82,1.0,0.9,3.55,"arch")
    s.win(F,0.12,1.25,5.0,7.55,"arch")
    s.win(F,0.5,1.25,5.0,7.55,"arch")
    s.win(F,0.88,1.25,5.0,7.55,"arch")
    s.win(Bk,0.12,1.05,5.0,7.55,"arch")
    s.win(Bk,0.88,1.05,5.0,7.55,"arch")
    s.win(Lf,0.18,1.0,5.0,7.55,"arch"); s.win(Rt,0.18,1.0,5.0,7.55,"arch")
    s.win(Lf,0.308,1.0,5.0,7.55,"arch"); s.win(Rt,0.308,1.0,5.0,7.55,"arch")
    s.win(Lf,0.436,1.0,5.0,7.55,"arch"); s.win(Rt,0.436,1.0,5.0,7.55,"arch")
    s.win(Lf,0.564,1.0,5.0,7.55,"arch"); s.win(Rt,0.564,1.0,5.0,7.55,"arch")
    s.win(Lf,0.692,1.0,5.0,7.55,"arch"); s.win(Rt,0.692,1.0,5.0,7.55,"arch")
    s.win(Lf,0.82,1.0,5.0,7.55,"arch"); s.win(Rt,0.82,1.0,5.0,7.55,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.82,4.05,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 9.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
