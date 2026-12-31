#!/usr/bin/env python3
"""Prescott Public Library (75000365), 125 E. Gurley St., Prescott.
Evidence: Prescott Public Library (Carnegie): rectangular masonry/red-brick building, rusticated stone base, giant pilasters, entablature/cornice, flat roof behind parapet, north entrance with pedimented portico steps and large arched window above, PUBLIC LIBRARY frieze, tall regular windows, east double doors with carved stone pediment. Photos north+corner viewed.
MATCH: Nearest 1467.8m2 footprint is merged with adjacent buildings east; modelled library block at west portion within merged footprint, identity_held merged. Rejected 215.9m2 sliver east as partial/neighbour. GERS 48030527-bab3-46da-a1e4-e6f7a2aa30d9 v1 score 37.9 dist 2.1m area 1467.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=19m at 0deg, v depth 27m, front facade at +v, modelled rect centre offset (-13,-4)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000365"; NAME='Prescott Public Library'; GERS="48030527-bab3-46da-a1e4-e6f7a2aa30d9"
ANG=0; EAVE=8.6; TOTAL=9.6; W=19; D=27; CU=-13; CV=-4
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-112.46836607,34.54124824)
FOOTPRINTS=[{'gersId': '48030527-bab3-46da-a1e4-e6f7a2aa30d9', 'version': 1, 'outline': [[-112.4685742, 34.5413327], [-112.4685815, 34.5410497], [-112.4680702, 34.5410408], [-112.468063, 34.541324], [-112.4683759, 34.5413294], [-112.4684002, 34.5413298], [-112.4684975, 34.5413313], [-112.4685742, 34.5413327]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000f62fa41efd1d5cc0b060d1634a454140ae80423dfd1d5cc05c81d71d41454140dc4eb6dcf41d5cc09de62ed340454140ee5d83bef41d5cc01c45d61a4a454140032fe9def91d5cc081ae22484a454140271cd544fa1d5cc0d4ac7d4b4a4541407f30f0dcfb1d5cc08de612584a454140f62fa41efd1d5cc0b060d1634a454140",-112.46836607,34.54124824)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.box(u0,u1,v0,v1,EAVE,TOTAL,mat='wall')
    # Stage 2 openings/features on modelled walls
    for t in (0.15,0.85): s.win(F,t,2.1,3.35,6.95); s.win(F,t,1.6,0.65,2.45)  # tall regular front windows
    s.win(F,0.5,3.9,3.7,7.75,'arch'); s.win(F,0.5,2.3,0.3,3.05,'door')  # large arched window over entrance
    for t in (0.18,0.42,0.68,0.9): s.win(Rt,t,1.9,3.35,6.95); s.win(Lf,t,1.9,3.35,6.95); s.win(Rt,t,1.5,0.65,2.45); s.win(Lf,t,1.5,0.65,2.45)
    s.win(Rt,0.55,2.2,0.3,3.0,'door')  # east double doors
    s.box(u1,u1+0.5,-6.75,-3.95,3.15,3.55,mat='trim')  # aligned over east doors (Rt t=0.55)  # carved pediment slab over east doors
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.9,3.35,6.95)
    # Stage 3 materials/refinement
    s.band(u0,u1,v0,v1,0,2.9,mat='accent',off=0.10)  # rusticated base tone
    for z in (0.72,1.44,2.16): s.band(u0,u1,v0,v1,z,z+0.12,mat='trim',off=0.16)  # rustication grooves
    s.band(u0,u1,v0,v1,7.85,8.65,mat='trim',off=0.24)  # entablature
    s.box(CU-3.4,CU+3.4,v1+0.18,v1+0.34,7.98,8.52,mat='accent')  # PUBLIC LIBRARY frieze inscription panel (lettering not modelled)
    for u in (-8.2,-4.6,4.6,8.2): s.box(CU+u-0.55,CU+u+0.55,v1,v1+0.5,2.9,7.85,mat='trim')  # giant pilasters, front
    for v in (-10,-3.5,3.5,10): s.box(u0-0.5,u0,CV+v-0.55,CV+v+0.55,2.9,7.85,mat='trim'); s.box(u1,u1+0.5,CV+v-0.55,CV+v+0.55,2.9,7.85,mat='trim')  # side pilasters
    for u in (-2.55,2.55): s.column(CU+u,v1+0.85,2.9,7.85,0.34,mat='trim')  # portico columns flanking arched window
    s.roof_gable(CU-2.9,CU+2.9,v1,v1+1.7,3.3,4.25,axis='v',over=0.15,gable='trim')  # pedimented entry hood/portico
    s.steps(F,0.5,w=3.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
