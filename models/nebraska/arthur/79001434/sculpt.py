#!/usr/bin/env python3
"""Pilgrim Holiness Church (79001434), Off NE 61, Arthur.
Evidence: 1928 baled rye-straw church, 1.5 stories, 32x56 ft (9.65x17 m), 2-ft-thick stuccoed straw-bale walls, simple rectangle, small vestibule protruding from south front facade, wooden (shingle) roof re-laid 1976, exterior re-stuccoed/painted white. Photo 1 (south+east) viewed: steep front gable, small louvered cupola/belfry on ridge near front, tall side windows, front windows flanking vestibule.
MATCH: Chosen named candidate score 48.5, dist 16.5 m, name-sim 1.00, area 177.4 m2, 10.4x17.0 m vs nomination 9.65x17 m. Explicitly reject nearer 77.0 m2 candidate (score 36.3, dist 3.7 m) as too small / ancillary; name+size convergence wins.
Frame: u east / v north (footprint axes, ANG=0), bbox 10.5x17.0 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001434"; NAME="Pilgrim Holiness Church"; GERS="a4ae5c65-b59e-4558-bff6-d1f744051ca4"
ANG=0.0; EAVE=4.7; TOTAL=7.9; W=10.52; D=17.05
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-101.68855825,41.57085420)
FOOTPRINTS=[
 {'gersId': 'a4ae5c65-b59e-4558-bff6-d1f744051ca4', 'version': 2, 'outline': [[-101.6884951, 41.5709306], [-101.6886198, 41.5709313], [-101.6886214, 41.5707778], [-101.6884967, 41.5707771], [-101.6884951, 41.5709306]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000337dc04d106c59c090a4ff4014c944403218c858126c59c0a2e1de4614c94440d9147e5f126c59c03424383f0fc94440da797654106c59c022e758390fc94440337dc04d106c59c090a4ff4014c94440",-101.68855825,41.57085420)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.2,5.2,-8.5,8.5,0,EAVE)
    s.roof_gable(-5.2,5.2,-8.5,8.5,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(-1.5,1.5,-10.1,-8.5,0,3.1)  # south vestibule
    s.roof_gable(-1.5,1.5,-10.1,-8.5,3.1,4.15,axis='v',over=0.22)
    # Stage 2: openings/features
    F=((-5.2,-8.5),(5.2,-8.5)); Bk=((5.2,8.5),(-5.2,8.5))
    Lf=((-5.2,8.5),(-5.2,-8.5)); Rt=((5.2,-8.5),(5.2,8.5))
    s.win(((-1.5,-10.1),(1.5,-10.1)),0.5,1.15,0.15,2.55,'door')
    for t in (0.16,0.84): s.win(F,t,0.95,1.15,3.35)
    s.win(F,0.5,0.85,5.35,6.75)  # gable window above vestibule
    for seg in (Lf,Rt):
        for t in (0.18,0.40,0.62,0.84): s.win(seg,t,0.95,1.15,3.45)
    for t in (0.3,0.7): s.win(Bk,t,0.95,1.4,3.4)
    # Stage 3: materials/refinement
    s.box(-0.55,0.55,-6.9,-5.8,7.55,8.55,mat='wall')  # louvered cupola/belfry near front ridge
    for seg in (((-0.55,-6.9),(0.55,-6.9)),((0.55,-5.8),(-0.55,-5.8))):
        s.win(seg,0.5,0.62,7.8,8.35)
    s.pyramid(0,-6.35,0.78,0.78,8.55,9.35,mat='roof')
    s.column(0,-6.35,9.35,9.95,0.035,mat='trim')
    s.band(-5.2,5.2,-8.5,8.5,0,0.45,mat='trim',off=0.06)  # stucco base
    s.steps(((-1.5,-10.1),(1.5,-10.1)),0.5,w=2.0,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 7.9m from nomination form, stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
