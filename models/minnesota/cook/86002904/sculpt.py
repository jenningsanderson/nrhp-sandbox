#!/usr/bin/env python3
"""Scott, Jim, Fishhouse (86002904), US 61 at Fifth Ave., Grand Marais.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Scott Fish House, rectangular wood-frame gable roof about 25x30ft, single-leaf door centred south facade, north shed-roof structure 25x10ft, wood-shingled walls tar-paper roof, shed tar-paper walls metal roof. Photo 1950 facing north viewed: shingled gable front, chimney, nets/dock foreground.
MATCH: REJECT nearest 400m2 too large vs documented ~93m2 incl shed; chosen 132m2 10.7x12.4 at 12.8m size-convergent, identity_held. GERS bb3de18b-b98a-4e2c-a03f-558f7c7ec17d score 27.2 dist 12.8m area 132m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=10.7m at 0deg, v=12.4m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002904"; NAME='Scott, Jim, Fishhouse'; GERS="bb3de18b-b98a-4e2c-a03f-558f7c7ec17d"
ANG=0; EAVE=3.6; TOTAL=6.2; W=10.67; D=12.37
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-90.34033055,47.74878135)
FOOTPRINTS=[{'gersId': 'bb3de18b-b98a-4e2c-a03f-558f7c7ec17d', 'version': 1, 'outline': [[-90.3404018, 47.7488371], [-90.3404014, 47.7487254], [-90.3402593, 47.7487256], [-90.3402597, 47.7488373], [-90.3404018, 47.7488371]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f89fa124c99556c00844e3e4d9df4740cf20f422c99556c09e57e13bd6df47403b6af1cec69556c0c8d68e3dd6df474065e99ed0c69556c031c390e6d9df4740f89fa124c99556c00844e3e4d9df4740",-90.34033055,47.74878135)
T,_th=uv_transform(ANG)
A=-5.33; B=5.33; C=-6.18; E=6.18; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C+3,E,0,EAVE); s.roof_gable(A,B,C+3,E,EAVE,TOTAL,axis='v',over=0.35); s.walls(A+0.4,B-0.4,C,C+3,0,2.7); s.roof_shed_v(A+0.4,B-0.4,C,C+3,2.7,3.5)
    # Stage 2: openings/features
    s.win(F,0.5,1.05,0.1,2.5,'door'); s.win(F,0.22,0.8,1.3,2.7); s.win(F,0.78,0.8,1.3,2.7); s.win(F,0.5,0.7,4.2,5.3); [s.win(Lf,t,0.8,1.3,2.7) for t in (0.45,0.7)]; [s.win(Rt,t,0.8,1.3,2.7) for t in (0.45,0.7)]
    # Stage 3: materials/refinement
    s.chimney((A+B)/2+2.2,C+5,5.4,7.3,0.65,mat='accent'); s.band(A,B,C+3,E,0,0.5,mat='trim',off=0.05); s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
