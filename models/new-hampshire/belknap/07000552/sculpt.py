#!/usr/bin/env python3
"""Rowe, Benjamin, House (07000552), 88 Belknap Mountain Rd., Gilford, NH.
Evidence: Section 7 + Photos viewed: c.1835 brick cape facing south, granite foundation, common-bond brick, wood-shingle gable roof close eaves, 4 interior brick chimneys, 5-bay south facade center Greek Revival door with sidelights, 9/6 sash, granite lintels; east gable 2 first-story + door + 2 gable windows, west gable 4 first-story + 3 gable windows with 1-story open hip-roof porch full width on granite base, double posts scroll brackets; 1.5-story clapboard rear ell NW with gable roof, brick stove chimney, west dormer. Photo 1 SW view confirms.
MATCH: Confident: e5de2083 score35.3 dist4.7m area188.9m2, margin over school campuses north (rejected 5619/13542m2 school footprints). L outline = cape + NW ell + west porch.
Frame: u at -8 deg from east, explicit dimensions rooted in Overture footprint
e5de2083-c85d-4128-b71f-a25cb971824f v4 area 188.9 m2 score 35.3 dist 4.7 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="07000552"; NAME="Rowe, Benjamin, House"; GERS="e5de2083-c85d-4128-b71f-a25cb971824f"
ANG=-8; EAVE=3.6; TOTAL=7.4
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="brick"
ANCHOR=(-71.402444233,43.543626383)
FOOTPRINTS=[{'gersId': 'e5de2083-c85d-4128-b71f-a25cb971824f', 'version': 4, 'outline': [[-71.4024438, 43.5436975], [-71.4025169, 43.5437022], [-71.4025436, 43.543555], [-71.4023617, 43.543536], [-71.402346, 43.5436282], [-71.4024534, 43.5436394], [-71.4024438, 43.5436975]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000097dea3a3c1d951c05fb532e197c5454096653ed6c2d951c0b2e19f0898c54540b44d3b46c3d951c0e449d23593c545406eaa494bc0d951c06e19709692c545404aeb6f09c0d951c07817de9b95c545407fcae7cbc1d951c096e8d1f995c5454097dea3a3c1d951c05fb532e197c54540",-71.402444233,43.543626383)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.5,8.0,-9.0,1.3,0,3.6)
    s.roof_gable(-5.5,8.0,-9.0,1.3,3.6,7.4,axis='u',over=0.25)
    s.walls(-6.8,-1.0,1.3,7.8,0,3.1)
    s.roof_gable(-6.8,-1.0,1.3,7.8,3.1,5.9,axis='v',over=0.22)
    s.walls(-6.8,-5.5,-9.0,1.3,0,0.5,mat='accent')
    s.roof_hip(-6.9,-5.4,-9.1,1.4,3.0,3.9,0.6,over=0.15)
    # Openings/features
    for u in (-3.6,-0.9,3.9,6.6): s.win(((-5.5,-9.0),(8.0,-9.0)),(u+5.5)/13.5,0.95,0.9,2.7)
    s.win(((-5.5,-9.0),(8.0,-9.0)),(1.5+5.5)/13.5,1.5,0.2,2.8,'door')
    for v in (-6.5,-3.0,0.0): s.win(((8.0,-9.0),(8.0,1.3)),(v+9.0)/10.3,0.9,0.9,2.7)
    for v in (-6.0,-2.5): s.win(((8.0,-9.0),(8.0,1.3)),(v+9.0)/10.3,0.8,4.3,5.6)
    for v in (-7.0,-4.5,-2.0,0.3): s.win(((-5.5,1.3),(-5.5,-9.0)),(1.3-v)/10.3,0.9,0.9,2.7)
    for v in (-6.0,-3.8,-1.6): s.win(((-5.5,1.3),(-5.5,-9.0)),(1.3-v)/10.3,0.8,4.3,5.6)
    for u in (-5.5,-3.5): s.win(((-6.8,7.8),(-1.0,7.8)),(u+6.8)/5.8,0.85,0.9,2.5)
    s.win(((-1.0,1.3),(-1.0,7.8)),0.55,0.95,0.2,2.4,'door')
    # Materials/refinement
    for u,v in ((-2.5,-6.2),(5.5,-6.2),(-2.5,-1.5),(5.5,-1.5)): s.chimney(u,v,5.6,8.1,w=0.8,mat='wall')
    s.chimney(-3.9,5.5,4.8,6.6,w=0.7,mat='wall')
    s.dormer(-6.8,4.5,'W',3.4,w=1.3,h=1.2,depth=1.2)
    for v in (-8.6,-5.5,-2.4,0.9):
        s.column(-6.55,v,0.5,3.0,0.09); s.column(-6.25,v,0.5,3.0,0.09)
    s.band(-5.5,8.0,-9.0,1.3,0,0.55,mat='accent',off=0.05)
    s.steps(((-5.5,-9.0),(8.0,-9.0)),(1.5+5.5)/13.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.4m from nomination form/photo proportion (Overture height 3.7997994422912598 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
