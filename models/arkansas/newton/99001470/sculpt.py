#!/usr/bin/env python3
"""May Farmstead (99001470), 3 mi. NE of Bass on Cave Cr., Bass.
Evidence: c.1880 Ozark vernacular single-pen hand-hewn log house extended c.1910 to double-pen, logs clad in painted clapboard, native limestone foundation, corrugated metal side-gabled roof extending over front porch and kitchen addition, one native limestone end-wall chimney on east. Front/southeastern elevation: full-facade porch under shed extension of roof on eight hand-chamfered posts, two original four-pane doors approx five feet from each end, four 4/4 double-hung windows placed each side of doors. Southwestern gable: three 4/4 windows lower, two four-pane pocket windows upper. Rear/northwestern: three pocket windows and door near northeast corner. Northeastern: pocket window left of chimney lower, two 4/4 windows either side of chimney upper. Contributing barn 200 ft NE and spring house 100 ft SW not modelled. Section 7 text read; Photos PDF placeholder.
MATCH: Chosen score 56.5, dist 13.5 m, polygon-overlap, area 87 m2, margin 26.5 over 306 m2 barn candidate NE (matches documented barn 200 ft NE). Farmstead complex: house only modelled. Footprint long axis NW-SE vs text front southeastern/side southwestern compass - rotation discrepancy flagged, porch on southwest-facing long side.
Frame: u width 11.2 m at -59.4 deg, v depth 7.8 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001470"; NAME="May Farmstead"; GERS="45a980ce-942c-485f-9ff6-27453d05a03c"
ANG=-59.4; EAVE=5.0; TOTAL=7.2; W=11.2; D=7.8
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="weatherboard"
ANCHOR=(-92.9767720,35.9375570)
FOOTPRINTS=[{'gersId': '45a980ce-942c-485f-9ff6-27453d05a03c', 'version': 4, 'outline': [[-92.976841, 35.9375828], [-92.9767778, 35.9374956], [-92.976703, 35.9375311], [-92.9767663, 35.9376183], [-92.976841, 35.9375828]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000015191d90843e57c064a593b602f841405d9d0887833e57c06b1217dbfff74140edb94c4d823e57c0d0bde20401f841406f95cc56833e57c0c8505fe003f8414015191d90843e57c064a593b602f84140",-92.9767720,35.9375570)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    PF=((W2,-D2),(-W2,-D2))
    for t in (0.14,0.86): s.win(PF,t,1.05,0.2,2.5,'door')
    for t in (0.3,0.42,0.58,0.7): s.win(PF,t,0.9,1.0,2.7)
    for t in (0.25,0.5,0.75): s.win(Bk,t,0.8,2.6,3.8)
    s.win(Bk,0.9,1.0,0.2,2.5,'door')
    for t in (0.25,0.5,0.75): s.win(Lf,t,0.9,1.0,2.7)
    s.win(Lf,0.35,0.7,3.9,4.9); s.win(Lf,0.65,0.7,3.9,4.9)
    s.win(Rt,0.3,0.8,1.0,2.4); s.win(Rt,0.3,0.9,3.6,4.9); s.win(Rt,0.7,0.9,3.6,4.9)
    # Stage 3: materials/refinement
    s.box(-W2,W2,-D2-1.7,-D2,0.25,0.42,mat='trim')
    for i in range(8): s.column(-W2+0.5+i*(W-1.0)/7,-D2-1.55,0.42,2.95,0.08)
    s.roof_shed_v(-W2,W2,-D2-1.8,-D2+0.6,2.85,3.65,over=0.15)
    s.box(W2-0.1,W2+0.75,-0.65,0.65,0,8.0,mat='accent')
    s.band(-W2,W2,-D2,D2,0,0.5,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0 m/ridge 7.2 m from two-storey double-pen form; Overture height 5.07 m corroborates eave.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
