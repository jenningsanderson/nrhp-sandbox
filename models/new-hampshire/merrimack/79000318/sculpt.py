#!/usr/bin/env python3
"""Pierce, Franklin, House (79000318), 52 S. Main St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1852 square masonry house modernised French Second Empire: stucco over brick, patterned slate mansard, dentilled cornice, triple-bracket eaves, pedimented/pilastered dormers, round-headed central double door, square-column flat-roof entrance porch with paired brackets, paired round-headed windows above entry, narrow paired 4/4 windows elsewhere, south bay window, rear (west) ell; east front to Main St. Photo 1 (front) viewed.
MATCH: confident: score 40.0, dist 0.0m, area 280m2; next 378m2 at 10m rejected as neighbouring Second Empire block. Footprint 18.8x15.2m = main block + rear ell merged rectangle; main modelled at front (+u, ENE) with porch inset to footprint edge, ell behind. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -152deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000318"; NAME="Pierce, Franklin, House"; GERS="0f42dc9e-ece9-485e-a3ee-39a2f87bddb5"
ANG=-152; EAVE=7.2; TOTAL=10.4
WALL=[0.72, 0.62, 0.52, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-71.533744, 43.200340499999996)
FOOTPRINTS=[
 {'gersId': '0f42dc9e-ece9-485e-a3ee-39a2f87bddb5', 'version': 2, 'outline': [[-71.533803, 43.200241], [-71.533598, 43.20032], [-71.533685, 43.20044], [-71.53389, 43.200361], [-71.533803, 43.200241]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006ee00ed429e251c0bf28417fa199454081cd397826e251c00b5ef415a4994540695721e527e251c0b6679604a8994540556af6402be251c06a32e36da59945406ee00ed429e251c0bf28417fa1994540",-71.533744,43.200340499999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
# stage1 massing
    s.walls(-2.0,8.2,-7.6,7.6,0,7.2)  # main square block, front +u
    s.roof_hip(-2.0,8.2,-7.6,7.6,7.2,10.4,3.6,over=0.45)  # steep mansard, flat top
    s.walls(-9.4,-2.0,-4.2,4.2,0,5.6)  # rear ell
    s.roof_hip(-9.4,-2.0,-4.2,4.2,5.6,7.4,2.2,over=0.3)
    s.walls(3.0,6.2,7.6,8.15,0,5.8)  # south (SE, +v) bay, slight projection
    # stage2 openings
    F=((8.2,-7.6),(8.2,7.6)); SE=((-2.0,7.6),(8.2,7.6)); NW=((8.2,-7.6),(-2.0,-7.6))
    s.win(F,0.5,1.7,0.7,3.4,'door')
    for dv in (-0.55,0.55): s.win(F,(7.6+dv)/15.2,0.75,4.3,6.6,'arch')  # paired round-headed over entry
    for v in (-4.8,4.8):
        for dv in (-0.5,0.5):
            s.win(F,(7.6+v+dv)/15.2,0.7,1.2,3.6); s.win(F,(7.6+v+dv)/15.2,0.7,4.3,6.5)
    for u in (0.5,3.2,5.9):
        s.win(SE,(u+2)/10.2,0.85,1.2,3.6); s.win(SE,(u+2)/10.2,0.85,4.3,6.5)
        s.win(NW,(8.2-u)/10.2,0.85,1.2,3.6); s.win(NW,(8.2-u)/10.2,0.85,4.3,6.5)
    for v in (-4.8,0,4.8): s.dormer(8.35,v,'E',7.35,w=1.25,h=1.9,depth=1.5)
    for u in (1.0,4.6): s.dormer(u,7.75,'N',7.35,w=1.1,h=1.7,depth=1.4)
    s.win(((-9.4,-4.2),(-9.4,4.2)),0.5,1.0,1.2,3.2,'door')
    # stage3 refinement
    s.band(-2.0,8.2,-7.6,7.6,6.75,7.2,mat='trim',off=0.14)  # dentilled cornice band
    s.brackets(((8.55,-7.4),(8.55,7.4)),6.95,n=12)  # triple-bracket eaves read
    s.box(8.2,9.4,-1.9,1.9,3.85,4.1,mat='trim')  # entrance porch flat roof
    for v in (-1.65,1.65): s.column(9.15,v,0.7,3.85,0.16)
    s.brackets(((9.45,-1.8),(9.45,1.8)),3.85,n=5)
    s.steps(F,0.5,w=2.6,top=0.7,n=4)
    s.band(-2.0,8.2,-7.6,7.6,0,0.7,mat='accent',off=0.07)  # raised base
    s.chimney(-0.5,-3.5,8.6,11.0,w=0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.4m: two tall storeys + mansard storey from Photo 1 proportion; Overture height 4.82m is ML underestimate, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
