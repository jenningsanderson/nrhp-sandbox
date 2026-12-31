#!/usr/bin/env python3
"""Frost Place (76000126), S of Franconia off NH 116 on Ridge Rd., Franconia.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
Low white frame house ~51x30ft facing Franconia range, porch length of front, 4 windows+1 door behind porch, projecting ell with attic window, rear wing+dormer added, barn 25x27ft separate (2 contributing buildings; barn not modelled). Photo: white clapboard, steep gable main roof, projecting front gable ell right, full porch on posts, central brick chimney, rear wing left.
MATCH: Chosen top candidate named 'The Frost Place' score 41.9; rejected 6527da6e (6.5m, 82m2, unnamed) as likely barn/outbuilding-scale, not the named house footprint. L-shaped outline fits house+ell+porch.
Frame: u at -35deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="76000126"; NAME='Frost Place'; GERS="b95f6c31-8d40-48ab-9efd-751b6445ba71"
ANG=-35; EAVE=3.4; TOTAL=7.3
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7566222,44.2128870)
FOOTPRINTS=[
 {'gersId': 'b95f6c31-8d40-48ab-9efd-751b6445ba71', 'version': 2, 'outline': [[-71.7564427, 44.2129057], [-71.7565645, 44.2129676], [-71.756638, 44.2128987], [-71.7566969, 44.2129158], [-71.756721, 44.2128919], [-71.7566592, 44.2128757], [-71.7566933, 44.2128479], [-71.7565622, 44.2127925], [-71.7564427, 44.2129057]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001173a48e69f051c0e550757e401b46402234828d6bf051c0c68db685421b46404b3acac16cf051c032eebc43401b4640039fd5b86df051c09de62ed3401b464092ccea1d6ef051c0aa0ab20a401b4640ec8db51a6df051c07acecc823f1b46408c26bca96df051c0dac298993e1b4640f398dc836bf051c0c32adec83c1b46401173a48e69f051c0e550757e401b4640",-71.7566222,44.2128870)
T,_th=uv_transform(ANG)
F=((-6.0,-0.5),(3.0,-0.5)); Ell=((3.0,-6.0),(9.0,-6.0)); Bk=((6.0,7.0),(-6.0,7.0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.0,6.0,-0.5,7.0,0.0,3.4)
    s.roof_gable(-6.0,6.0,-0.5,7.0,3.4,6.4,axis='u',over=0.35)
    s.walls(3.0,9.0,-6.0,-0.5,0.0,3.2)  # stage5: ell abuts main front, lower eave
    s.roof_gable(3.0,9.0,-6.0,-0.5,3.2,5.9,axis='v',over=0.3)
    s.walls(-6.0,-2.5,7.0,9.6,0.0,2.5)  # rear wing abuts, subordinate height
    s.roof_gable(-6.0,-2.5,7.0,9.6,2.5,4.3,axis='v',over=0.25)
    # Stage 5: contributing barn 25x27 ft (7.6x8.2 m), detached schematic
    # offset (separate building; exact siting not in chosen footprint)
    s.walls(-14.5,-6.9,10.5,18.7,0.0,3.6)
    s.roof_gable(-14.5,-6.9,10.5,18.7,3.6,6.6,axis='u',over=0.35)
    s.win(((-14.5,10.5),(-6.9,10.5)),0.5,3.0,0.05,3.1,'door')  # barn doors
    for tt in (0.18,0.82): s.win(((-14.5,10.5),(-6.9,10.5)),tt,0.85,1.2,2.6)
    s.win(((-14.5,10.5),(-6.9,10.5)),0.5,0.8,4.2,5.4)  # loft window
    s.win(((-6.9,10.5),(-6.9,18.7)),0.5,0.85,1.2,2.6)
    for t in (0.14,0.36,0.62,0.86): s.win(F,t,0.9,1.05,2.65)
    s.win(F,0.5,1.0,0.05,2.35,'door')
    s.win(Ell,0.5,0.95,1.05,2.65); s.win(Ell,0.5,0.75,4.0,5.3)
    for t in (0.25,0.6,0.9): s.win(Bk,t,0.9,1.05,2.65)
    s.win(((-6.0,7.0),(-6.0,-0.5)),0.5,0.9,1.05,2.65)
    s.win(((9.0,1.0),(9.0,-6.0)),0.45,0.9,1.05,2.65)
    s.roof_shed_v(-6.2,3.2,-2.7,-0.4,2.8,3.35,over=0.12)  # stage5: sloped porch roof, not slab
    s.box(-6.2,3.2,-2.7,-0.4,0.0,0.22,mat='trim')  # porch deck
    s.rail(((-6.0,-2.55),(-1.2,-2.55)),0.22,1.05,n=8); s.rail(((0.2,-2.55),(3.1,-2.55)),0.22,1.05,n=5)
    for u in (-5.8,-3.4,-1.0,1.4,3.0): s.column(u,-2.45,0.0,2.95,0.08)
    s.chimney(0.5,3.2,5.2,7.3,w=0.75,mat='accent')
    s.dormer(-2.0,6.2,'N',3.9,w=1.3,h=1.3,depth=1.5)
    s.steps(F,0.5,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 7.3m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
