#!/usr/bin/env python3
"""McAlester House (80004289), 14 E. Smith Ave., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. McAlester House: two-story Queen Anne Victorian, square peak-roof tower gables with fish-scale shingles, stained-glass windows, large three-sided/wraparound veranda (photo: deep porch on posts with railing across front/side), steep cross-gable roofs, brick chimney, connected single-story earlier house/breezeway.
MATCH: score 90.0 point-in-footprint area 340.1, margin 78; footprint includes house+veranda. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 71.7deg from east; model rect u[-12.99,11.6] v[-9.92,6.29] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80004289"; NAME='McAlester House'; GERS="ac6bb5c3-d1ea-4390-8a5e-fd291927fb34"
ANG=71.73; EAVE=7.5; TOTAL=11.0
U0,U1,V0,V1=-12.99,11.6,-9.92,6.29
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.45, 0.35, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-95.76088475,34.95576113)
FOOTPRINTS=[
 {'gersId': 'ac6bb5c3-d1ea-4390-8a5e-fd291927fb34', 'version': 2, 'outline': [[-95.7609429, 34.9557436], [-95.7609755, 34.9556621], [-95.7608259, 34.9556219], [-95.7607416, 34.9558326], [-95.7607877, 34.955845], [-95.7609035, 34.9558273], [-95.7609387, 34.9558077], [-95.7609622, 34.9557488], [-95.7609429, 34.9557436]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e667d949b3f057c03fae68ce557a4140aa6395d2b3f057c06ac3bc22537a4140c99c1d5fb1f057c0b2eb83d1517a41403b2d89fdaff057c0afb9feb8587a4140bdace4beb0f057c0c6850321597a41405dfa97a4b2f057c0df0f898c587a4140b0b03b38b3f057c0eb611ee8577a4140809fcc9ab3f057c07b9807fa557a4140e667d949b3f057c03fae68ce557a4140",-95.76088475,34.95576113)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-2,V0+3,V1-1,0,EAVE); s.roof_hip(U0+4,U1-2,V0+3,V1-1,EAVE,10.5,3.5,over=0.35); s.walls(U0,U0+5,V0,V0+6,0,4.0)
    [s.win(F,t,1.1,h,h+2.0) for t in (0.3,0.5,0.7,0.88) for h in (1.2,4.8)]; s.win(F,0.18,1.4,0.3,3.0,'door'); [s.win(Rt,t,1.1,h,h+2.0) for t in (0.3,0.6) for h in (1.2,4.8)]
    s.box(U0+3,U1,V1-1,V1+1.8,3.6,4.0,mat='roof'); [s.column(U0+3+(U1-U0-3)*t,V1+1.6,0,3.6,0.09,mat='trim') for t in (0,0.2,0.4,0.6,0.8,1.0)]; s.rail(((U0+3,V1+1.6),(U1,V1+1.6)),0.2,1.0,n=14); s.walls(U1-5,U1-1,V1-4,V1,7.5,9.2); s.pyramid(U1-3,V1-2,2.2,2.2,9.2,11.8); s.chimney((U0+U1)/2,(V0+V1)/2,8.5,11.0,0.9); [s.dormer(u,V1-1.5,'N',7.8,w=1.2,h=1.4) for u in (U0+7,U0+12)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 11.0m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
