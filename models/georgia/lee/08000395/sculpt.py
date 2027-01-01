#!/usr/bin/env python3
"""Leesburg Depot (08000395), 106 Walnut Ave. N., Leesburg.
Evidence: c.1895 one-story rectangular board-and-batten depot painted barn red/white trim, gable metal roof, 6/6 wood windows, freight+passenger doors, projecting ticket bay on rail side with small cross-gable, sliding freight doors, loading platform, south entrance two doors, decorative trusswork under gable peak, brick knee wall. Photos PDF NOT digitized (placeholder) - text-only.
MATCH: chosen GERS dfaa94fc-7720-472e-af78-684e7f26fc93 v2, score 90.0, dist 0.0m, area 386.3m2. Margin 74.4 over next candidate; evidence ['point-in-footprint', 'dist 0.0m']; name=None.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=30.7m at -69.6deg, v=12.6m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Text-only (Photos not digitized); rail-side assumed +v; platform extent inferred."""
import math, sys
from pathlib import Path
REF="08000395"; NAME="Leesburg Depot"; GERS="dfaa94fc-7720-472e-af78-684e7f26fc93"
ANG=-69.58; EAVE=3.7; TOTAL=5.8; W=30.71; D=12.58
WALL=[0.55, 0.22, 0.18, 1]; ROOF=[0.55, 0.56, 0.58, 1]; ACCENT=[0.18, 0.16, 0.14, 1]; TEXTURE="wood"
ANCHOR=(-84.17227800,31.73271950)
FOOTPRINTS=[{'gersId': 'dfaa94fc-7720-472e-af78-684e7f26fc93', 'version': 2, 'outline': [[-84.172272, 31.732869], [-84.172397, 31.73283], [-84.172284, 31.73257], [-84.172159, 31.732609], [-84.172272, 31.732869]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000f812381060b55c09240834d9dbb3f406d3b6d8d080b55c0168733bf9abb3f40f16778b3060b55c0dd0720b589bb3f4092ad2ea7040b55c059c16f438cbb3f400f812381060b55c09240834d9dbb3f40",-84.17227800,31.73271950)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.7)
    s.walls(-1.8,1.8,D2,D2+1.2,0,EAVE*0.92); s.roof_gable(-1.8,1.8,D2,D2+1.2,EAVE*0.92,TOTAL-0.5,axis='v',over=0.35)
    # Stage 2: openings/features
    # Stage 5 fix: Section 7 east (+v rail) = 2 sliding freight doors, 4-window ticket bay, 1 waiting window
    s.win(F,0.72,2.6,0.15,3.0,'door'); s.win(F,0.90,2.6,0.15,3.0,'door'); s.win(F,0.16,1.0,1.1,2.9)
    BayF=((-1.8,D2+1.2),(1.8,D2+1.2)); s.win(BayF,0.28,0.95,1.1,2.9); s.win(BayF,0.72,0.95,1.1,2.9)
    s.win(((-1.8,D2),(-1.8,D2+1.2)),0.5,0.8,1.1,2.9); s.win(((1.8,D2+1.2),(1.8,D2)),0.5,0.8,1.1,2.9)
    # west (-v) = 3 large doors + 1 window
    for t in (0.22,0.48,0.74): s.win(Bk,t,2.3,0.15,3.0,'door')
    s.win(Bk,0.90,1.0,1.1,2.9)
    s.win(Lf,0.35,1.1,0.15,2.9,'door'); s.win(Lf,0.65,1.1,0.15,2.9,'door'); s.win(Rt,0.5,1.0,1.1,2.9)
    # Stage 3: materials/refinement
    s.box(-W2-0.6,W2+0.6,D2,D2+1.7,0,0.55,mat='trim'); s.box(-W2-0.6,W2+0.6,-D2-1.5,-D2,0,0.55,mat='trim')
    s.band(-W2,W2,-D2,D2,EAVE-0.28,EAVE,mat='trim',off=0.07); s.brackets(F,EAVE-0.35,n=12)
    s.band(-W2,W2,-D2,D2,0,0.9,mat='accent',off=0.06)  # brick knee wall
    for u in (-W2,W2):  # decorative trusswork in gable-end planes + sign disc
        s.box(u-0.07,u+0.07,-1.6,1.6,TOTAL-1.15,TOTAL-0.92,mat='trim'); s.box(u-0.07,u+0.07,-0.11,0.11,TOTAL-1.15,TOTAL-0.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 5.8m from stories + nomination/photo proportion; Overture height 4.185545921325684 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
