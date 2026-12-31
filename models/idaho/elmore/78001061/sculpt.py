#!/usr/bin/env python3
"""Mountain Home Carnegie Library (78001061), 180 S. 33rd St., East, Mountain Home, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1908 one-story white pressed-brick Carnegie library on raised cut-stone foundation, bracketed overhanging hipped roof, Tuscan-columned portico with balustrade-capped entablature, steps up, segmental-arched window behind balustrade, 1/1 sash with four-light upper pane at basement and first story, outset brick band above first-story windows, stone sills, no additions. Photo viewed: front and side from southwest.
MATCH: REJECTED top candidate cc6f05f8 (score 90 point-in) - named Our Lady of Good Counsel Catholic Church, 1933 m2, wrong identity; NRHP point is ~175 m off. Chosen b57c55d7 'Mountain Home Historical Museum' 168.7 m2 16.2x10.6 m: museum is housed in the 1908 Carnegie library at 180 S 3rd E (museum/wikipedia listings confirm address and identity), centroid matches published coordinates. Duplicate note: same GERS appears as rejected candidate for 91000988.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 28deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001061"; NAME='Mountain Home Carnegie Library'; GERS="b57c55d7-6b78-4472-89dd-a70167e3e74f"
ANG=28; EAVE=5.3; TOTAL=7.9; W=16.1; D=10.5
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.7, 0.64, 0.54, 1]; TEXTURE="brick"
ANCHOR=(-115.6910480,43.1309739)
FOOTPRINTS=[
 {'gersId': 'b57c55d7-6b78-4472-89dd-a70167e3e74f', 'version': 2, 'outline': [[-115.691003, 43.1310349], [-115.691177, 43.1309659], [-115.691116, 43.1308829], [-115.690941, 43.1309509], [-115.691003, 43.1310349]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000069ca56439ec5cc03c1169c0c5904540d5af743e3cec5cc013b2987dc3904540826f9a3e3bec5cc0868d57c5c0904540cb9d996038ec5cc0de70c4ffc2904540069ca56439ec5cc03c1169c0c5904540",-115.6910480,43.1309739)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.4,over=0.65)
    # openings/features
    F=((-W2,-D2),(W2,-D2)); B=((W2,D2),(-W2,D2))
    s.win(F,0.5,1.7,1.25,3.6,'door')
    for t in (0.16,0.32,0.68,0.84):
        s.win(F,t,1.05,2.0,4.35,'rect'); s.win(F,t,0.95,0.35,1.45,'rect')
    for t in (0.25,0.5,0.75): s.win(B,t,1.05,2.0,4.35,'rect')
    for seg in (((W2,-D2),(W2,D2)),((-W2,D2),(-W2,-D2))):
        for t in (0.3,0.7): s.win(seg,t,1.0,2.0,4.35,'rect')
    s.win(F,0.5,1.5,4.55,5.25,'arch')
    # refinement
    s.band(-W2,W2,-D2,D2,0,1.15,mat='accent',off=0.10)
    s.band(-W2,W2,-D2,D2,4.5,4.72,mat='accent',off=0.08)
    s.box(-2.5,2.5,-D2-2.3,-D2,4.55,5.05,mat='accent')
    for u in (-2.25,-0.75,0.75,2.25): s.column(u,-D2-2.05,1.15,4.55,0.17)
    s.rail(((-2.5,-D2-2.3),(2.5,-D2-2.3)),5.05,5.65,n=13)
    s.steps(F,0.5,w=2.6,top=1.15,n=5)
    s.brackets(((-W2,-D2-0.15),(W2,-D2-0.15)),5.25,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.3m/total 7.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
