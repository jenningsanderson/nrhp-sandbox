#!/usr/bin/env python3
"""Sculpt South Canon High School (00001648), 1020 Park Ave., Canon City.
Evidence (text+photos): The school building is comprised of three levels—a partially below grade lower level with walls of regularly coursed rhyolite ashlar, an upper level of red brick laid in a running bond, and a half story within the hipped roof and its multiple dormers and gables. Dormers of various sizes and roof shapes pierce all four slopes of the main hipped roof. The rhyolite foundation walls are capped with a water table and a corbelled brick beltcourse encircles the building forming a sill course for the windows on the upper level. The dormer windows are multi-lights over two vertical lights. The gabled roof dormer windows have a raked upper sash that follows the roof slope and a portion of these raked upper sashes are covered with wood panels. A modern two-story building was constructed adjacent to its west side, while concrete sidewalks encircle the school building with large parking areas out front and at the rear.
MATCH: score 90.0 dist 0.0m area 877m2 margin 78.4; chosen GERS cb616023-e829-4da2-886b-a0a91e00e747 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.6m at 90.8deg, v depth 31.7m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, brick/stone; school cross gables. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='00001648'; NAME='South Canon High School'; GERS='cb616023-e829-4da2-886b-a0a91e00e747'
ANG=90.8; EAVE=6.8; TOTAL=16.2; W=27.6; D=31.7
WALL=[0.55, 0.4, 0.3, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/stone'
ANCHOR=(-105.22910196000001,38.435282889999996)
FOOTPRINTS=[{"gersId":'cb616023-e829-4da2-886b-a0a91e00e747',"version":4,"outline":[[-105.2293802, 38.435274], [-105.2291764, 38.4352762], [-105.2291745, 38.4351649], [-105.2289787, 38.435167], [-105.2289797, 38.4352237], [-105.2289448, 38.4352241], [-105.2289459, 38.4352871], [-105.2290264, 38.4352862], [-105.2290295, 38.4354648], [-105.2293835, 38.4354609], [-105.2293802, 38.435274]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000065564a2aae4e5ac04966f50eb7374340f6c07dd3aa4e5ac013dd6921b7374340f0a485cbaa4e5ac0fdeec27bb3374340c2fe4696a74e5ac033a6608db3374340aabc789aa74e5ac0d9f80269b5374340b6251708a74e5ac02cf75d6cb53743406943b40ca74e5ac0726fd97cb7374340eb7a585ea84e5ac037b34c75b73743406e14596ba84e5ac09347814fbd3743407daf2138ae4e5ac0e717ca2ebd37434065564a2aae4e5ac04966f50eb7374340',-105.22910196000001,38.435282889999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.062,1.05,0.9,2.8,'arch')
    s.win(Bk,0.062,1.0,0.9,2.8,'arch')
    s.win(F,0.188,1.05,0.9,2.8,'arch')
    s.win(Bk,0.188,1.0,0.9,2.8,'arch')
    s.win(F,0.312,1.05,0.9,2.8,'arch')
    s.win(Bk,0.312,1.0,0.9,2.8,'arch')
    s.win(F,0.438,1.5,0.12,2.75,'door')
    s.win(Bk,0.438,1.0,0.9,2.8,'arch')
    s.win(F,0.562,1.5,0.12,2.75,'door')
    s.win(Bk,0.562,1.0,0.9,2.8,'arch')
    s.win(F,0.688,1.05,0.9,2.8,'arch')
    s.win(Bk,0.688,1.0,0.9,2.8,'arch')
    s.win(F,0.812,1.05,0.9,2.8,'arch')
    s.win(Bk,0.812,1.0,0.9,2.8,'arch')
    s.win(F,0.938,1.05,0.9,2.8,'arch')
    s.win(Bk,0.938,1.0,0.9,2.8,'arch')
    s.win(Lf,0.056,1.0,0.9,2.8,'arch'); s.win(Rt,0.056,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.278,1.0,0.9,2.8,'arch'); s.win(Rt,0.278,1.0,0.9,2.8,'arch')
    s.win(Lf,0.389,1.0,0.9,2.8,'arch'); s.win(Rt,0.389,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.611,1.0,0.9,2.8,'arch'); s.win(Rt,0.611,1.0,0.9,2.8,'arch')
    s.win(Lf,0.722,1.0,0.9,2.8,'arch'); s.win(Rt,0.722,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    s.win(Lf,0.944,1.0,0.9,2.8,'arch'); s.win(Rt,0.944,1.0,0.9,2.8,'arch')
    s.win(F,0.062,1.05,4.05,5.95,'arch')
    s.win(Bk,0.062,1.0,4.05,5.95,'arch')
    s.win(F,0.188,1.05,4.05,5.95,'arch')
    s.win(Bk,0.188,1.0,4.05,5.95,'arch')
    s.win(F,0.312,1.05,4.05,5.95,'arch')
    s.win(Bk,0.312,1.0,4.05,5.95,'arch')
    s.win(F,0.438,1.05,4.05,5.95,'arch')
    s.win(Bk,0.438,1.0,4.05,5.95,'arch')
    s.win(F,0.562,1.05,4.05,5.95,'arch')
    s.win(Bk,0.562,1.0,4.05,5.95,'arch')
    s.win(F,0.688,1.05,4.05,5.95,'arch')
    s.win(Bk,0.688,1.0,4.05,5.95,'arch')
    s.win(F,0.812,1.05,4.05,5.95,'arch')
    s.win(Bk,0.812,1.0,4.05,5.95,'arch')
    s.win(F,0.938,1.05,4.05,5.95,'arch')
    s.win(Bk,0.938,1.0,4.05,5.95,'arch')
    s.win(Lf,0.056,1.0,4.05,5.95,'arch'); s.win(Rt,0.056,1.0,4.05,5.95,'arch')
    s.win(Lf,0.167,1.0,4.05,5.95,'arch'); s.win(Rt,0.167,1.0,4.05,5.95,'arch')
    s.win(Lf,0.278,1.0,4.05,5.95,'arch'); s.win(Rt,0.278,1.0,4.05,5.95,'arch')
    s.win(Lf,0.389,1.0,4.05,5.95,'arch'); s.win(Rt,0.389,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.611,1.0,4.05,5.95,'arch'); s.win(Rt,0.611,1.0,4.05,5.95,'arch')
    s.win(Lf,0.722,1.0,4.05,5.95,'arch'); s.win(Rt,0.722,1.0,4.05,5.95,'arch')
    s.win(Lf,0.833,1.0,4.05,5.95,'arch'); s.win(Rt,0.833,1.0,4.05,5.95,'arch')
    s.win(Lf,0.944,1.0,4.05,5.95,'arch'); s.win(Rt,0.944,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.chimney(7.7,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-6.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(6.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 16.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
