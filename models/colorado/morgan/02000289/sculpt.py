#!/usr/bin/env python3
"""Morgan County Courthouse and Jail (02000289), 225 Ensign and 218 West Kiowa, Fort Morgan.
Evidence (text+photos): Moderne/Deco courthouse compound approx 80x135ft 2-story+raised basement, flat composition roof brick parapets, blond brick, paired metal sash pilasters recessed spandrels, 3-story central bay stepped tiers pyramid tower roof; jail separate not modelled. Photo1 viewed.
MATCH: candidate#0 score102.9 dist0.0m area884m2 name=Morgan County Administration Building evidence=['point-in-footprint', 'dist 0.0m', "name-sim 0.51 'Morgan County Administration Building'"]; problem: none; jail building separate, not in footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 46.2m at 19.3deg, v depth 33.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='02000289'; NAME='Morgan County Courthouse and Jail'; GERS='e5ca559e-6b8a-48d0-bed9-8d7c8772d6ce'
ANG=19.3; EAVE=8.8; TOTAL=11.2; W=46.2; D=33.1
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.80329448461538, 40.24952235384615)
FOOTPRINTS=[{"gersId":'e5ca559e-6b8a-48d0-bed9-8d7c8772d6ce',"version":2,"outline":[[-103.8032392, 40.2496256], [-103.8035074, 40.2496243], [-103.8035061, 40.2494667], [-103.8034297, 40.249467], [-103.8034294, 40.2494261], [-103.8033663, 40.2494264], [-103.8033666, 40.2494673], [-103.8032366, 40.249468], [-103.8032364, 40.2494383], [-103.803015, 40.2494394], [-103.8030169, 40.2496585], [-103.8032395, 40.2496574], [-103.8032392, 40.2496256]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000005fb7634568f359c0481f4ebbf31f444004464daa6cf359c0b96466b0f31f4440bd68d9a46cf359c074f85a86ee1f4440a58867646bf359c03337df88ee1f4440466925636bf359c06922c731ed1f4440584d7c5a6af359c027614b34ed1f4440b86cbe5b6af359c0f175638bee1f4440d1fc7b3a68f359c003b34291ee1f44403c3da53968f359c0576f1e98ed1f4440a3cc069964f359c0bcaa58a1ed1f4440a9e8fea064f359c08f554acff41f4440bfd6a54668f359c0291a10c6f41f44405fb7634568f359c0481f4ebbf31f4440',-103.80329448461538,40.24952235384615)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.44,'rect')
        s.win(Bk,t,1.05,0.9,3.44,'rect')
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(Lf,t,1.0,0.9,3.44,'rect'); s.win(Rt,t,1.0,0.9,3.44,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,5.0,7.54,'rect')
        s.win(Bk,t,1.05,5.0,7.54,'rect')
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(Lf,t,1.0,5.0,7.54,'rect'); s.win(Rt,t,1.0,5.0,7.54,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.1,4.32,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 11.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
