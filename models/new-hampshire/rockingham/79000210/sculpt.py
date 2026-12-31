#!/usr/bin/env python3
"""South Parish (79000210), 292 State St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
1824-26 Rockport granite church, quarry-faced ashlar, hammered granite basement courses; 92x66ft, 26ft basement to coving, portico projecting 17ft narrower than facade on four Tuscan granite columns (29in base) + four pilasters, three doorways in arched niches with voussoirs, continuous granite steps three sides, five arched side windows rising nearly to angular stone cornice, granite belfry with low hipped roof above ridge, four arched louvered openings.
MATCH: Chosen cd16228c score54.3 dist2.4m area764.2m2 named South Church, class church; 21.3m width = 66ft facade, portico projection in footprint. Footprint depth 37.5m exceeds 92+17ft=33.2m, so rear 5.6m modelled lower as merged/added length and flagged. Rejected 0d3f885d Daily Times Building (named neighbour).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 25deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000210"; NAME="South Parish"; GERS="cd16228c-55a1-4843-b06e-37cd8d938290"
ANG=25; EAVE=8.0; TOTAL=14.8
WALL=[0.62, 0.6, 0.57, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.5, 0.48, 0.45, 1]; TEXTURE="stone"
ANCHOR=(-70.7576010,43.0754819)
FOOTPRINTS=[{'gersId': 'cd16228c-55a1-4843-b06e-37cd8d938290', 'version': 2, 'outline': [[-70.7577621, 43.0755009], [-70.7575864, 43.0752261], [-70.7573499, 43.0753067], [-70.7575255, 43.0755814], [-70.7575494, 43.0755733], [-70.75757, 43.0756055], [-70.7577425, 43.0755466], [-70.757722, 43.0755146], [-70.7577621, 43.0755009]]}]
UVPTS=[(-10.99, 7.44), (-10.88, -26.13), (10.32, -26.18), (10.21, 7.38), (8.07, 7.39), (8.06, 11.32), (-7.41, 11.35), (-7.39, 7.44)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007d699b2c7fb051c0c7287403aa8945403df9aa4b7cb051c01fa74302a18945403f08b76b78b051c0b8d562a6a3894540b5183c4c7bb051c0cb97bca6ac894540af867ab07bb051c0b4f9c962ac894540919be1067cb051c0e9f2e670ad894540841266da7eb051c07929d082ab8945406c5d6a847eb051c06daf6076aa8945407d699b2c7fb051c0c7287403aa894540",-70.7576010,43.0754819)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 3: materials/refinement (bands, chimneys, porches, steps).
    s.walls(-11.0,10.3,-20.6,7.4,0,8.0)  # main granite body (92ft), front NW v=7.4
    s.roof_gable(-11.0,10.3,-20.6,7.4,8.0,11.6,axis='v',over=0.35)
    s.walls(-11.0,10.3,-26.2,-20.6,0,6.5)  # rear length beyond nomination dims, lower
    s.roof_gable(-11.0,10.3,-26.2,-20.6,6.5,9.6,axis='v',over=0.3)
    s.roof_gable(-7.4,8.1,7.4,11.3,8.0,10.9,axis='v',over=0.3)  # portico pediment
    s.box(-7.6,8.3,10.85,11.35,7.45,8.05,mat='trim')  # portico entablature
    for u in (-6.2,-1.9,2.4,6.7): s.column(u,10.9,0.7,7.45,0.37)  # Tuscan granite columns
    s.walls(-2.8,2.1,3.2,7.4,9.6,13.4)  # granite belfry above ridge
    s.pyramid(-0.35,5.3,2.7,2.4,13.4,14.8)  # low hipped belfry roof
    for t in (0.12,0.31,0.5,0.69,0.88):
        s.win(((10.3,7.4),(10.3,-20.6)),t,1.45,1.8,7.3,'arch')
        s.win(((-11.0,-20.6),(-11.0,7.4)),t,1.45,1.8,7.3,'arch')
    F=((-7.4,7.4),(8.1,7.4))
    for t in (0.2,0.5,0.8): s.win(F,t,1.5,0.7,4.4,'arch')
    for seg in (((2.1,7.4),(2.1,3.2)),((-2.8,7.4),(2.1,7.4)),((-2.8,3.2),(-2.8,7.4)),((2.1,3.2),(-2.8,3.2))):
        s.win(seg,0.5,1.3,10.6,13.0,'arch')  # belfry louvered openings
    s.box(-8.2,8.9,7.2,11.9,0,0.7,mat='accent')  # continuous granite steps mass
    s.band(-11.0,10.3,-20.6,7.4,7.55,8.0,mat='trim',off=0.15)  # angular stone cornice
    s.band(-11.0,10.3,-20.6,7.4,0,1.1,mat='accent',off=0.08)  # hammered granite basement
    for u in (-6.2,-1.9,2.4,6.7): s.box(u-0.3,u+0.3,7.3,7.55,0.7,7.45,mat='trim')  # pilasters
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 14.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
