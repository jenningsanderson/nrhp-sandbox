#!/usr/bin/env python3
"""Alexander Hotel (82002481), 204 W. Brazell St., Reidsville.
Evidence: 1892 two-story wood-frame Victorian hotel, gable roof pressed-metal shingles, brick piers, long rectangular original paralleling Brazell St with forward wing near NE end, two-story L porches flanking wing+long axis, main entrance sidelights/overlights on SE porch, 1920s NW wing with two-story porch, 1930s enclosed SW porch, German/novelty siding, 3 interior chimneys+1 exterior west, 2/2 windows+doors pediment-like moldings, decorative cut-shingle gable ends, jig-saw/spindle frieze, turned bracketed columns, turned balusters, hooded balconies. Photo 1 viewed.
MATCH: chosen GERS ab266c30-0c53-4e8b-bfc8-7a45e799ef54 v2, score 55.0, dist 76.6m, area 438.7m2. Margin 16.6 over next candidate; evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Alexander Hotel'"]; name=Alexander Hotel.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=21.0m at 320.3deg, v=20.8m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Complex/7 contributing, matched hotel only; footprint irregular scaled; porch L simplified to front two-story porch; siding color inferred weathered wood."""
import math, sys
from pathlib import Path
REF="82002481"; NAME="Alexander Hotel"; GERS="ab266c30-0c53-4e8b-bfc8-7a45e799ef54"
ANG=320.33; EAVE=6.9; TOTAL=9.9; W=21.04; D=20.85
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.24, 0.26, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-82.11933763,32.08582968)
FOOTPRINTS=[{'gersId': 'ab266c30-0c53-4e8b-bfc8-7a45e799ef54', 'version': 2, 'outline': [[-82.1193729, 32.0858706], [-82.1194866, 32.0857552], [-82.1193952, 32.0856906], [-82.1193213, 32.0857656], [-82.1192773, 32.0857346], [-82.1191937, 32.0858194], [-82.1192551, 32.0858628], [-82.1192357, 32.0858824], [-82.1193876, 32.0859899], [-82.1194509, 32.0859257], [-82.1193729, 32.0858706]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d6613bcea38754c00d58cdcefd0a4040dbd31faba58754c021bbc106fa0a404029d3c32ba48754c08d49dae8f70a4040d64dcef5a28754c0988fff5dfa0a4040eea9413da28754c05d91f359f90a4040e9d89cdea08754c0612e4e21fc0a4040669824e0a18754c0b4f85e8dfd0a40400101c68ea18754c0a8a6c931fe0a40401163e30ba48754c0a62490b7010b4040943e6315a58754c065b1039dff0a4040d6613bcea38754c00d58cdcefd0a4040",-82.11933763,32.08582968)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2*0.15,D2*0.72,0,EAVE); s.walls(W*0.08,W*0.46,D2*0.72,D2,0,EAVE); s.walls(-W2,-W*0.62,-D2,-D2*0.15,0,EAVE*0.94)
    s.roof_gable(-W2,W2,-D2*0.15,D2*0.72,EAVE,TOTAL,axis='u',over=0.55); s.roof_gable(W*0.08,W*0.46,D2*0.72,D2,EAVE,TOTAL,axis='v',over=0.5)
    s.roof_gable(-W2,-W*0.62,-D2,-D2*0.15,EAVE*0.94,TOTAL-0.4,axis='v',over=0.45)  # Stage 5: roof NW wing
    s.walls(-W2,-W*0.70,D2*0.72,D2*0.72+1.8,0,3.4); s.roof_shed_v(-W2,-W*0.70,D2*0.72,D2*0.72+1.8,3.75,3.45,over=0.2)  # enclosed SW porch
    # Stage 2: openings/features
    Fm=((-W2,D2*0.72),(W2,D2*0.72))  # Stage 5: openings on actual main wall, not frame front
    for t in (0.10,0.24,0.38,0.52):
        s.win(Fm,t,1.0,1.2,3.15); s.win(Fm,t,1.0,4.4,6.35)
    s.win(Fm,0.62,1.7,0.2,3.2,'door')  # main entrance on SE porch wall
    Fw=((W*0.08,D2),(W*0.46,D2))  # forward wing front
    for t in (0.3,0.7): s.win(Fw,t,1.0,1.2,3.15); s.win(Fw,t,1.0,4.4,6.35)
    s.win(((-W2,D2*0.72+1.8),(-W*0.70,D2*0.72+1.8)),0.5,1.2,1.0,2.9)  # enclosed porch window
    Lm=((-W2,-D2*0.15),(-W2,D2*0.72)); Rm=((W2,D2*0.72),(W2,-D2*0.15)); Bm=((W2,-D2*0.15),(-W2,-D2*0.15))
    for t in (0.25,0.55,0.85):
        s.win(Lm,t,1.0,1.2,3.15); s.win(Lm,t,1.0,4.4,6.35); s.win(Rm,t,1.0,1.2,3.15); s.win(Rm,t,1.0,4.4,6.35); s.win(Bm,t,1.0,1.2,3.15); s.win(Bm,t,1.0,4.4,6.35)
    # Stage 3: materials/refinement
    for z in (0.35,3.55):
        s.box(-W2,W*0.46,D2*0.72,D2*0.72+2.1,z,z+0.22,mat='trim')
        s.rail(((-W2+0.2,D2*0.72+2.0),(W*0.46-0.2,D2*0.72+2.0)),z+0.22,z+1.05,n=20)
    for u in (-W2+0.5,-W*0.28,0,W*0.24,W*0.44): s.column(u,D2*0.72+1.9,0.55,6.75,0.11)
    s.band(-W2,W2,-D2*0.15,D2*0.72,3.38,3.62,mat='trim',off=0.08); s.brackets(((-W2,D2*0.72),(W2,D2*0.72)),3.38,n=16); s.brackets(((-W2,D2*0.72),(W2,D2*0.72)),6.75,n=16)
    s.chimney(-W*0.34,D2*0.28,EAVE+1.0,TOTAL+0.85,0.8); s.chimney(0,D2*0.28,EAVE+1.0,TOTAL+0.85,0.8); s.chimney(W*0.34,D2*0.28,EAVE+1.0,TOTAL+0.85,0.8); s.chimney(-W2-0.25,-D2*0.55,0,EAVE+0.6,0.8)
    s.steps(((-W2,D2*0.72),(W2,D2*0.72)),0.62,w=2.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 9.9m from stories + nomination/photo proportion; Overture height 3.6121184825897217 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
