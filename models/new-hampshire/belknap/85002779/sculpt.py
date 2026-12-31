#!/usr/bin/env python3
"""Foss, Oscar, Memorial Library (85002779), Main St., Barnstead.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed). 1-story brick library, 3-bay x 2-bay, long NE facade to Main St, high rockfaced granite foundation, shallow recessed central entry with 2 columns in antis + pediment (OSCAR FOSS MEMORIAL frieze), large side windows (single lower sash, 24-triangular-pane upper), hip slate roof with copper ridge/skylights and brick chimney at each end, end facades with paired high windows flanking projecting chimneys, shallow rear projection + small wooden rear entry. Photo 1 (NE front) viewed.
MATCH: CONFIDENT identity, footprint merged/oversize: score58.1, dist2.2m, name 'Oscar Foss Memorial Library', but 630.6m2 pentagon extends ~40m SW of the 15.7m-wide NE front edge - original block modelled at NE end of outline, SW extension treated as merged later fabric/parking in ML outline; identity_held on footprint extent only.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 121deg, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002779"; NAME="Foss, Oscar, Memorial Library"; GERS="b20fbb0e-2722-44d2-a00f-1470f3bde8a6"
ANG=121; EAVE=4.6; TOTAL=7.2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.34, 0.36, 0.38, 1]; ACCENT=[0.16, 0.2, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-71.259865200,43.339357080)
FOOTPRINTS=[
 {'gersId': 'b20fbb0e-2722-44d2-a00f-1470f3bde8a6', 'version': 2, 'outline': [[-71.2597012, 43.3394415], [-71.2597412, 43.3394902], [-71.2601711, 43.3393032], [-71.2600711, 43.3391817], [-71.2596414, 43.3393688], [-71.2597012, 43.3394415]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000006000000d82ec8f19ed051c0ddb3aed172ab45401fdb8d999fd051c00028356a74ab45405177afa4a6d051c0ceb689496eab4540a0484101a5d051c06a73524e6aab4540036cf6f69dd051c032a4d46f70ab4540d82ec8f19ed051c0ddb3aed172ab4540",-71.259865200,43.339357080)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # --- stage 1 massing
    # stage5: nomination-size block at NE end only; merged SW footprint extension
    # (~40m) is NOT modelled as building (identity/footprint held, rematch owed).
    # Shallow RECESSED central entry: front wall notched, recess back at v=23.1.
    s.walls(-7.9,-2.7,13.0,24.3,0,EAVE); s.walls(2.7,7.9,13.0,24.3,0,EAVE)
    s.walls(-2.7,2.7,13.0,23.1,0,EAVE)
    s.seg((-2.7,23.1),(-2.7,24.3),0,EAVE); s.seg((2.7,24.3),(2.7,23.1),0,EAVE)
    s.roof_hip(-7.9,7.9,13.0,24.3,EAVE,6.9,3.4,over=0.35)
    s.walls(-2.7,2.7,10.6,13.0,0,3.9)  # rear projection
    s.roof_shed_v(-2.7,2.7,10.6,13.0,3.7,4.5,over=0.2)
    s.walls(-1.1,1.1,8.6,10.6,0,2.9)  # wooden rear entry
    s.roof_gable(-1.1,1.1,8.6,10.6,2.9,3.9,axis="v",over=0.15)
    # --- stage 2 openings
    F=((-7.9,24.3),(7.9,24.3)); Bk=((7.9,13.0),(-7.9,13.0))
    for u in (-5.3,5.3):
        s.win(F,(u+7.9)/15.8,2.1,1.3,3.35); s.win(F,(u+7.9)/15.8,2.1,3.4,3.95)  # 24-triangular-pane upper sash band
        s.win(F,(u+7.9)/15.8,0.9,0.25,0.95)
        s.win(Bk,(7.9-u)/15.8,2.0,1.3,3.9)
    s.win(((-2.7,23.1),(2.7,23.1)),0.5,1.7,0.25,3.5,'door')  # recessed double door
    for u in (-1.95,1.95): s.win(((-2.7,23.1),(2.7,23.1)),(u+2.7)/5.4,0.8,1.2,3.5)
    for seg in (((-7.9,13.0),(-7.9,24.3)),((7.9,24.3),(7.9,13.0))):
        s.win(seg,0.28,1.7,1.7,3.9); s.win(seg,0.72,1.7,1.7,3.9)
    s.win(((-1.1,8.6),(1.1,8.6)),0.5,1.0,0.2,2.5,'door')
    # --- stage 3 refinement
    s.band(-7.9,7.9,13.0,24.3,0,1.05,mat='trim',off=0.08)  # rockfaced granite foundation
    s.band(-7.9,7.9,13.0,24.3,4.2,EAVE,mat='trim',off=0.14)
    # columns in antis INSIDE recess, flush pediment/frieze (no protruding portico)
    s.column(-1.5,23.95,0.25,4.0,r=0.24); s.column(1.5,23.95,0.25,4.0,r=0.24)
    s.box(-2.9,2.9,23.05,24.42,4.0,4.35,mat='trim')  # frieze (lettering not modelled)
    s.B.g.triangle('trim',P(s.T(-2.9,24.42),4.35),P(s.T(2.9,24.42),4.35),P(s.T(0,24.42),5.35))  # flush pediment
    s.steps(F,0.5,w=3.2,top=0.7,n=4)
    s.chimney(-7.9,18.65,3.6,TOTAL,1.1); s.chimney(7.9,18.65,3.6,TOTAL,1.1)
    s.box(-2.2,2.2,20.6,21.6,6.15,6.5,mat='trim')  # copper skylight
    s.box(-2.2,2.2,15.7,16.7,6.15,6.5,mat='trim')  # copper skylight
    s.box(-0.18,0.18,14.2,23.1,6.82,7.02,mat='trim')  # copper ridge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.2m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
