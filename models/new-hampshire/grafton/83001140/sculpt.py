#!/usr/bin/env python3
"""First Free Will Baptist Church and Vestry (83001140), 13--15 N. Main St., Ashland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
L complex: brick church parallel to N Main three bays wide four long, eastern gable facade two entries flanking central louvered window, tall semicircular stained windows four per long side, three-stage wooden tower eastern roof (shingled base, louvred belfry, clock stage, two-stage concave roof finial), brick vestry perpendicular near street and wooden new vestry joining. Photo 1 viewed.
MATCH: Chosen 2e302621 v2 score38.1 dist1.9m area506.7 class church. Rejected neighbouring houses/commercial 17-30m. Identity: confident: score38.1 dist1.9m church-class L complex 507m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 10.0deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="83001140"; NAME='First Free Will Baptist Church and Vestry'; GERS="2e302621-5ac7-4598-ad1d-14fe0cdef975"
ANG=10.0; EAVE=6.2; TOTAL=17.8
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.32, 0.31, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-71.632711175, 43.694922524999996)
FOOTPRINTS=[
 {'gersId': '2e302621-5ac7-4598-ad1d-14fe0cdef975', 'version': 2, 'outline': [[-71.6327602, 43.6948101], [-71.6325312, 43.6947944], [-71.6325049, 43.6949213], [-71.6327236, 43.6949403], [-71.6327114, 43.6950761], [-71.6328372, 43.6950856], [-71.6328738, 43.6948813], [-71.6327471, 43.6948711], [-71.6327602, 43.6948101]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000784da3247fe851c01a379089efd84540c76c24647be851c0d3b8dc05efd84540d303d5f57ae851c09b65602ef3d84540135a208b7ee851c01296c2cdf3d845409cb3f4577ee851c099ddee40f8d845404d6c996780e851c0d4f59f90f8d84540b25f1c0181e851c00d0dd5def1d84540e348b1ed7ee851c0c0b74489f1d84540784da3247fe851c01a379089efd84540",-71.632711175,43.694922524999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-12,6,-1,11,0,6.2); s.roof_gable(-12,6,-1,11,6.2,9.6,axis='u',over=.4)
    s.walls(2.6,6.2,1.4,8.6,8.6,11.4,mat='trim'); s.walls(3.1,5.7,2.1,7.9,11.4,14.0,mat='trim'); s.walls(3.45,5.35,2.7,7.3,14.0,16.0,mat='trim'); s.pyramid(4.4,5.0,1.35,2.6,16.0,17.9)
    s.walls(6,14,-13,-1,0,5.6); s.roof_gable(6,14,-13,-1,5.6,8.6,axis='v',over=.35)
    s.walls(-1,7,-3,2,0,4.6,mat='trim'); s.roof_gable(-1,7,-3,2,4.6,6.6,axis='u',over=.3)
    s.chimney(-11.6,5,5.8,9.2,1.0,mat='wall')

    F=((6,-1),(6,11))
    for v in (2.2,7.8): s.win(F,(v+1)/12,1.25,.35,3.4,'door'); s.win(F,(v+1)/12,1.15,3.75,5.85,'arch')
    s.win(F,.5,1.35,1.0,5.9,'arch')
    for sd in (-1,11):
     seg=((-12,sd),(6,sd))
     for t in (.16,.39,.62,.85): s.win(seg,t,1.25,1.7,5.5,'arch')
    for t in (.25,.5,.75): s.win(((14,-13),(14,-1)),t,1.15,1.5,4.6,'arch'); s.win(((6,-13),(14,-13)),t,1.15,1.5,4.6,'arch')
    s.win(((6.25,2.4),(6.25,7.6)),.5,1.3,12.0,13.6,'arch'); s.win(((5.4,3.2),(5.4,6.8)),.5,1.6,14.45,15.65,'disc')

    s.band(-12,6,-1,11,0,.8,mat='accent',off=.07); s.band(-12,6,-1,11,5.75,6.2,mat='trim',off=.11)
    s.band(2.6,6.2,1.4,8.6,11.15,11.45,mat='trim',off=.1); s.band(3.1,5.7,2.1,7.9,13.75,14.05,mat='trim',off=.1)
    for v in (2.2,7.8): s.box(6.0,6.55,v-1.0,v+1.0,3.5,3.72,mat='trim'); s.steps(F,(v+1)/12,w=1.8,top=.4,n=3)
    s.column(4.4,5.0,17.75,18.35,.06,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 17.8m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
