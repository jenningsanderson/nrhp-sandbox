#!/usr/bin/env python3
"""Church of the Good Shepherd--Episcopal (80004257), Moore and 8th Sts., Blue Earth.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1872 Gothic Revival wood frame, grey board-and-batten, limestone foundation, steep gable wood-shingle roof, 4 engaged buttresses each long side, 4 stained-glass lancets each side, buttressed bell tower at right angle with lancets and 4 louvered spire dormers, 1905 guild hall gable addition, gabled vestibule with circular window. Photo SE perspective viewed.
MATCH: nearest 18.1m score21.9 area225m2 (church+guild hall L), assumptive identity_held; next 160m2 at 24m. GERS b4fe82a7-32f0-4b83-9dfe-bba27dfa6cf4 score 21.9 dist 18.1m area 225m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=23.5m at 2deg, v=14.0m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004257"; NAME='Church of the Good Shepherd--Episcopal'; GERS="b4fe82a7-32f0-4b83-9dfe-bba27dfa6cf4"
ANG=2; EAVE=4.2; TOTAL=8.6; W=23.53; D=13.99
WALL=[0.55, 0.56, 0.54, 1]; ROOF=[0.38, 0.33, 0.28, 1]; ACCENT=[0.3, 0.25, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-94.10057584,43.63678669)
FOOTPRINTS=[{'gersId': 'b4fe82a7-32f0-4b83-9dfe-bba27dfa6cf4', 'version': 2, 'outline': [[-94.100455, 43.6367893], [-94.100457, 43.6368454], [-94.1005858, 43.636843], [-94.1005843, 43.6367993], [-94.1007459, 43.6367964], [-94.100743, 43.6367139], [-94.1005166, 43.6367181], [-94.1005191, 43.6367881], [-94.100455, 43.6367893]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000feeceda6d8657c0abf8d04f82d14540e06932e36d8657c0d4cd6a2684d145404a5c6cff6f8657c0e0d7481284d145406dbf21f96f8657c0cfceb3a382d14540316dee9e728657c0f31a608b82d145404293c492728657c04db450d77fd14540216d2ddd6e8657c0b9228cfa7fd14540e5c7a9e76e8657c0b1fdbf4582d145400feeceda6d8657c0abf8d04f82d14540",-94.10057584,43.63678669)
T,_th=uv_transform(ANG)
A=-13.74; B=9.79; C=-7.74; E=6.25; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A+4,B,C,E,0,EAVE); s.roof_gable(A+4,B,C,E,EAVE,TOTAL,axis='u',over=0.35); s.walls(A,A+7,C,E-6,0,3.4); s.roof_gable(A,A+7,C,E-6,3.4,6.0,axis='v',over=0.3); s.box(B-4.6,B-1.4,E-3.4,E-0.2,0,8.8,mat='wall'); s.pyramid(B-3,E-1.8,1.9,1.9,8.8,12.6); s.walls((A+B)/2-1.6,(A+B)/2+1.6,E,E+2.2,0,3.2); s.roof_gable((A+B)/2-1.6,(A+B)/2+1.6,E,E+2.2,3.2,5.6,axis='v',over=0.25)
    # Stage 2: openings/features
    [s.win(F,t,0.85,1.4,3.8,'gothic') for t in (0.32,0.48,0.64,0.80)]; [s.win(Bk,t,0.85,1.4,3.8,'gothic') for t in (0.32,0.48,0.64,0.80)]; s.win(F,0.5,0.8,3.9,4.7,'disc'); s.win(F,0.5,1.2,0.2,2.7,'door'); s.win(Rt,0.5,1.1,1.5,4.2,'gothic'); s.win(F,0.90,0.7,5.2,7.6,'gothic'); [s.win(Lf,t,0.8,1.2,2.9,'gothic') for t in (0.3,0.6)]
    # Stage 3: materials/refinement
    [s.box(u-0.28,u+0.28,E,E+0.55,0,3.6,mat='wall') or s.box(u-0.28,u+0.28,C-0.55,C,0,3.6,mat='wall') for u in (A+6,A+10,A+14,A+18) if u<B-5]; [s.dormer(B-3,E-1.8+ (1.9 if f=='N' else -1.9),f,9.6,w=0.7,h=1.0,depth=0.8) for f in ('S','N')]; s.band(A+4,B,C,E,0,0.7,mat='trim',off=0.06); s.steps(F,0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 8.6m from nomination form + photo proportion; Overture height 5.028745174407959 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
