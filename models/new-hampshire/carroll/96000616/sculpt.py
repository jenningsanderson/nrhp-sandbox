#!/usr/bin/env python3
"""Remick, Capt. Enoch, House (96000616), 4 Great Hill Rd., Tamworth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Ca1808/1830/1850 south-facing 2.5-story L-plan woodframe, granite foundation, standing-seam metal gable roof N-S, 2 brick chimneys, clapboard pilasters/modillions; 5-bay pedimented south facade center double entry sidelights, Palladian window above, 15/15 gable window, flat portico; 8-bay west elevation, east screened porch, offset 1.5-story NW rear addition. Photo 1 viewed (SE). Wagon shed/barn N in merged footprint not modelled.
MATCH: Chosen e812f522 polygon-overlap1.00 score30 dist282m from 69-acre parcel point, 361.2m2 merged footprint whose S portion is L-plan house (11.2m south front, long N-S ell) + N merged shed/barn; assumptive identity_held, complex/merged flag. Other overlap candidates rejected as outbuildings/neighbours (rectangular shed, irregular barns).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 24.6deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000616"; NAME="Remick, Capt. Enoch, House"; GERS="e812f522-7658-42bc-9297-ed59e1bbccf0"
ANG=24.6; EAVE=7.6; TOTAL=10.8
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.55, 0.56, 0.57, 1]; ACCENT=[0.18, 0.2, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.2667468,43.8603544)
FOOTPRINTS=[
 {'gersId': 'e812f522-7658-42bc-9297-ed59e1bbccf0', 'version': 4, 'outline': [[-71.2667589, 43.8602177], [-71.2667089, 43.8601395], [-71.2665816, 43.8601819], [-71.2667463, 43.8604392], [-71.2666799, 43.8604613], [-71.2667264, 43.860534], [-71.2668449, 43.8604946], [-71.2667974, 43.8604203], [-71.2668138, 43.8604148], [-71.2667807, 43.8603632], [-71.2668019, 43.8603562], [-71.2667213, 43.8602302], [-71.2667589, 43.8602177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000afdaeb9312d151c05d78149d1bee454056c334c211d151c0b83f170d19ee4540c86d45ac0fd151c03a8ec4701aee45400eb5125f12d151c0241928df22ee45400940924811d151c0a07c8b9823ee4540b53e9b0b12d151c04c8c65fa25ee4540aea6a1fc13d151c03bb1e2af24ee45401aea663513d151c042a89c4022ee4540c647307a13d151c0487f791222ee45400e6d5bef12d151c049579f6120ee4540afc0464813d151c096f4e62620ee4540622937f611d151c00904f0051cee4540afdaeb9312d151c05d78149d1bee4540",-71.2667468,43.8603544)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    # Stage-5: house separated from the merged north wagon shed/barn --
    # house roof/ell now stop at v=1.0; the north merged mass is a low,
    # weathered-shingle shed/barn, not a continuation of the house.
    s.walls(-7.1,4.1,-22.9,-13.3,0,7.6); s.roof_gable(-7.1,4.1,-22.9,1.0,7.6,10.8,axis='v',over=0.35)
    s.walls(-3.9,3.9,-13.3,1.0,0,7.6)
    s.walls(-3.9,3.9,1.0,8.5,0,3.6,mat='roof'); s.roof_gable(-3.9,3.9,1.0,8.5,3.6,5.4,axis='v',over=0.3)
    s.win(((-3.9,8.5),(3.9,8.5)),0.5,2.6,0.15,2.9,'door')  # barn door, north gable
    s.win(((-3.9,8.5),(3.9,8.5)),0.5,0.8,3.9,4.9,mat='trim')  # loft opening
    s.walls(-7.1,-3.9,2.0,8.5,0,4.6); s.roof_gable(-7.1,-3.9,2.0,8.5,4.6,6.8,axis='v',over=0.3)
    s.band(-7.1,4.1,-22.9,-13.3,0,0.7,mat='trim',off=0.05)
    # Openings/features
    F=((-7.1,-22.9),(4.1,-22.9))
    for t in (0.12,0.32,0.68,0.88):
        s.win(F,t,0.95,1.3,3.4); s.win(F,t,0.95,4.5,6.5)
    s.win(F,0.5,1.5,0.7,3.5,'door'); s.win(F,0.5,1.7,4.4,6.6,'arch'); s.win(F,0.5,0.9,8.2,9.8)
    W=((-3.9,1.0),(-3.9,-13.3))  # 8-bay west elevation of the house only
    for k in range(8):
        t=0.07+k*0.123; s.win(W,t,0.9,1.3,3.4); s.win(W,t,0.9,4.5,6.5)
    E=((3.9,-13.3),(3.9,1.0))
    for t in (0.15,0.4,0.65,0.9): s.win(E,t,0.9,4.5,6.5)
    for t in (0.15,0.9): s.win(E,t,0.9,1.3,3.4)  # ground floor behind screened porch
    # Materials/refinement
    s.box(-3.4,0.4,-24.3,-22.9,3.7,3.95,mat='roof')
    for u in (-3.1,0.1): s.column(u,-24.0,0.7,3.7,0.13)
    s.chimney(-1.5,-19.0,9.0,11.9,w=1.0,mat='accent'); s.chimney(-1.5,-3.0,9.0,11.9,w=1.0,mat='accent')
    # Stage-5: 1-story screened east porch properly supported -- deck,
    # columns ground-to-roof, screen panels, sloped roof (was a roof slab
    # floating at second-floor height on stub columns)
    s.box(3.9,5.5,-10.0,0.5,0,0.35,mat='trim')
    s.roof_shed_u(3.9,5.6,-10.0,0.5,3.65,3.3,over=0.2)
    for v in (-9.6,-6.5,-3.4,-0.3,0.2): s.column(5.35,v,0.35,3.35,0.1)
    s.seg((5.38,-9.8),(5.38,0.3),0.85,3.3,mat='accent')  # screen panels
    s.seg((5.5,0.5),(3.9,0.5),0.85,3.3,mat='accent')
    s.rail(((5.4,-9.9),(5.4,0.4)),0.35,0.9,n=14)
    for u in (-5.8,-3.5,0.5,2.8):
        s.box(u-0.68,u-0.52,-23.02,-22.9,1.3,3.4,mat='accent'); s.box(u+0.52,u+0.68,-23.02,-22.9,1.3,3.4,mat='accent')
    s.steps(F,0.5,w=2.4,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/ridge 10.8m 2.5-story photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
