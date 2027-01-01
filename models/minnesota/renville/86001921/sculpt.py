#!/usr/bin/env python3
"""Minneapolis and St. Louis Depot (86001921), Park St. and Second Ave. S, Fairfax.
Evidence: c.1883 one-story stucco-covered woodframe combination depot, gabled roof wide overhanging eaves unusual brackets, stickwork west+east gable facades, tall narrow 4/4 sash, freight doors north/south/east, two single-leaf doors south, rectangular trackside bay window south, FAIRFAX sign west gable, asphalt shingles. Photos west/south/east viewed.
MATCH: score 35.4, dist 4.6m nearest, area 255m2, margin 11.6; footprint 25.5x9.9m long depot plan fits.
Frame: u width 25.5m at 2.8deg, v depth 9.9m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001921"; NAME="Minneapolis and St. Louis Depot"; GERS="861b1abf-e7ba-4ca3-8c09-bfda6727723e"
ANG=2.8; EAVE=3.5; TOTAL=5.8; W=25.5; D=9.9
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.32, 0.3, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-94.72019973, 44.52632215)
FOOTPRINTS=[
 {'gersId': '861b1abf-e7ba-4ca3-8c09-bfda6727723e', 'version': 4, 'outline': [[-94.7200361, 44.526283], [-94.7200423, 44.5263727], [-94.7203634, 44.5263613], [-94.7203571, 44.5262716], [-94.7200361, 44.526283]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f5c4b1215ae57c06bb8c83d5d434640258f4c2c15ae57c0ed003e2e60434640100f176f1aae57c0a5b09cce5f434640407caa541aae57c0246827de5c4346401f5c4b1215ae57c06bb8c83d5d434640",-94.72019973,44.52632215)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - long one-story depot, ridge E-W, wide eaves
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=1.1)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
    # Stage 2: openings - south trackside bay, freight+passenger doors
    s.win(F,0.30,1.0,0.2,2.7,'door'); s.win(F,0.42,1.0,0.2,2.7,'door')
    s.win(F,0.62,2.4,0.2,3.0,'door'); s.win(F,0.85,2.4,0.2,3.0,'door')
    s.win(F,0.14,0.85,0.9,2.9); s.win(F,0.52,0.85,0.9,2.9)
    s.win(Bk,0.25,2.4,0.2,3.0,'door'); s.win(Bk,0.55,0.85,0.9,2.9); s.win(Bk,0.8,0.85,0.9,2.9)
    s.win(Lf,0.3,0.85,0.9,2.9); s.win(Lf,0.7,0.85,0.9,2.9)
    s.win(Rt,0.5,2.2,0.2,3.0,'door')
    # Stage 3: trackside bay, brackets, sign band, chimneys, platform
    s.box(-5.2,-2.6,-D2-1.0,-D2,0,3.0,mat='wall')
    s.roof_shed_v(-5.2,-2.6,-D2-1.0,-D2,3.0,3.45,over=0.2)
    s.win(((-5.2,-D2-1.0),(-2.6,-D2-1.0)),0.5,1.8,1.0,2.7)
    s.brackets(F,3.45,n=16); s.brackets(Bk,3.45,n=16)
    s.box(-W2-0.08,-W2+0.02,-1.6,1.6,3.9,4.35,mat='trim')  # FAIRFAX sign (lettering not modelled)
    s.chimney(-7.5,0,5.0,6.5,0.6); s.chimney(5.5,0,5.0,6.5,0.6)
    s.box(-W2,W2,-D2-2.2,-D2,0,0.28,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
