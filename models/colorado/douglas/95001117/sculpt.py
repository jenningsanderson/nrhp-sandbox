#!/usr/bin/env python3
"""Sculpt Louviers Village Club (95001117), Jct. of Louviers Blvd. and First St., Louviers.
Evidence (text+photos): The building consists of a one and one-half story gabled-roof mass with hipped-roof extension; this forms the primary part or main building (approximately 4,260 square feet). A one-story wing (approximately 1,630 square feet), lies parallel to the main building and is attached to it by a covered walkway. The Village Club design reflects the Craftsman style2 , with dominant steeplypitched (approximately 45 degrees) gables, multi-level eaves, large exterior chimney, and multiple gabled roof dormers. The building facade features plain wood shingles and stucco cladding. In both the main building and the wing, a gable-roofed mass is set cross-wise to a hipped-roof extension. The building's foundation consists of poured concrete walls and monolithic concrete piers.
MATCH: score 31.7 dist 8.3m area 723m2 margin 27.2; chosen GERS 6a37dadc-e019-48ef-8c03-d1e13dcdd793 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 30.1m at 94.1deg, v depth 24.0m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, stucco/wood; village club dormers, chimney. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95001117'; NAME='Louviers Village Club'; GERS='6a37dadc-e019-48ef-8c03-d1e13dcdd793'
ANG=94.1; EAVE=6.8; TOTAL=15.0; W=30.1; D=24.0
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/wood'
ANCHOR=(-105.00678978,39.47612495)
FOOTPRINTS=[{"gersId":'6a37dadc-e019-48ef-8c03-d1e13dcdd793',"version":2,"outline":[[-105.0069762, 39.4763147], [-105.0069503, 39.4760325], [-105.0068595, 39.4760375], [-105.0068718, 39.4761714], [-105.0068078, 39.4761749], [-105.0067938, 39.4760225], [-105.006639, 39.4760309], [-105.0066424, 39.476068], [-105.0066664, 39.4760667], [-105.0066906, 39.4763304], [-105.0069762, 39.4763147]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000006cb64d4c72405ac0528d4de1f7bc4340a2ccabdf71405ac0a4aa09a2eebc4340af0ad46270405ac0b515fbcbeebc4340f0106b9670405ac03025372ff3bc4340e596fb896f405ac08956934cf3bc43403234434f6f405ac080d4264eeebc434034f8fbc56c405ac056b19d94eebc434016b13ed46c405ac00856d5cbefbc4340da7ee8386d405ac0799bedc0efbc4340330c699e6d405ac0990b0165f8bc43406cb64d4c72405ac0528d4de1f7bc4340',-105.00678978,39.47612495)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'arch')
    s.win(Bk,0.056,1.0,0.9,2.8,'arch')
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.278,1.05,0.9,2.8,'arch')
    s.win(Bk,0.278,1.0,0.9,2.8,'arch')
    s.win(F,0.389,1.05,0.9,2.8,'arch')
    s.win(Bk,0.389,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.611,1.05,0.9,2.8,'arch')
    s.win(Bk,0.611,1.0,0.9,2.8,'arch')
    s.win(F,0.722,1.05,0.9,2.8,'arch')
    s.win(Bk,0.722,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.944,1.05,0.9,2.8,'arch')
    s.win(Bk,0.944,1.0,0.9,2.8,'arch')
    s.win(Lf,0.071,1.0,0.9,2.8,'arch'); s.win(Rt,0.071,1.0,0.9,2.8,'arch')
    s.win(Lf,0.214,1.0,0.9,2.8,'arch'); s.win(Rt,0.214,1.0,0.9,2.8,'arch')
    s.win(Lf,0.357,1.0,0.9,2.8,'arch'); s.win(Rt,0.357,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.643,1.0,0.9,2.8,'arch'); s.win(Rt,0.643,1.0,0.9,2.8,'arch')
    s.win(Lf,0.786,1.0,0.9,2.8,'arch'); s.win(Rt,0.786,1.0,0.9,2.8,'arch')
    s.win(Lf,0.929,1.0,0.9,2.8,'arch'); s.win(Rt,0.929,1.0,0.9,2.8,'arch')
    s.win(F,0.056,1.05,4.05,5.95,'arch')
    s.win(Bk,0.056,1.0,4.05,5.95,'arch')
    s.win(F,0.167,1.05,4.05,5.95,'arch')
    s.win(Bk,0.167,1.0,4.05,5.95,'arch')
    s.win(F,0.278,1.05,4.05,5.95,'arch')
    s.win(Bk,0.278,1.0,4.05,5.95,'arch')
    s.win(F,0.389,1.05,4.05,5.95,'arch')
    s.win(Bk,0.389,1.0,4.05,5.95,'arch')
    s.win(F,0.5,1.05,4.05,5.95,'arch')
    s.win(Bk,0.5,1.0,4.05,5.95,'arch')
    s.win(F,0.611,1.05,4.05,5.95,'arch')
    s.win(Bk,0.611,1.0,4.05,5.95,'arch')
    s.win(F,0.722,1.05,4.05,5.95,'arch')
    s.win(Bk,0.722,1.0,4.05,5.95,'arch')
    s.win(F,0.833,1.05,4.05,5.95,'arch')
    s.win(Bk,0.833,1.0,4.05,5.95,'arch')
    s.win(F,0.944,1.05,4.05,5.95,'arch')
    s.win(Bk,0.944,1.0,4.05,5.95,'arch')
    s.win(Lf,0.071,1.0,4.05,5.95,'arch'); s.win(Rt,0.071,1.0,4.05,5.95,'arch')
    s.win(Lf,0.214,1.0,4.05,5.95,'arch'); s.win(Rt,0.214,1.0,4.05,5.95,'arch')
    s.win(Lf,0.357,1.0,4.05,5.95,'arch'); s.win(Rt,0.357,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.643,1.0,4.05,5.95,'arch'); s.win(Rt,0.643,1.0,4.05,5.95,'arch')
    s.win(Lf,0.786,1.0,4.05,5.95,'arch'); s.win(Rt,0.786,1.0,4.05,5.95,'arch')
    s.win(Lf,0.929,1.0,4.05,5.95,'arch'); s.win(Rt,0.929,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-8.3,D2),(8.3,D2),(8.3,D2+1.9),(-8.3,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-8.3,D2),(8.3,D2),(8.3,D2+1.9),(-8.3,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-8.05,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(8.05,D2+1.65,0.45,2.95,0.12)
    s.chimney(8.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-7.5,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(7.5,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 15.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
