#!/usr/bin/env python3
"""Las Animas Post Office (07001392), 513 6th St., Las Animas.
Evidence (text+photos): 1-story+basement square 60x60ft buff brick post office, granite steps brick walls, hipped metal roof front third+flat rear, entry hipped canopy posts, 8/8 sash pilasters limestone sills/lintel/cornice. Photo1 viewed.
MATCH: candidate#0 score115.0 dist0.0m area327m2 name=Las Animas Post Office evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Las Animas Post Office'"]; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.3m at 179.6deg, v depth 18.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07001392'; NAME='Las Animas Post Office'; GERS='7a6b55a1-b363-4180-a2f2-a083415a529a'
ANG=179.6; EAVE=5.4; TOTAL=7.2; W=18.3; D=18.3
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.4, 0.45, 0.45, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.22304086, 38.06614614)
FOOTPRINTS=[{"gersId":'7a6b55a1-b363-4180-a2f2-a083415a529a',"version":3,"outline":[[-103.2231235, 38.0662112], [-103.2231248, 38.0660496], [-103.2229169, 38.0660486], [-103.2229156, 38.0662101], [-103.2231235, 38.0662112]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000005dec9a747ce59c08050cd9b790843404cbb3dad47ce59c0faf433507408434072ce3e4544ce59c02a79d047740843402af1ca3f44ce59c01b1593927908434005dec9a747ce59c08050cd9b79084340',-103.22304086,38.06614614)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.1,over=0.45)
    # Stage 2: openings/features
    for t in [0.125, 0.375, 0.625, 0.875]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,3.88,'rect')
        s.win(Bk,t,1.05,0.9,3.88,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,3.88,'rect'); s.win(Rt,t,1.0,0.9,3.88,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.box(-5.9,5.9,D2,D2+2.4,3.0,3.22,mat='roof')  # canopy/awning
    s.column(-5.1,D2+2.1,0,3.0,0.13); s.column(5.1,D2+2.1,0,3.0,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
