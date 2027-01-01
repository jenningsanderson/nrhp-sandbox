#!/usr/bin/env python3
"""Lightkeeper's House (78001528), 12 S. Broadway, Grand Marais.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1896 Lightkeeper's House, 2-storey vernacular frame mechanics cottage, sawtooth shingles entire 2nd storey+entrance portico, narrow-lap clapboard 1st, rectangular plan slight projecting central bay, gable roof slate diamond pattern, concrete/brick-veneer foundation, museum. Photo SW perspective viewed: front gable, side gable dormer/bay, small portico.
MATCH: score40 dist0 name Cook County History Museum (its museum use) area234m2 elongated 8.2x29 incl rear additions; house modelled forward, lower rear ell behind. GERS c2dcdc4c-cb43-4f1f-a25e-06681fece9b1 score 40.0 dist 0.0m area 234m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=8.2m at 90deg, v=29.0m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001528"; NAME="Lightkeeper's House"; GERS="c2dcdc4c-cb43-4f1f-a25e-06681fece9b1"
ANG=90; EAVE=6.2; TOTAL=9.0; W=8.18; D=29.05
WALL=[0.9, 0.88, 0.8, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="clapboard"
ANCHOR=(-90.33266083,47.74901192)
FOOTPRINTS=[{'gersId': 'c2dcdc4c-cb43-4f1f-a25e-06681fece9b1', 'version': 1, 'outline': [[-90.3324668, 47.7490474], [-90.3328542, 47.7490489], [-90.3328549, 47.7489765], [-90.3324674, 47.7489749], [-90.3324668, 47.7490474]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005f40d422479556c0b11303c9e0df474085d5b37b4d9556c0694d98d5e0df47400e74a37e4d9556c07c7c4276dedf47401d7f5825479556c02f83d668dedf47405f40d422479556c0b11303c9e0df4740",-90.33266083,47.74901192)
T,_th=uv_transform(ANG)
A=-4.09; B=4.09; C=-14.52; E=14.53; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C+15,E,0,EAVE); s.roof_gable(A,B,C+15,E,EAVE,TOTAL,axis='v',over=0.35); s.walls(A+0.8,B-0.8,C,C+15,0,4.0); s.roof_gable(A+0.8,B-0.8,C,C+15,4.0,6.2,axis='v',over=0.3); s.box((A+B)/2-1.5,(A+B)/2+1.5,E,E+1.7,0,0.4,mat='trim'); s.pyramid((A+B)/2,E+0.85,1.8,1.1,3.1,4.3)
    # Stage 2: openings/features
    [s.win(F,t,0.9,1.2,3.1) for t in (0.22,0.78)]; [s.win(F,t,0.9,4.0,5.9) for t in (0.25,0.75)]; s.win(F,0.5,1.1,0.4,2.9,'door'); s.win(F,0.5,0.8,6.8,8.0); [s.win(Lf,t,0.9,1.2,3.1) or s.win(Lf,t,0.9,4.0,5.9) for t in (0.62,0.78,0.92)]; [s.win(Rt,t,0.9,1.2,3.1) or s.win(Rt,t,0.9,4.0,5.9) for t in (0.62,0.78,0.92)]
    # Stage 3: materials/refinement
    s.band(A,B,C+15,E,3.45,3.7,mat='trim',off=0.07); [s.column(u,E+1.5,0.4,3.1,0.09) for u in ((A+B)/2-1.35,(A+B)/2+1.35)]; s.dormer(A+0.1,(C+15+E)/2,'W',6.6,w=1.6,h=1.7,depth=1.6); s.chimney((A+B)/2+1.8,C+18,8.0,9.9,0.7); s.steps(F,0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
