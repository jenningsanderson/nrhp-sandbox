#!/usr/bin/env python3
"""Sculpt Marble High School (89000989), 412 Main St., Marble.
Evidence (text+photos): A pattern-book school similar to others of that era, the Marble High School exhibits Craftsman-style influences, which can be seen in the form of its overhanging eaves, elephantine marble porch piers, and nine-over-one windows. The Marble High School is a symmetrically-arranged, two-story, side-gabled, wood frame building with a raised marble foundation and a marble porch. The building footprint is U-shaped; the inset bay at the rear of the building leads to an entrance to the furnace room. Carved wooden brackets on each side of the top of the porch piers support the overhanging eaves of the porch roof. The foundation level of the building is constructed of similar laid stone. On top of the porch roof is a small, cupola-like bell tower.
MATCH: score 51.2 dist 8.1m area 440m2 margin 7.1; chosen GERS dd71c730-0829-440f-8ce1-2c1a398c93ce v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.3m at 0.4deg, v depth 16.1m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; school, entry tower porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='89000989'; NAME='Marble High School'; GERS='dd71c730-0829-440f-8ce1-2c1a398c93ce'
ANG=0.4; EAVE=6.8; TOTAL=12.3; W=27.3; D=16.1
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.19288648181818,39.07168588181818)
FOOTPRINTS=[{"gersId":'dd71c730-0829-440f-8ce1-2c1a398c93ce',"version":2,"outline":[[-107.1929889, 39.0717358], [-107.193094, 39.0717353], [-107.1930932, 39.0716278], [-107.1930011, 39.0716282], [-107.193001, 39.0716139], [-107.1929713, 39.071614], [-107.1929711, 39.0715921], [-107.1928672, 39.0715926], [-107.1928673, 39.0716156], [-107.1927863, 39.071616], [-107.1927865, 39.0716433], [-107.1927339, 39.0716435], [-107.1927344, 39.0717247], [-107.1927676, 39.0717245], [-107.1927677, 39.0717413], [-107.1927978, 39.0717412], [-107.1927979, 39.0717591], [-107.1928485, 39.0717589], [-107.1928484, 39.0717369], [-107.1928947, 39.0717367], [-107.1928948, 39.0717542], [-107.192989, 39.0717538], [-107.1929889, 39.0717358]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000170000006d7f1dee59cc5ac0e87981a32e89434072c3efa65bcc5ac000bc4f9f2e8943401fc594a35bcc5ac0023e89192b894340e42549215acc5ac0553ce41c2b89434019c6dd205acc5ac03238efa42a89434043a44ba459cc5ac0c6f7c5a52a894340aee474a359cc5ac0731310ee29894340261eabef57cc5ac05cd141f229894340f17d16f057cc5ac014f131b32a8943407a67599c56cc5ac067ef8cb62a8943400f27309d56cc5ac01f3d8f9b2b894340275591c055cc5ac049bc3c9d2b8943401c34aac255cc5ac05f6864462e8943409e6eea4d56cc5ac036e9b6442e89434069ce554e56cc5ac0e2a2a4d12e894340686f95cc56cc5ac04de3cdd02e89434033cf00cd56cc5ac05fd8f5662f8943404a253ca157cc5ac0355948652f89434080c5d0a057cc5ac04db5bbac2e8943409704036358cc5ac024360eab2e89434062646e6358cc5ac0e22cdb3d2f89434037df88ee59cc5ac08f2e803a2f8943406d7f1dee59cc5ac0e87981a32e894340',-107.19288648181818,39.07168588181818)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.062,1.05,0.9,2.8,'rect')
    s.win(Bk,0.062,1.0,0.9,2.8,'rect')
    s.win(F,0.188,1.05,0.9,2.8,'rect')
    s.win(Bk,0.188,1.0,0.9,2.8,'rect')
    s.win(F,0.312,1.05,0.9,2.8,'rect')
    s.win(Bk,0.312,1.0,0.9,2.8,'rect')
    s.win(F,0.438,1.5,0.12,2.75,'door')
    s.win(Bk,0.438,1.0,0.9,2.8,'rect')
    s.win(F,0.562,1.5,0.12,2.75,'door')
    s.win(Bk,0.562,1.0,0.9,2.8,'rect')
    s.win(F,0.688,1.05,0.9,2.8,'rect')
    s.win(Bk,0.688,1.0,0.9,2.8,'rect')
    s.win(F,0.812,1.05,0.9,2.8,'rect')
    s.win(Bk,0.812,1.0,0.9,2.8,'rect')
    s.win(F,0.938,1.05,0.9,2.8,'rect')
    s.win(Bk,0.938,1.0,0.9,2.8,'rect')
    s.win(Lf,0.1,1.0,0.9,2.8,'rect'); s.win(Rt,0.1,1.0,0.9,2.8,'rect')
    s.win(Lf,0.3,1.0,0.9,2.8,'rect'); s.win(Rt,0.3,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.7,1.0,0.9,2.8,'rect'); s.win(Rt,0.7,1.0,0.9,2.8,'rect')
    s.win(Lf,0.9,1.0,0.9,2.8,'rect'); s.win(Rt,0.9,1.0,0.9,2.8,'rect')
    s.win(F,0.062,1.05,4.05,5.95,'rect')
    s.win(Bk,0.062,1.0,4.05,5.95,'rect')
    s.win(F,0.188,1.05,4.05,5.95,'rect')
    s.win(Bk,0.188,1.0,4.05,5.95,'rect')
    s.win(F,0.312,1.05,4.05,5.95,'rect')
    s.win(Bk,0.312,1.0,4.05,5.95,'rect')
    s.win(F,0.438,1.05,4.05,5.95,'rect')
    s.win(Bk,0.438,1.0,4.05,5.95,'rect')
    s.win(F,0.562,1.05,4.05,5.95,'rect')
    s.win(Bk,0.562,1.0,4.05,5.95,'rect')
    s.win(F,0.688,1.05,4.05,5.95,'rect')
    s.win(Bk,0.688,1.0,4.05,5.95,'rect')
    s.win(F,0.812,1.05,4.05,5.95,'rect')
    s.win(Bk,0.812,1.0,4.05,5.95,'rect')
    s.win(F,0.938,1.05,4.05,5.95,'rect')
    s.win(Bk,0.938,1.0,4.05,5.95,'rect')
    s.win(Lf,0.1,1.0,4.05,5.95,'rect'); s.win(Rt,0.1,1.0,4.05,5.95,'rect')
    s.win(Lf,0.3,1.0,4.05,5.95,'rect'); s.win(Rt,0.3,1.0,4.05,5.95,'rect')
    s.win(Lf,0.5,1.0,4.05,5.95,'rect'); s.win(Rt,0.5,1.0,4.05,5.95,'rect')
    s.win(Lf,0.7,1.0,4.05,5.95,'rect'); s.win(Rt,0.7,1.0,4.05,5.95,'rect')
    s.win(Lf,0.9,1.0,4.05,5.95,'rect'); s.win(Rt,0.9,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-7.5,D2),(7.5,D2),(7.5,D2+1.9),(-7.5,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-7.5,D2),(7.5,D2),(7.5,D2+1.9),(-7.5,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-7.25,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(7.25,D2+1.65,0.45,2.95,0.12)
    s.chimney(7.6,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-6.8,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(6.8,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 12.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
