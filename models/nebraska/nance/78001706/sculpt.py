#!/usr/bin/env python3
"""U.S. Indian Industrial School (78001706), NE 22, Genoa.
Evidence: Complex of 18 contributing buildings; modeled building is the named Genoa Indian Industrial School Museum / Shop Building (1907, eastern half 1911 addition): two-story brick, metal-shingled roof, 34x90ft, symmetrical original plan, double end chimneys plus two on addition gable (six total), door centered on south facade flanked by wagon doors, stone sills, red brick painted/stained cream on south/east/west. Photo 1 (Shop Building, view NE) viewed; other campus buildings not modeled.
MATCH: score 41.1, polygon-overlap 0.73, name-sim 0.77 'Genoa Indian Industrial School Museum', area 351.6m2, ~30x11m vs documented 27.4x10.4m. Dist 227m is to NRHP campus point, not building. Complex: only this matched building sculpted, remaining contributing buildings flagged unmodeled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -6.5deg; model rect u -15.1..15.1, v -5.6..5.6 metres in that frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001706"; NAME="U.S. Indian Industrial School"; GERS="1accc957-cd25-425a-8a26-9a2f37826e7c"
ANG=-6.5; EAVE=6.9; TOTAL=9.4
U0,U1,V0,V1=-15.1,15.1,-5.6,5.6
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.72412060,41.44954835)
FOOTPRINTS=[{'gersId': '1accc957-cd25-425a-8a26-9a2f37826e7c', 'version': 2, 'outline': [[-97.723932, 41.4495848], [-97.7242936, 41.4496154], [-97.7243092, 41.4495119], [-97.7239476, 41.4494813], [-97.723932, 41.4495848]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c921e2e6546e58c0ac63a6fe8bb94440ef2c8bd35a6e58c0946357ff8cb94440488cf9145b6e58c0d7d41e9b89b9444022815028556e58c0f0d46d9a88b94440c921e2e6546e58c0ac63a6fe8bb94440",-97.72412060,41.44954835)
T,_th=uv_transform(ANG)
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.14,0.5,0.86): s.win(S,t,2.6,0.15,2.9,'door')
    for t in (0.32,0.68): s.win(S,t,1.1,0.2,2.6,'door')
    for i in range(9): s.win(S,0.08+i*0.105,0.9,4.2,6.1)
    for i in range(6): s.win(N,0.12+i*0.15,0.9,4.2,6.1); s.win(N,0.12+i*0.15,0.9,1.2,2.9)
    for t in (0.3,0.7): s.win(W,t,0.9,4.2,6.1); s.win(E,t,0.9,4.2,6.1)
    # Stage 3: materials/refinement
    for u,v in ((-14.2,-2.6),(-14.2,2.6),(0.2,-1.2),(14.2,-2.6),(14.2,2.6),(7.5,0)):
     s.chimney(u,v,7.6,10.1,0.75)
    s.band(U0,U1,V0,V1,6.55,6.85,mat='trim',off=0.06)
    s.band(U0,U1,V0,V1,3.35,3.55,mat='trim',off=0.04)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 9.4m from two-story form and photo proportion; Overture height 4.69m rejected as too low for two stories.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
