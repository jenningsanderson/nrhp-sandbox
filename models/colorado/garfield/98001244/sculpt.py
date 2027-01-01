#!/usr/bin/env python3
"""Sculpt Glenwood Springs Hydroelectric Plant (98001244), 601 6th St., Glenwood Springs.
Evidence (text+photos): The main 42' x 60' Hydroelectric Plant structure is rectangular in shape, with a 19' x 32' addition to the east and another 10' x 1 6' addition to the west, both of them constructed during the mid-1890s. While the main building is a tall two-story vernacular structure giving the appearance of a house, the additions are all single story in height. Constructed above a raised concrete foundation, the brick walls of the Hydroelectric Plant are finished on the exterior with smooth white stucco that makes the building appear to be constructed of concrete (this material was probably added in the late 1940s). Laid in running bond coursing, the exterior walls are ornamented with simple recessed panels and heavy stone sills and lintels. All windows on the original structure, except for those in the dormers, are set in wood frames with stone lintels and slip sills. The roof of the main building is composed of intersecting gables, exposed rafters with fascia boards, tin ridge caps, wood shingles, and closed gables with pent roofs on the east and west.
MATCH: score 90.0 dist 0.0m area 378m2 margin 74.7; chosen GERS fd6f1d02-ef5c-4713-8dec-f7ed47af4fbc v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 25.9m at 12.1deg, v depth 14.6m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, stucco; hydro plant gable hall. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='98001244'; NAME='Glenwood Springs Hydroelectric Plant'; GERS='fd6f1d02-ef5c-4713-8dec-f7ed47af4fbc'
ANG=12.1; EAVE=3.6; TOTAL=8.6; W=25.9; D=14.6
WALL=[0.85, 0.82, 0.75, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-107.3211375,39.55031925)
FOOTPRINTS=[{"gersId":'fd6f1d02-ef5c-4713-8dec-f7ed47af4fbc',"version":2,"outline":[[-107.321267, 39.550231], [-107.320972, 39.550279], [-107.321008, 39.550408], [-107.321303, 39.550359], [-107.321267, 39.550231]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000002e9276a38fd45ac0681f2bf86dc64340a1bb24ce8ad45ac07a56d28a6fc64340487023658bd45ac077baf3c473c64340d446753a90d45ac09607e92972c643402e9276a38fd45ac0681f2bf86dc64340',-107.3211375,39.55031925)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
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
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(7.3,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-6.5,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(6.5,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
