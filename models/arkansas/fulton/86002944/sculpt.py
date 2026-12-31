#!/usr/bin/env python3
"""Saint Andrew's Episcopal Church (86002944), AR 9, Mammoth Spring.
Evidence: 1888 Gothic Revival wood-frame church, rectangular plan, native stone foundation/half-basement north, vertical board-and-batten siding, composition shingle steep gable roof, brick chimneys piercing centre of east and west slopes. Front facade double-door entry, three pointed-arch casement windows above (centre taller, transom-like); east/west sides identical four evenly spaced 2/2 pointed-arch double-hung windows; rear north single triangular gable casement + basement door/window. Moved c.1920 to Sixth/Main, orientation changed. Text PDF; Photos PDF not digitized. Wall colour not stated, pale inference.
MATCH: nearest score 17.3 dist 22.7m area 234.2m2 OSM+ML diagonal rectangle on Mammoth Spring grid; rival c4e31967 27.9m NE similar size with ML height 7.1m - identity_held, nearest chosen, rival explicitly noted. Stage-5 fix: massing shrunk within chosen footprint to 18.0x9.6m with eave raised to 4.6m/total 8.6m so walls no longer read long/low/oversize; no documented dimensions, identity/scale remain unverified vs rival. Front taken as SW (-u) end per diagonal grid. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: footprint u 21.0m at 34.3deg, v depth 11.2m; model 18.0x9.6m centred within it.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002944"; NAME="Saint Andrew's Episcopal Church"; GERS="f96d4644-24b9-4d82-aabd-4db8c44511b7"
ANG=34.3; EAVE=4.6; TOTAL=8.6; W=18.0; D=9.6  # shrunk within 21.0x11.2 footprint, see docstring
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.28, 0.3, 0.32, 1]; TEXTURE="wood"
ANCHOR=(-91.53271670,36.49485805)
FOOTPRINTS=[
 {'gersId': 'f96d4644-24b9-4d82-aabd-4db8c44511b7', 'version': 2, 'outline': [[-91.5326556, 36.4949529], [-91.5328488, 36.4948467], [-91.5327778, 36.4947632], [-91.5325846, 36.4948694], [-91.5326556, 36.4949529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000082830717e256c0ba47db9d5a3f42409f6dda311ae256c04a84fc22573f42403bc20e0819e256c0d5a18966543f42409cd6b7dd15e256c0446568e1573f42400082830717e256c0ba47db9d5a3f4240",-91.53271670,36.49485805)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    s.box(-W2,W2,-D2,D2,0,0.7,mat='trim')  # stone foundation
    # Stage 2: openings/features
    F=((-W2,-D2),(-W2,D2)); Bk=((W2,D2),(W2,-D2)); Lf=((-W2,-D2),(W2,-D2)); Rt=((W2,D2),(-W2,D2))
    s.win(F,0.5,1.7,0.3,2.9,'door')
    s.win(F,0.5,0.9,3.2,5.6,'gothic'); s.win(F,0.30,0.8,3.2,5.0,'gothic'); s.win(F,0.70,0.8,3.2,5.0,'gothic')
    for seg in (Lf,Rt):
        for t in (0.16,0.39,0.62,0.85): s.win(seg,t,0.95,1.2,3.7,'gothic')
    s.win(Bk,0.5,0.9,4.6,6.2,'gothic')  # triangular rear gable window approx
    s.win(Bk,0.35,1.0,0.1,1.8,'door'); s.win(Bk,0.65,0.8,0.4,1.4)
    # Stage 3: materials/refinement
    s.chimney(0,-2.2,6.2,8.3,0.6); s.chimney(0,2.2,6.2,8.3,0.6)  # slope chimneys
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    s.band(-W2,W2,-D2,D2,4.4,4.6,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 8.6m steep Gothic gable from description (stage-5 proportion fix); ML height 3.5m disregarded, rival footprint height noted in match.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
