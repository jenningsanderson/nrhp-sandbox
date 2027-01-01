#!/usr/bin/env python3
"""Ouray City Hall and Walsh Library (75000528), 6th Ave. between 3rd and 4th Sts., Ouray.
Evidence: Stone/brick first story (cut coursed native sandstone + local brick), main floor semicircular arches radiating brick voussoirs; second story Walsh Library/gym wood ornament simulating stone, boxed cornice frieze/brackets, inset balcony under wide pediment on 4 Ionic columns centering front, three pedimented windows; bell/clock tower to rear of pediment, hexagonal open arched bell tower finial/urn, gold cupola, reduced Independence Hall reproduction. Note in file: 2000 fire, upper story rebuilt without Independence Hall facade, abbreviated tower/new clock salvaged bell - model nomination form, flagged.
MATCH: point-in-footprint score90 area1012m2 named Ouray Community Center, 41x26m merged with later community-center mass; model historic block inside footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34.0m at 0deg, v depth 20.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000528"; NAME="Ouray City Hall and Walsh Library"; GERS="80c29fc5-bab2-4496-9a27-e6acea9a95cd"
ANG=0; EAVE=8.2; TOTAL=9.4; W=34.0; D=20.0; CX=0; CY=0
WALL=[0.66, 0.42, 0.32, 1]; ROOF=[0.45, 0.38, 0.28, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-107.67057633333333,38.023037333333335)
FOOTPRINTS=[
 {'gersId': '80c29fc5-bab2-4496-9a27-e6acea9a95cd', 'version': 2, 'outline': [[-107.67079, 38.022892], [-107.670323, 38.022892], [-107.670323, 38.023127], [-107.670616, 38.023127], [-107.670616, 38.023093], [-107.67079, 38.023093], [-107.67079, 38.022892]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f71e2e39eeea5ac086ab0320ee0243406cb07092e6ea5ac086ab0320ee0243406cb07092e6ea5ac0ca5356d3f5024340280b5f5febea5ac0ca5356d3f5024340280b5f5febea5ac01ee21fb6f4024340f71e2e39eeea5ac01ee21fb6f4024340f71e2e39eeea5ac086ab0320ee024340",-107.67057633333333,38.023037333333335)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,8.2)
    s.roof_hip(X0,X1,Y0,Y1,8.2,9.4,6.40,over=0.35)
    # Stage 2: openings/features
    for t in (0.12,0.25,0.38,0.62,0.75,0.88):
        s.win(F,t,1.5,0.8,3.8,'arch'); s.win(F,t,1.2,4.8,7.4,'arch')
    s.win(F,0.5,1.9,0.2,3.8,'door')
    for t in (0.42,0.5,0.58): s.win(F,t,1.1,4.8,7.4,'arch')
    for seg in (Lf,Rt,Bk):
        for t in (0.2,0.4,0.6,0.8):
            s.win(seg,t,1.3,0.8,3.8,'arch'); s.win(seg,t,1.1,4.8,7.4,'arch')
    # Stage 3: materials/refinement
    s.band(X0,X1,Y0,Y1,4.15,4.55,mat='trim',off=0.12)
    s.band(X0,X1,Y0,Y1,7.8,8.2,mat='trim',off=0.12)
    # pediment + balcony + columns front centre
    s.prism([(CX-5,Y1-0.2),(CX+5,Y1-0.2),(CX,Y1-0.2)],8.2,9.4,mat='trim')
    s.box(CX-4.5,CX+4.5,Y1,Y1+1.7,4.3,4.5,mat='trim')
    for u in (CX-4,CX-1.4,CX+1.4,CX+4): s.column(u,Y1+1.5,4.5,7.9,0.16)
    # clock/bell tower behind pediment
    s.walls(CX-1.9,CX+1.9,CY+1.5,CY+5.3,8.2,13.0)
    s.win(((CX-1.9,CY+5.3),(CX+1.9,CY+5.3)),0.5,1.7,10.2,12.4,'disc')
    s.cyl(CX,CY+3.4,1.55,13.0,15.0,mat='trim',seg=6)
    s.cone(CX,CY+3.4,1.9,15.0,17.2,mat='roof',seg=6)
    s.box(CX-0.1,CX+0.1,CY+3.3,CY+3.5,17.2,18.1,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.4m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
