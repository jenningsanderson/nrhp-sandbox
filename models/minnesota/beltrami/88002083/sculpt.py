#!/usr/bin/env python3
"""District No. 132 School (88002083), CR 500, Pinewood.
Evidence: Debs Consolidated School c.1915: rectangular wood-frame two-story hip-roofed school, concrete foundation, clapboard/corner boards, composition shingles, white paint; principal west facade Classical Revival with frieze, monumental paired porticos with oculus in tympanum, panelled pilasters, twin Tuscan columns in antis on stepped podium sheltering door + tall 55-light window, three-bay center with false balcony, end bays, square bell tower on flared base with pyramidal roof/flagpole; south gallery addition, east window banks + garage addition. Photo confirms.
MATCH: GERS e982ff52-bbf2-410f-8c70-db38c477b6e2 v1 score 30.1 dist 9.9m area 396.1m2 margin 23.9; anchor=footprint ring vertex-mean, never NRHP point. Held: identity_held assumptive nearest (score<34, dist 9.9m); awaiting judge.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="88002083"; NAME="District No. 132 School"; GERS="e982ff52-bbf2-410f-8c70-db38c477b6e2"
ANG=0; EAVE=7.2; TOTAL=10.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-95.12867246,47.73092657)
FOOTPRINTS=[{'gersId': 'e982ff52-bbf2-410f-8c70-db38c477b6e2', 'version': 1, 'outline': [[-95.128662, 47.7310194], [-95.1288334, 47.7310212], [-95.1288379, 47.7308338], [-95.1286641, 47.7308318], [-95.1286632, 47.7308713], [-95.1285295, 47.7308698], [-95.1285267, 47.7309819], [-95.1286629, 47.7309834], [-95.128662, 47.7310194]]}]
PTS_UV=[(0.78, 10.26), (-12.05, 10.46), (-12.39, -10.26), (0.63, -10.48), (0.69, -6.11), (10.7, -6.28), (10.91, 6.12), (0.72, 6.28)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003b8f8aff3bc857c0ebde2f0b92dd47407be871ce3ec857c06257491a92dd47400fbf51e13ec857c0dce742f68bdd4740d56a59083cc857c03bf07be58bdd4740b80c93043cc857c0e18ad5308ddd47408fc4cbd339c857c0295140248ddd47406b4a0dc839c857c0e63b9dd090dd474058ed50033cc857c09e7532dd90dd47403b8f8aff3bc857c0ebde2f0b92dd4740",-95.12867246,47.73092657)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12.4,0.8,-10.5,10.5,0,EAVE); s.roof_hip(-12.4,0.8,-10.5,10.5,EAVE,TOTAL,5.5,over=.55)
    s.walls(0.7,10.9,-6.3,6.3,0,6.4); s.roof_hip(0.7,10.9,-6.3,6.3,6.4,8.7,4,over=.45)
    s.box(8.5,12.3,-4,2,0,3.0,mat='wall'); s.box(8.4,12.4,-4.1,2.1,3.0,3.25,mat='roof')
    # Stage 2: openings/features
    F=((-12.4,-10.5),(-12.4,10.5)); Sf=((-12.4,-10.5),(0.8,-10.5)); N=((0.8,10.5),(-12.4,10.5)); E=((10.9,-6.3),(10.9,6.3))
    for t in (.08,.38,.5,.62,.92):
        s.win(F,t,1.05,1.15,3.35); s.win(F,t,1.05,4.25,6.55)
    for t in (.23,.77):
        s.win(F,t,1.15,.55,3.0,'door'); s.win(F,t,.85,4.0,6.8)
    for t in (.2,.45,.7,.9):
        s.win(Sf,t,1.0,1.2,3.3); s.win(Sf,t,1.0,4.3,6.5)
        s.win(N,t,1.0,1.2,3.3); s.win(N,t,1.0,4.3,6.5)
    for t in (.18,.38,.58,.78,.93):
        s.win(E,t,1.0,1.2,3.2); s.win(E,t,1.0,4.0,6.0)
    # Stage 3: materials/refinement
    for vc in (-5.7,5.7):
        s.box(-13.55,-12.4,vc-1.55,vc+1.55,.45,.75,mat='trim')
        s.box(-13.55,-12.4,vc-1.55,vc+1.55,6.95,7.3,mat='trim')
        s.pyramid(-12.95,vc,.75,1.7,7.3,8.25,mat='roof')
        for dv in (-1.25,1.25): s.column(-13.35,vc+dv,.75,6.95,.15)
        s.win(((-12.4,vc-1.4),(-12.4,vc+1.4)),.5,.8,7.45,8.0,'disc')
    s.box(-12.75,-12.4,-2.4,2.4,3.65,3.95,mat='trim')
    s.rail(((-12.75,-2.4),(-12.75,2.4)),3.95,4.75,n=9)
    s.box(-10.6,-8.2,-1.2,1.2,8.7,9.25,mat='trim')
    s.walls(-10.2,-8.6,-.8,.8,9.25,11.15)
    s.pyramid(-9.4,0,1.15,1.15,11.15,12.55,mat='roof')
    s.column(-9.4,0,12.4,14.0,.04,mat='accent')
    s.band(-12.4,0.8,-10.5,10.5,6.8,7.2,mat='trim',off=.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.0m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
