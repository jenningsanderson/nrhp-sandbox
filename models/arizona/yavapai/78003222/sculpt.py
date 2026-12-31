#!/usr/bin/env python3
"""Day House (78003222), 212 E. Gurley, Prescott.
Evidence: Day House octagon: one-story masonry octagonal plan, square entry extending from south facade, octagonal chimney at roof center, hipped roof except pitched entry segment, Gothic gable tie/eave brackets/tracery, Italianate segmental arches over windows/doors, later frame rear addition. Inventory text + photo viewed.
MATCH: Nearest 313.2m2 at 19m includes octagon+rear addition (12x26.4m); modelled octagon front + rear addition within footprint, identity_held assumptive. GERS 1441e960-31b4-49ea-b3db-bd0506746046 v2 score 21.0 dist 19.0m area 313.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=11m at 0deg, v depth 20m, front facade at +v, modelled rect centre offset (0,-2)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78003222"; NAME='Day House'; GERS="1441e960-31b4-49ea-b3db-bd0506746046"
ANG=0; EAVE=3.8; TOTAL=6.6; W=11; D=20; CU=0; CV=-2
WALL=[0.8, 0.74, 0.62, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-112.46687980,34.54214465)
FOOTPRINTS=[{'gersId': '1441e960-31b4-49ea-b3db-bd0506746046', 'version': 2, 'outline': [[-112.4668157, 34.5422642], [-112.4669452, 34.5422637], [-112.4669439, 34.5420251], [-112.4668144, 34.5420256], [-112.4668157, 34.5422642]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009930f54ee01d5cc05365cee9684541408cc11e6ee21d5cc06ba79ce56845414045e4aa68e21d5cc0390e17146145414052538149e01d5cc022cc4818614541409930f54ee01d5cc05365cee968454140",-112.46687980,34.54214465)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.prism([( -3.8,6.5),(3.8,6.5),(5.5,3.5),(5.5,-3.5),(3.8,-6.5),(-3.8,-6.5),(-5.5,-3.5),(-5.5,3.5)],0,EAVE,mat='wall')
    s.pyramid(0,0,5.68,6.68,EAVE,TOTAL)  # eave overhang trimmed to octagon
    s.walls(-2,2,6.5,9.0,0,3.6); s.roof_gable(-2,2,6.5,9.0,3.6,5.2,axis='v',over=0.18)  # square south entry
    s.walls(-4,4,-12,-6.5,0,3.4,mat='trim'); s.roof_gable(-4,4,-12,-6.5,3.4,5.0,axis='u',over=0.2)  # rear frame addition
    # Stage 2 openings/features on modelled walls
    s.win(((-2,9.0),(2,9.0)),0.5,1.2,0.2,2.9,'arch')
    for seg in (((3.8,6.5),(5.5,3.5)),((-5.5,3.5),(-3.8,6.5)),((5.5,-3.5),(5.5,3.5)),((-5.5,3.5),(-5.5,-3.5)),((5.5,-3.5),(3.8,-6.5)),((-3.8,-6.5),(-5.5,-3.5))): s.win(seg,0.5,1.35,1.0,3.2,'arch')  # segmental-arch rhythm, every octagon face
    for t in (0.3,0.7): s.win(Bk,t,1.0,1.1,2.7)
    # Stage 3 materials/refinement
    s.cyl(0,0,0.68,TOTAL-0.7,TOTAL+1.15,mat='accent',seg=8)  # central octagonal chimney
    s.brackets(((-2,9.0),(2,9.0)),3.5,n=5)
    for seg in (((3.8,6.5),(5.5,3.5)),((-5.5,3.5),(-3.8,6.5)),((5.5,-3.5),(5.5,3.5)),((-5.5,3.5),(-5.5,-3.5))): s.brackets(seg,3.65,n=4)  # Gothic eave brackets, all faces
    s.box(-0.08,0.08,9.0,9.18,0.2,3.4,mat='accent')  # Gothic tracery mullion, entry arch
    s.win(((-2,9.0),(2,9.0)),0.5,0.85,3.55,4.4,'disc')  # tracery roundel in entry gable
    s.steps(((-2,9.0),(2,9.0)),0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
