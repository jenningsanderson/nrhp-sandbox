#!/usr/bin/env python3
"""Mahnomen County Courthouse (84001488), 311 N. Main St., Mahnomen.
Evidence: 1909 two-story flat-roofed red-brick Neoclassical courthouse on high raised basement, limestone sills/watercourse, three bays on front and sides with slightly projecting center bays, front center pavilion with brick pilasters rising to classical pediment with partial returns enclosing 'Mahnomen Co. Courthouse', dentillated cornice, rectangular first-floor and arched second-floor windows (arched tops later metal-panelled), limestone entablature over entrance; 1977 large lower two-story brick addition behind (west) attached by brick-and-glass passageway, wide low windows, all rear original fenestration covered. Photos 1 and 3 viewed (front east elevation; side+addition).
MATCH: Chosen candidate 0: score 35.8, dist 4.2 m, area 1064.5 m2, height 7.66 m, sources OpenStreetMap+Microsoft ML. Merged footprint contains original east block (15.3x18.7 m), connector and 1977 west addition; all three masses modelled within footprint. Identity confident (courthouse block, Main St east front); footprintProblem merged/complex in spirit - original+addition in one GERS.
Anchor = footprint ring vertex-mean (-95.96950534, 47.31781049), never NRHP point [-95.96929037999996, 47.31769110100004].
Frame angle 0 deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="84001488"; NAME="Mahnomen County Courthouse"; GERS="f8de17b2-f915-4946-8a35-fbb19fc50f02"
ANG=0; EAVE=9.4; TOTAL=10.6
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-95.96950534,47.31781049)
FOOTPRINTS=[
 {'gersId': 'f8de17b2-f915-4946-8a35-fbb19fc50f02', 'version': 2, 'outline': [[-95.9694643, 47.3179315], [-95.96974, 47.3179333], [-95.9697415, 47.3178247], [-95.9697772, 47.3178249], [-95.9697781, 47.3177544], [-95.9697463, 47.3177542], [-95.9697477, 47.3176569], [-95.9694575, 47.317655], [-95.9694561, 47.3177534], [-95.96937, 47.3177528], [-95.9693703, 47.317729], [-95.9691691, 47.3177277], [-95.9691667, 47.3178962], [-95.9693524, 47.3178974], [-95.9693527, 47.3178775], [-95.9694508, 47.3178781], [-95.96945, 47.3179314], [-95.9694643, 47.3179315]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000eec8fdb30bfe57c0226fb9fab1a84740e0675c3810fe57c099e7d209b2a84740bc04a73e10fe57c0362ed27aaea84740039a63d410fe57c05fad7f7caea8474021f829d810fe57c07e141a2daca84740b0fac85210fe57c055956c2baca84740c237a85810fe57c0a46c36fba8a847402a5778970bfe57c0983446eba8a84740181a99910bfe57c0ae98b624aca847404eee77280afe57c0311bae1faca84740ad0dba290afe57c0d2fe0758aba84740cd32d5dd06fe57c04344204daba84740d337c4d306fe57c0e7429bd2b0a847402513a6de09fe57c0e13dacdcb0a847408432e8df09fe57c02f51bd35b0a8474030455e7b0bfe57c0accec53ab0a84740dc4603780bfe57c08dafe2f9b1a84740eec8fdb30bfe57c0226fb9fab1a84740",-95.96950534,47.31781049)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(10.2,25.5,-9.1,9.6,0,9.4)  # 1909 original, east block
    s.box(10.0,25.7,-9.3,9.8,9.4,9.65,mat='roof')  # flat roof/parapet slab
    s.walls(3.7,10.2,-6.3,7.5,0,5.6)  # brick/glass connector
    s.box(3.6,10.3,-6.4,7.6,5.6,5.8,mat='roof')
    s.walls(-18.3,3.7,-17.1,13.5,0,6.9)  # 1977 addition, lower two-story
    s.walls(-20.6,-18.2,-6.2,1.6,0,6.9)  # west protrusion in footprint
    s.box(-18.5,3.9,-17.3,13.7,6.9,7.1,mat='roof')
    # Stage 2 openings

    E=((25.5,-9.1),(25.5,9.6)); N=((10.2,9.6),(25.5,9.6)); S=((25.5,-9.1),(10.2,-9.1))
    for t in (0.18,0.82):
        s.win(E,t,2.0,2.2,4.6); s.win(E,t,2.0,5.6,8.4,'arch')
    s.win(E,0.5,2.0,5.6,8.4,'arch'); s.win(E,0.5,1.8,0.4,3.4,'door')
    for seg in (N,S):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.7,2.2,4.6); s.win(seg,t,1.7,5.6,8.4,'arch')
    AN=((-18.3,13.5),(3.7,13.5)); AS=((3.7,-17.1),(-18.3,-17.1)); AW=((-18.3,-17.1),(-18.3,13.5))
    for seg in (AN,AS):
        for t in (0.15,0.35,0.55,0.75,0.92):
            s.win(seg,t,2.4,1.4,2.8); s.win(seg,t,2.4,4.4,5.8)
    for t in (0.2,0.45,0.7,0.9):
        s.win(AW,t,2.2,1.4,2.8); s.win(AW,t,2.2,4.4,5.8)
    s.win(((10.2,-6.3),(10.2,7.5)),0.5,3.0,1.0,4.8)  # connector glass (covered rear wall zone)
    # Stage 3 refinement

    s.band(10.2,25.5,-9.1,9.6,9.05,9.4,mat='trim',off=0.09)  # dentillated cornice
    s.band(10.2,25.5,-9.1,9.6,1.15,1.45,mat='trim',off=0.07)  # limestone watercourse
    s.box(25.5,25.85,-3.4,3.4,0,9.4,mat='wall')  # projecting front pavilion
    s.box(25.5,26.0,-3.6,3.6,9.4,9.75,mat='trim')
    # pediment: stepped triangular approximation in trim above pavilion
    s.box(25.5,25.95,-2.6,2.6,9.75,10.05,mat='trim'); s.box(25.5,25.95,-1.6,1.6,10.05,10.35,mat='trim'); s.box(25.5,25.95,-0.7,0.7,10.35,10.6,mat='trim')
    s.box(25.85,26.05,-1.6,1.6,3.5,3.85,mat='trim')  # limestone entablature over entry
    s.steps(((25.85,-2),(25.85,2)),0.5,w=2.6,top=0.45,n=3)
    s.band(-18.3,3.7,-17.1,13.5,6.65,6.9,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.4m/total 10.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF" if "84001488"!="100012386" else "MN SHPO nomination (NPS PDFs not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
