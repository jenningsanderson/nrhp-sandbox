#!/usr/bin/env python3
"""Wilson, Victor E., House (88000915), 518 Main St., Stromsburg.
Evidence: Section 7 + Photos 1-2 viewed (S+ east/front facades; east entry detail). 1906-07 two-story Shingle Style frame house, 100% shingle sided, main axis east-west with parlor wing to south near front, large porch/terrace across front (east) with narrower portion across parlor, second floor overhangs front porch, approximately 12/12 pitch, double-hung windows mostly 9/1 (some 12/1, 6/1), diamond-shaped single-sash gable windows, stile-and-rail front door with 3 small lights + bracketed pediment, concrete-block foundation (shingles to grade at SW corner), balcony over rear porch.
MATCH: Score 90.0 point-in-footprint, margin 64.8; 19.9x13.6m rectangle encompasses main block + south parlor wing + east porch terrace. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.9m at 0.0deg, v depth 13.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000915"; NAME="Wilson, Victor E., House"; GERS="722390db-8508-411e-b55c-e648ca3fd8a6"
ANG=0.0; EAVE=5.8; TOTAL=10.6; W=19.9; D=13.6
WALL=[0.55, 0.47, 0.38, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.2, 0.18, 0.16, 1]; TEXTURE="stone"  # shingle-course pattern approx. (100% shingle siding documented)
ANCHOR=(-97.59874530,41.11597110)
FOOTPRINTS=[
 {'gersId': '722390db-8508-411e-b55c-e648ca3fd8a6', 'version': 1, 'outline': [[-97.5986268, 41.1160325], [-97.5988638, 41.1160325], [-97.5988638, 41.1159097], [-97.5986268, 41.1159097], [-97.5986268, 41.1160325]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009620c8e64f6658c0f6622827da8e444088f0d4c8536658c0f6622827da8e444088f0d4c8536658c004650921d68e44409620c8e64f6658c004650921d68e44409620c8e64f6658c0f6622827da8e4440",-97.59874530,41.11597110)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,-D2),(W2,D2))
Nn=((-W2,D2),(W2,D2)); Ss=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (main E-W block, south parlor wing)
    s.walls(-W2,7.5,-3.5,6.8,0,EAVE)
    s.roof_gable(-W2,7.5,-3.5,6.8,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(0.5,7.5,-6.8,-3.5,0,5.2)
    s.roof_gable(0.5,7.5,-6.8,-3.5,5.2,8.6,axis='v',over=0.35)
    # Stage 2: openings/features
    Eseg=((7.5,-3.5),(7.5,6.8)); Sseg=((7.5,-6.8),(0.5,-6.8)); Nseg=((-W2,6.8),(7.5,6.8))
    Wseg=((-W2,6.8),(-W2,-3.5)); Smain=((0.5,-3.5),(-W2,-3.5))
    s.win(Eseg,0.42,1.15,0.15,2.7,'door')
    for t in (0.16,0.68,0.88): s.win(Eseg,t,1.0,1.0,2.7)
    for t in (0.35,0.52,0.69): s.win(Eseg,t,1.0,3.8,5.5)  # three east upper windows, Photo 1
    for seg in (Eseg,Wseg):  # true diamond gable windows (judge fix)
        a,b=s.T(*seg[0]),s.T(*seg[1])
        s.B.poly(a,b,0.5,0.95,[(0,8.15),(.5,8.7),(0,9.25),(-.5,8.7)],'trim',0.06)
        s.B.poly(a,b,0.5,0.75,[(0,8.28),(.5,8.7),(0,9.12),(-.5,8.7)],'accent',0.08)
    for t in (0.25,0.55,0.85):
        s.win(Sseg,t,1.1,1.0,2.8); s.win(Sseg,t,1.0,3.8,5.4)
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(Nseg,t,1.0,1.0,2.7); s.win(Nseg,t,1.0,3.8,5.5)
    for t in (0.25,0.55,0.85):
        s.win(Smain,t,1.0,1.0,2.7); s.win(Smain,t,1.0,3.8,5.5)
        s.win(Wseg,t,1.0,1.0,2.7)
    # Stage 3: materials/refinement (east porch terrace, overhang, pediment)
    s.box(7.5,9.9,-6.8,6.8,0,0.4,mat='trim')
    s.box(9.55,9.9,-6.8,6.8,0.4,1.05,mat='wall')  # shingled terrace parapet
    s.box(7.5,9.9,6.55,6.8,0.4,1.05,mat='wall'); s.box(7.5,9.9,-6.8,-6.55,0.4,1.05,mat='wall')
    # Stage 5 fix (judge): NO porch roof/column row -- open terrace under the
    # overhanging second floor (bracketed overhang slab only).
    s.box(7.5,8.15,-3.5,6.8,3.05,3.38,mat='wall')
    s.brackets(((8.05,-3.5),(8.05,6.8)),3.05,n=7)
    s.box(7.45,7.85,-0.35,1.05,2.75,3.05,mat='trim')  # bracketed door pediment
    s.band(-W2,7.5,-3.5,6.8,0,0.5,mat='accent',off=0.07)  # concrete-block foundation
    # chimney removed in stage 5: no evidence in cited photos/text.
    # Documented balcony over rear (west) porch; placement inferred, flagged.
    s.box(-W2-1.1,-W2,-0.8,2.8,3.15,3.35,mat='trim')
    s.rail(((-W2-1.05,-0.8),(-W2-1.05,2.8)),3.35,4.25,n=7)
    s.win(Wseg,0.62,1.0,3.4,5.4,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/ridge 10.6m from documented ~12/12 pitch over main depth + photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
