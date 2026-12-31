#!/usr/bin/env python3
"""Polk County Courthouse (89002238), Courthouse Sq., Osceola.
Evidence: Section 7 + Photos 1-2 viewed (S facade; S+E facades). 1921-22 Beaux Arts County Citadel, 98x68ft, two stories on raised basement, flat roof, entrances projecting on north and south facades (south principal), cream terra cotta + tan-grey brick, immense/colossal fluted terra cotta columns and brick pilasters with Corinthian composite capitals on entry pavilions, American eagles above columns, pronounced projecting cornice with acroteria/rosettes/consoles, rusticated brick basement, terra cotta window outlines/water table/base, three steps to entrances.
MATCH: Score 54.0, dist 11.0m, exact name 'Polk County Courthouse', margin 39.7 over sheriff's office; 31.5x21.1m vs documented 98x68ft (29.9x20.7m) incl. entry projections. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 31.5m at -0.9deg, v depth 21.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002238"; NAME="Polk County Courthouse"; GERS="a5e1161e-2372-41a8-971a-76e862d882f1"
ANG=-0.9; EAVE=11.0; TOTAL=11.8; W=31.5; D=21.1
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-97.54742140,41.18027025)
FOOTPRINTS=[
 {'gersId': 'a5e1161e-2372-41a8-971a-76e862d882f1', 'version': 2, 'outline': [[-97.5472316, 41.1803636], [-97.5476072, 41.180368], [-97.5476112, 41.1801769], [-97.5472356, 41.1801725], [-97.5472316, 41.1803636]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009e55b0d7056358c0c5b189271697444077c311ff0b6358c05a9f724c1697444018bbd80f0c6358c0517f6209109744403e4d77e8056358c0bc9179e40f9744409e55b0d7056358c0c5b1892716974440",-97.54742140,41.18027025)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,-D2),(W2,D2))
Nn=((-W2,D2),(W2,D2)); Ss=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (flat-roof block, N/S entry pavilions)
    s.walls(-W2,W2,-10.2,10.2,0,EAVE)
    s.box(-W2+0.2,W2-0.2,-10.0,10.0,EAVE,TOTAL-0.3,mat='roof')
    s.box(-3.2,3.2,-10.9,-10.1,0,EAVE,mat='wall')
    s.box(-3.2,3.2,10.1,10.9,0,EAVE,mat='wall')
    # Stage 2: openings/features
    Sseg=((W2,-10.2),(-W2,-10.2)); Nseg=((-W2,10.2),(W2,10.2))
    for seg in (Sseg,Nseg):
        for t in (0.07,0.17,0.27,0.73,0.83,0.93):
            s.win(seg,t,1.5,3.4,6.4); s.win(seg,t,1.5,7.2,10.0); s.win(seg,t,1.2,0.8,2.2)
        s.win(seg,0.5,1.9,2.4,5.2,'door'); s.win(seg,0.5,1.7,7.2,10.0)
    for seg in (Lf,Rt):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.5,3.4,6.4); s.win(seg,t,1.5,7.2,10.0); s.win(seg,t,1.2,0.8,2.2)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-10.2,10.2,0,2.5,mat='accent',off=0.10)   # rusticated basement
    s.band(-W2,W2,-10.2,10.2,2.5,2.85,mat='trim',off=0.12)  # terra cotta water table
    s.band(-W2,W2,-10.2,10.2,10.35,11.0,mat='trim',off=0.20)  # projecting cornice
    for u in (-2.3,2.3):
        s.column(u,-11.15,2.5,10.35,0.46,mat='trim')  # colossal south columns
        s.box(u-0.45,u+0.45,-11.5,-10.8,10.35,11.05,mat='trim')  # eagle/capital block
        s.box(u-0.4,u+0.4,10.85,11.25,2.5,10.35,mat='trim')  # north squared pilasters
    s.steps(Sseg,0.5,w=3.4,top=0.75,n=3); s.steps(Nseg,0.5,w=3.4,top=0.75,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.8m from raised-basement+two-story form, consistent with Overture height 11.49m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
