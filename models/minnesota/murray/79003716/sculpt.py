#!/usr/bin/env python3
"""Chicago, Milwaukee, St. Paul, and Pacific Depot (79003716), St. Paul and Front Sts., Fulda.
Evidence: Fulda depot: frame, essentially rectangular; two-story section (waiting room, ticket office, agent's quarters) plus one-story baggage/freight room, both gable-roofed with simple eaves; wide paneled doors on both longitudinal facades (street door with glass transom); dado band around baggage room and between stories, diagonal-siding panels below/between windows, Stick/Eastlake motifs. Section 7 read; Photos PDF viewed.
MATCH: Score 35.5, dist 4.5 m, area 268.8 m2, margin 17.7; elongated 25.5x11.8 m footprint fits depot plan; nearer than two larger neighbours to the south, rejected on distance/plan.
Frame: u width 25.5 m at 180 deg, v depth 11.4 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003716"; NAME="Chicago, Milwaukee, St. Paul, and Pacific Depot"; GERS="17ba7f64-0583-4e93-8dcf-75fea147618e"
ANG=180; EAVE=6.4; TOTAL=8.6
U0=-14.4; U1=11.1; V0=-4.2; V1=7.2; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-95.60100875, 43.86956337)
FOOTPRINTS=[
 {'gersId': '17ba7f64-0583-4e93-8dcf-75fea147618e', 'version': 4, 'outline': [[-95.6011465, 43.8695033], [-95.6008328, 43.8694983], [-95.6008298, 43.869598], [-95.6010496, 43.8696015], [-95.60105, 43.8695888], [-95.6011438, 43.8695903], [-95.6011465, 43.8695033]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b6662b2f79e657c0cda156e24bef45404e976a0b74e657c0bb3665b84bef4540955dd5fe73e657c06155bdfc4eef454087d1bd9877e657c0ba86191a4fef4540b1506b9a77e657c0e47b90af4eef45405d4cd82379e657c09cb525bc4eef4540b6662b2f79e657c0cda156e24bef4540",-95.60100875,43.86956337)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-0.5,U1,V0,V1,0,EAVE)  # two-story section (west end; u increases westward)
    s.roof_gable(CU-0.5,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(U0,CU-0.5,V0,V1,0,3.6)  # one-story baggage/freight room
    s.roof_gable(U0,CU-0.5,V0,V1,3.6,5.6,axis='u',over=0.4)
 
    # Stage 2: openings/features
    s.win(F,0.30,1.7,0.25,3.0,'door'); s.win(Bk,0.30,1.7,0.25,3.0,'door')
    for t in (0.62,0.78,0.92):
        s.win(F,t,0.95,1.2,3.2); s.win(F,t,0.95,4.1,6.0)
        s.win(Bk,t,0.95,1.2,3.2); s.win(Bk,t,0.95,4.1,6.0)
    for t in (0.08,0.18,0.42):
        s.win(F,t,0.9,1.2,2.9); s.win(Bk,t,0.9,1.2,2.9)
    s.win(Lf,0.5,1.0,1.2,3.0); s.win(Rt,0.5,0.95,4.2,6.0)
 
    # Stage 3: materials/refinement
    s.band(CU-0.5,U1,V0,V1,3.35,3.65,mat='accent',off=0.07)  # dado between stories
    s.band(U0,CU-0.5,V0,V1,0.9,1.2,mat='accent',off=0.07)  # baggage-room dado
    for t in (0.62,0.78,0.92):
        s.box(U0+(U1-U0)*t-0.55,U0+(U1-U0)*t+0.55,V1,V1+0.08,3.65,4.05,mat='accent')
    s.chimney(U1-2.0,CV,7.4,9.2,0.6)
    s.chimney(U0+3.0,CV,4.8,6.2,0.55)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story eave 6.4 m / ridge 8.6 m; baggage eave 3.6 m, from photo proportion.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
