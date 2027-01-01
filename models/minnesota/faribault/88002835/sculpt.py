#!/usr/bin/env python3
"""Memorial Library (88002835), Sixth St. and Ramsey Ave., Blue Earth.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1904 Etta C. Ross Memorial Library, 1-storey buff pressed brick raised half-storey, 24x48ft Neo-Classical, concrete foundation stone/terra-cotta trim, symmetrical projecting central entrance, 10 steps, glass doors pilasters arched multilight transom keystone, coupled Ionic columns brick bases pediment bulls-eye MEMORIAL LIBRARY architrave, paired windows each side, belt course, 1938 SE addition, gable roof. Photo looking SE viewed.
MATCH: REJECT nearest 60m2 7.3x8.2 too small vs documented 24x48ft=107m2; chosen 109m2 8.1x13.6 at 8.6m size-convergent, identity_held. GERS 3a8af59a-64ed-4c49-b196-c7289c216dcf score 31.4 dist 8.6m area 109m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=13.6m at 90deg, v=8.1m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88002835"; NAME='Memorial Library'; GERS="3a8af59a-64ed-4c49-b196-c7289c216dcf"
ANG=90; EAVE=6.8; TOTAL=9.4; W=13.56; D=8.10
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-94.09838810,43.63804597)
FOOTPRINTS=[{'gersId': '3a8af59a-64ed-4c49-b196-c7289c216dcf', 'version': 2, 'outline': [[-94.0983378, 43.638107], [-94.0984376, 43.6381073], [-94.0984384, 43.637985], [-94.0983386, 43.6379846], [-94.0983378, 43.638107]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007abda02a4b8657c0a12c7c7dadd14540972c38cd4c8657c0606b0080add14540eb2a93d04c8657c0562b137ea9d14540cebbfb2d4b8657c0032db87aa9d145407abda02a4b8657c0a12c7c7dadd14540",-94.09838810,43.63804597)
T,_th=uv_transform(ANG)
A=-6.78; B=6.78; C=-4.05; E=4.05; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C,E,0,EAVE); s.roof_gable(A,B,C,E,EAVE,TOTAL,axis='v',over=0.35); s.box(A+1.2,B-1.2,E,E+1.9,1.7,2.0,mat='trim'); s.pyramid((A+B)/2,E+0.95,W/2-0.9,1.15,7.3,8.9,mat='trim')
    # Stage 2: openings/features
    [s.win(F,t,0.95,3.4,5.9) for t in (0.18,0.82)]; [s.win(F,t,0.85,0.7,2.0) for t in (0.18,0.82)]; s.win(F,0.5,1.7,2.0,4.9,'door'); s.win(F,0.5,1.7,4.9,5.9,'arch'); [s.win(Lf,t,0.95,3.4,5.9) or s.win(Lf,t,0.85,0.7,2.0) for t in (0.3,0.55,0.8)]; [s.win(Rt,t,0.95,3.4,5.9) or s.win(Rt,t,0.85,0.7,2.0) for t in (0.3,0.55,0.8)]; s.win(F,0.5,0.75,7.65,8.4,'disc')
    # Stage 3: materials/refinement
    [s.column(u,E+1.65,2.0,7.3,0.19) for u in (A+1.7,A+2.35,B-2.35,B-1.7)]; s.box(A+1.1,B-1.1,E+1.35,E+2.0,7.05,7.45,mat='trim'); s.band(A,B,C,E,2.15,2.4,mat='trim',off=0.07); s.steps(F,0.5,w=3.4,top=2.0,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination form + photo proportion; Overture height 4.434600830078125 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
