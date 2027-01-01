#!/usr/bin/env python3
"""Sculpt Timber Creek Campground Comfort Station No. 247 (87001133), Timber Creek Campground, Estes Park.
Evidence (text+photos): Intermedlate Owner(s): HI None____________________ None ***PHYSICAL DESCRIPTION*** TYPE OF STRUCTURE (NPS 28 CODE)s ARCHITECTURAL CHARACTER (STYLE): BU _________ NPS Rustic Architecture SITE (INCLUDE ORIENTATION OF STRUCTURE): Pine forest with native grasses and soils OVERALL BUILDING PLAN (FOOTPRINT): Rectangular OVERALL DIMENSIONS: 25'0 by ll'O COMPOSITION (NPS 28 CODE): . CHIMNEYS: One—metal vent pipe PORCHES: None WINDOWS: Predominantly single-light hoppers. Brown, rectangular wood frames, flat arches WD___________ STORIES: one DOORS: Two—single, brown, board and batten FOUNDATION: Low, of poured concrete ADDITIONS: None WALLS: Vertical, diagonal and horizontal exterior log bracing over board and batten frame, brown INTERIOR PLAN: ROOF: Gable. Brown wood shingles with exposed log rafter ends Two rooms used as comfort station INTERIOR FINISHES: Walls and Ceiling: Floor: poured concrete SIGNIFICANT ARCHITECTURAL FEATURES (INCLUDING INTERIOR AND SETTING) FOR PARK PLANNING PURPOSES: exposed wood frame
MATCH: score 12.4 dist 27.6m area 62m2 margin 12.4; WEAK/assumptive match (nearest by far, next candidate 197.7m) flagged held-identity; chosen GERS 3f09ef1c-4921-4c6d-8914-80a71f84d84c v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.2m at 165.6deg, v depth 6.7m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, log; log comfort station. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87001133'; NAME='Timber Creek Campground Comfort Station No. 247'; GERS='3f09ef1c-4921-4c6d-8914-80a71f84d84c'
ANG=165.6; EAVE=3.6; TOTAL=5.9; W=9.2; D=6.7
WALL=[0.4, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='log'
ANCHOR=(-105.8523405,40.378612399999994)
FOOTPRINTS=[{"gersId":'3f09ef1c-4921-4c6d-8914-80a71f84d84c',"version":1,"outline":[[-105.8522782, 40.3786315], [-105.8523829, 40.3786521], [-105.8524028, 40.3785933], [-105.8522981, 40.3785727], [-105.8522782, 40.3786315]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000000006ddb98b765ac022de3aff76304440dbca01718d765ac0e60709ac77304440344179c48d765ac00bfec8be75304440597c540d8c765ac047d4fa11753044400006ddb98b765ac022de3aff76304440',-105.8523405,40.378612399999994)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(2.6,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.9m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
