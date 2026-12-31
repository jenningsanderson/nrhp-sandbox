#!/usr/bin/env python3
"""Spraker Service Station (95000030), 240 S. Wilson St., Vinita.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). c.1927 one-story Tudor Revival brick service station, steeply pitched side-gable + dominant front-facing gable, dark brick three-foot lower band / light brick above, entry + fixed display window in front gable, alternating fixed/double-hung side windows, small vertical gable vents. Photo 1 viewed (looking NE).
MATCH: Chosen 0268f109 score8.8 dist31.2m area122.4m2, 8.5x16.2m (front-gable width x depth), only candidate within 200m, NW of point across lot (south 59ft of west 90ft Lot 12); size/orientation convergence, identity_held for distance. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -4.1..4.4m at -28deg, v -8.0..8.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000030"; NAME="Spraker Service Station"; GERS="0268f109-bf02-4793-9ccf-586f46b9dde2"
ANG=-28; EAVE=3.4; TOTAL=6.4; U0=-4.1; U1=4.4; V0=-8.0; V1=8.2
WALL=[0.7, 0.47, 0.34, 1]; ROOF=[0.25, 0.22, 0.2, 1]; ACCENT=[0.8, 0.74, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-95.15670350,36.63547422)
FOOTPRINTS=[
 {'gersId': '0268f109-bf02-4793-9ccf-586f46b9dde2', 'version': 1, 'outline': [[-95.1567026, 36.6353916], [-95.1566281, 36.6355255], [-95.1567026, 36.635554], [-95.1567807, 36.6354258], [-95.1567026, 36.6353916]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000af8c576a07ca57c099130f83545142409ec8dd3106ca57c014234be658514240af8c576a07ca57c0c66b5ed55951424037c9eab108ca57c06f04f3a155514240af8c576a07ca57c099130f8354514240",-95.15670350,36.63547422)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL-0.7,axis='v',over=0.4)
    s.walls(-3.05,3.05,V0-0.55,V0+3.6,0,4.0); s.roof_gable(-3.05,3.05,V0-0.55,V0+3.6,4.0,TOTAL+0.45,axis='v',over=0.38)  # dominant front Tudor gable
    # Stage 2: openings/features
    F=((-3.05,V0-0.55),(3.05,V0-0.55)); s.win(F,0.32,1.05,0.15,2.5,'door'); s.win(F,0.72,1.9,0.65,2.6,mat='roof'); s.win(F,0.5,0.5,4.55,5.65,mat='roof')
    for seg in (((U0,V1),(U0,V0)),((U1,V0),(U1,V1))):
        for t,w_ in ((0.22,1.25),(0.5,0.8),(0.78,1.25)): s.win(seg,t,w_,0.95,2.65,mat='roof')  # alternating fixed/double-hung
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,0,0.95,mat='roof',off=0.09); s.band(-3.05,3.05,V0-0.55,V0+3.6,0,0.95,mat='roof',off=0.09)  # dark brick lower band; s.chimney(2.8,5.5,4.6,6.2,0.55)

    # Stage 5 fix (judge: dominant front Tudor gable lost in long side-gable
    # block; dark/light banding, vents, alternating side windows weak):
    # front gable widened/raised with Tudor trim strips, dark entry/display
    # panels, framed gable vent, light-brick wall over a dark lower band,
    # alternating side windows in dark glass. Identity held unchanged.
    for u in (-2.4,-1.2,0,1.2,2.4):
        s.box(u-.1,u+.1,V0-.72,V0-.55,4.0,6.55-abs(u)*.62,mat='trim')
    s.box(-3.05,3.05,V0-.72,V0-.55,3.95,4.2,mat='trim')
    s.box(-1.62,-.58,V0-.7,V0-.55,.15,2.52,mat='roof')
    s.box(.42,2.32,V0-.7,V0-.55,.65,2.62,mat='roof')
    for u in (.95,1.5,2.05): s.box(u-.045,u+.045,V0-.78,V0-.66,.65,2.62,mat='trim')
    s.box(-.34,.34,V0-.7,V0-.55,4.42,5.78,mat='trim'); s.box(-.22,.22,V0-.8,V0-.68,4.58,5.62,mat='roof')
    s.brackets(((U0,V0),(U0,V1)),3.32,n=11); s.brackets(((U1,V1),(U1,V0)),3.32,n=11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.4m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
