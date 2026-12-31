#!/usr/bin/env python3
"""Old Governor's Mansion (71000121), 400 block of W. Gurley, Prescott.
Evidence: Old Governor's Mansion: long one-story log house, low gable/shake roof, large stone chimney + later smaller chimney, west late-1800s addition, east entry porch with second-story dormer room above, small regular windows/doors along south rear wall, gun port noted. Photos south/west + east entry viewed; old form text OCR poor.
MATCH: Score 90 point-in-footprint 286.8m2; modelled long log block on footprint axes, identity held for addition/porch placement. GERS d33c6123-31da-4e3b-bcd5-ab3f1b78d162 v2 score 90.0 dist 0.0m area 286.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=18.6m at 90deg, v depth 14.4m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="71000121"; NAME="Old Governor's Mansion"; GERS="d33c6123-31da-4e3b-bcd5-ab3f1b78d162"
ANG=90; EAVE=3.6; TOTAL=6.2; W=18.6; D=14.4; CU=0; CV=0
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.36, 0.28, 0.2, 1]; ACCENT=[0.18, 0.16, 0.14, 1]; TEXTURE="log"
ANCHOR=(-112.47385280,34.54148105)
FOOTPRINTS=[{'gersId': 'd33c6123-31da-4e3b-bcd5-ab3f1b78d162', 'version': 2, 'outline': [[-112.4737739, 34.5413935], [-112.473764, 34.5415618], [-112.4739317, 34.5415686], [-112.4739416, 34.5414003], [-112.4737739, 34.5413935]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b28cc34f521e5cc02c62d8614c4541406b813d26521e5cc0a6e1a5e5514541406902a0e5541e5cc02fc5b01e52454140b10d260f551e5cc0b545e39a4c454140b28cc34f521e5cc02c62d8614c454140",-112.47385280,34.54148105)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL-0.6,axis='u',over=0.6)
    # Stage 2 openings/features on modelled walls
    for t in (0.14,0.34,0.58,0.82): s.win(F,t,1.0,1.2,2.5)
    s.win(F,0.46,1.05,0.15,2.45,'door')
    for t in (0.25,0.55,0.85): s.win(Bk,t,1.0,1.2,2.5)
    s.win(Rt,0.5,1.1,0.15,2.45,'door')
    # Stage 3 materials/refinement
    # east entry porch attached at +u end with dormer room above
    s.box(u1,u1+2.4,-3,3,0,0.35,mat='trim')
    for v in (-2.7,0,2.7): s.column(u1+2.15,v,0.35,2.9,0.11,mat='accent')
    s.roof_shed_u(u1-0.2,u1+2.7,-3.3,3.3,3.5,2.9,over=0.2)
    s.dormer(u1-1.5,0,'E',4.0,w=3.4,h=1.9,depth=2.2)
    s.chimney(-6,0,4.0,7.0,1.1,mat='trim'); s.chimney(5,0,4.0,6.4,0.75,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
