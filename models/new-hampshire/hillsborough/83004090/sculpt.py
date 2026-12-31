#!/usr/bin/env python3
"""Greenfield Meeting House (83004090), Forest Rd., Greenfield.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Two-story white clapboard meeting house 42x68ft, gray slate gable roof, south facade two bays with two-tier six-panel doors, stained-glass windows above, 16/16 gable window; 12x12ft belfry tower inset from south facade, two-stage octagonal belfry 22ft above ridge, copper dome, weathervane, clocks S/E/W of tower base, louvered belfry openings; E/W sides four bays, 16/16 ground windows with black shutters, stained glass above; north circular stained window, rear shed, brick chimney. Photo 1 (S facade+E side) viewed.
MATCH: Chosen da3beadf v3 score115 dist0 area330.1 name match. Rejected 0191e7d6 Greenfield Town Offices 70m. Identity: confident: point-in-footprint, name-sim 1.00 'Greenfield Meeting House', score 115. Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 4.5deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004090"; NAME='Greenfield Meeting House'; GERS="da3beadf-b856-4dde-b5d1-7c19c5a37e4e"
ANG=4.5; EAVE=7.4; TOTAL=17.6; W=14.3; D=23.4
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.15, 0.15, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-71.871896075,42.951073200)
FOOTPRINTS=[
 {'gersId': 'da3beadf-b856-4dde-b5d1-7c19c5a37e4e', 'version': 3, 'outline': [[-71.8718201, 42.9511839], [-71.8719945, 42.9511739], [-71.8719721, 42.9509625], [-71.8717976, 42.9509725], [-71.8718201, 42.9511839]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b55f88e6cbf751c0a97ddf64c0794540aef204c2cef751c086a7fc10c079454090211164cef751c0789ca223b9794540cd2e2988cbf751c09b728577b9794540b55f88e6cbf751c0a97ddf64c0794540",-71.871896075,42.951073200)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.15,7.15,-11.7,11.7,0,7.4)
    s.roof_gable(-7.15,7.15,-11.7,11.7,7.4,11.0,axis='v',over=0.45)
    s.walls(-1.85,1.85,-10.6,-6.9,7.4,12.6)  # square clock/belfry base inset from south facade
    s.cyl(0,-8.75,1.55,12.6,14.4,mat='wall',seg=8)  # lower octagonal belfry stage
    s.cyl(0,-8.75,1.25,14.4,15.9,mat='wall',seg=8)  # upper octagonal stage
    s.cone(0,-8.75,1.55,15.9,17.3,mat='accent',seg=8)  # copper dome (dark in photo)
    s.box(-0.06,0.06,-8.81,-8.69,17.3,18.1,mat='accent')  # weathervane mast (above TOTAL nominal dome)
    s.walls(-2.2,2.2,11.7,13.0,0,2.8)  # north rear shed (inside/near footprint edge)
    s.roof_shed_v(-2.2,2.2,11.7,13.0,3.2,2.7,over=0.15)
    # Openings/features
    F=((-7.15,-11.7),(7.15,-11.7)); Bk=((7.15,11.7),(-7.15,11.7)); Lf=((-7.15,11.7),(-7.15,-11.7)); Rt=((7.15,-11.7),(7.15,11.7))
    for u in (-3.6,3.6):
        s.win(F,(u+7.15)/14.3,1.25,0.15,2.9,'door')
        s.win(F,(u+7.15)/14.3,1.15,3.9,6.7,'rect')  # stained glass
        s.box(u-0.85,u+0.85,-11.95,-11.68,2.95,3.15,mat='trim')  # door entablature
    s.win(F,0.5,0.95,8.2,10.1,'rect')  # gable 16/16
    for seg in (Lf,Rt):
        for t in (0.14,0.38,0.62,0.86):
            s.win(seg,t,1.05,1.15,3.55,'rect'); s.win(seg,t,1.05,4.05,6.75,'rect')
    s.win(Bk,0.5,1.8,4.2,6.0,'disc')  # circular stained window north
    s.win(Bk,0.5,0.95,8.2,10.1,'rect')
    # clocks on tower base S/E/W + louvered belfry openings
    s.win(((-1.85,-10.6),(1.85,-10.6)),0.5,1.35,10.55,11.9,'disc')
    s.win(((1.85,-10.6),(1.85,-6.9)),0.5,1.35,10.55,11.9,'disc')
    s.win(((-1.85,-6.9),(-1.85,-10.6)),0.5,1.35,10.55,11.9,'disc')
    for seg in (((-1.4,-10.15),(1.4,-10.15)),((1.4,-10.15),(1.4,-7.35))):
        s.win(seg,0.5,0.85,13.0,14.15,'arch'); s.win(seg,0.5,0.7,14.65,15.65,'arch')
    # Refinement
    s.band(-7.15,7.15,-11.7,11.7,0,0.55,mat='trim',off=0.07)
    s.band(-7.15,7.15,-11.7,11.7,6.95,7.4,mat='trim',off=0.1)
    s.box(-2.15,2.15,-10.9,-6.6,12.45,12.65,mat='trim')  # tower-base railing deck
    s.box(-1.8,1.8,-10.45,-7.05,14.3,14.48,mat='trim')
    s.chimney(-4.6,11.2,5.0,11.6,w=0.85,mat='accent')  # north exterior brick chimney
    for u in (-3.6,3.6): s.steps(((-7.15,-11.7),(7.15,-11.7)),(u+7.15)/14.3,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 17.6m from nomination stories/dimensions + photo proportion; Overture height 6.588992118835449 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
