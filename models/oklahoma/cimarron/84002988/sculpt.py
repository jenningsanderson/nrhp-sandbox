#!/usr/bin/env python3
"""Cimarron County Courthouse (84002988), Cimarron Ave., Boise City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1926 three-story red-brick neoclassical courthouse, approx. square in text, lower level patterned brick with concrete water table, four large Ionic columns rising two stories to frieze with stone inset 'Cimarron County Courthouse', third-story windows between columns with small metal-railed balconies, plain cornice and low brick palisade with carved stone escutcheon, front concrete stairs with brick banisters, arched doorway. Photo 1 (view from west) viewed.
MATCH: score 130.0 point-in-footprint, name-sim 1.00, margin 130 over far neighbours; 34.0x17.4m rectangle. Identity certain; long axis modelled as front (south) facade, caption/orientation discrepancy flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.5deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002988"; NAME='Cimarron County Courthouse'; GERS="8691ed8a-b8fc-492e-bcd3-abce296c490c"
ANG=0.5; EAVE=10.8; TOTAL=12.05
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-102.51315497,36.72968468)
FOOTPRINTS=[
 {'gersId': '8691ed8a-b8fc-492e-bcd3-abce296c490c', 'version': 2, 'outline': [[-102.5129656, 36.7297646], [-102.5133462, 36.7297618], [-102.5133444, 36.7296047], [-102.5129637, 36.7296076], [-102.5129656, 36.7297646]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000046feaa6dd4a059c0a76329ed685d4240a82105aadaa059c05f6facd5685d42406c6578a2daa059c003c1d2af635d424040e2b265d4a059c0df7426c8635d424046feaa6dd4a059c0a76329ed685d4240",-102.51315497,36.72968468)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-17,17,-8.7,8.7,0,10.8)
    s.box(-17.2,17.2,-8.9,8.9,10.8,11.15,mat='roof')
    s.band(-17,17,-8.7,8.7,10.35,10.9,mat='trim',off=0.24)  # stage5: legible cornice
    s.band(-17,17,-8.7,8.7,11.15,11.6,mat='wall',off=0.1)  # low brick palisade
    # openings/features
    for t in (0.07,0.18,0.29,0.71,0.82,0.93):
        s.win(((17,-8.7),(-17,-8.7)),t,1.15,1.1,3.0); s.win(((17,-8.7),(-17,-8.7)),t,1.15,4.2,6.6); s.win(((17,-8.7),(-17,-8.7)),t,1.15,7.6,9.9)
        s.win(((-17,8.7),(17,8.7)),t,1.15,1.1,3.0); s.win(((-17,8.7),(17,8.7)),t,1.15,4.2,6.6); s.win(((-17,8.7),(17,8.7)),t,1.15,7.6,9.9)
    for t in (0.42,0.5,0.58):
        s.win(((17,-8.7),(-17,-8.7)),t,1.5,4.2,6.9); s.win(((17,-8.7),(-17,-8.7)),t,1.4,7.6,9.9)
    s.win(((17,-8.7),(-17,-8.7)),0.5,2.0,0.7,3.6,'arch')
    for t in (0.18,0.38,0.62,0.82):  # stage5: regular end bays, all floors (west front no longer blank)
        for h0,h1 in ((1.1,3.0),(4.2,6.6),(7.6,9.9)):
            s.win(((-17,8.7),(-17,-8.7)),t,1.25,h0,h1); s.win(((17,-8.7),(17,8.7)),t,1.25,h0,h1)
    s.win(((-17,8.7),(-17,-8.7)),0.5,1.9,0.7,3.6,'arch')
    for t in (0.35,0.65):  # fill long-wall rhythm between portico and corner bays
        for h0,h1 in ((1.1,3.0),(4.2,6.6),(7.6,9.9)):
            s.win(((17,-8.7),(-17,-8.7)),t,1.25,h0,h1); s.win(((-17,8.7),(17,8.7)),t,1.25,h0,h1)
    # materials/refinement
    s.band(-17,17,-8.7,8.7,3.35,3.65,mat='trim',off=0.1)
    for u in (-6.0,-2.0,2.0,6.0): s.column(u,-10.15,3.65,10.5,0.52)  # stage5: monumental two-storey Ionic portico, proud of facade
    s.box(-7.3,7.3,-10.75,-8.65,10.2,10.95,mat='trim')  # frieze/entablature
    s.box(-5.2,5.2,-10.82,-10.68,10.32,10.82,mat='accent')  # stone name inset, legible
    s.box(-7.3,7.3,-10.6,-8.65,3.3,3.7,mat='trim')  # portico podium/water-table line
    for u in (-4.0,0,4.0):
        s.box(u-1.05,u+1.05,-9.55,-8.65,7.3,7.5,mat='trim'); s.rail(((u-1.05,-9.5),(u+1.05,-9.5)),7.5,8.4,n=7)
    s.box(-0.95,0.95,-9.0,-8.55,11.15,12.05,mat='trim')  # carved escutcheon, enlarged
    s.win(((17,-8.7),(-17,-8.7)),0.5,1.1,11.2,11.95,'disc')
    s.steps(((17,-8.7),(-17,-8.7)),0.5,w=4.2,top=0.75,n=5)
    for u in (-2.35,2.35): s.box(u-0.28,u+0.28,-10.3,-8.7,0.35,1.25,mat='wall')  # brick banisters
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.8m/total 11.7m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
