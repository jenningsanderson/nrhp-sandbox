#!/usr/bin/env python3
"""Congregational Church of Ada (84000236), E. 2nd Ave. and 1st St., Ada.
Evidence: 1900 Craftsman/Queen Anne shingle-and-cream-brick church on raised basement, second story in steeply gabled roof extending down to first-floor window tops; square crenelated southwest tower with Queen Anne belfry (arched louvered openings in eight sides) and domical roof, paired wooden doors in pointed-arched brick portal with projecting overdoor on paired knee-braces, triple rectangular windows between heavy brick pilaster/buttresses on each side, massive pointed-arched front window in rustic-shingled gable, five hipped dormers plus a shed dormer, polygonal rear apse, tall brick chimney at northeast corner, small brick southeast addition. Nomination photo looking northeast viewed.
MATCH: Score 34.2, dist 5.8m, area 218.7m2; margin only 6.4 over a similar unnamed building to the east (27.8, 12.2m), rejected: published coordinates for the church (47.2982667,-96.5123417) fall on this candidate's centroid and its ML height (6.45m) fits the steep roof/tower better than the neighbour's 4.89m. Identity held flag: margin is small and the ML footprint's southwest notch is interpreted as the tower set at the nave's southwest corner with the front gable bay projecting west on the north side. Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u at 8deg from east, bounds u -8.6..15.6, v -4.5..5.2 (m about anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000236"; NAME="Congregational Church of Ada"; GERS="ae38614a-c8d4-40c0-a24b-423938c85e26"
ANG=8; EAVE=4.2; TOTAL=13.0; U0,U1,V0,V1=-8.6,15.6,-4.5,5.2
WALL=[0.72, 0.62, 0.45, 1]; ROOF=[0.3, 0.24, 0.2, 1]; ACCENT=[0.25, 0.18, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-96.5124331,47.2982612)
FOOTPRINTS=[
 {'gersId': 'ae38614a-c8d4-40c0-a24b-423938c85e26', 'version': 4, 'outline': [[-96.5124926, 47.298251], [-96.512485, 47.2982153], [-96.5122209, 47.2982413], [-96.5122394, 47.2983276], [-96.512556, 47.2982964], [-96.5125452, 47.2982458], [-96.5124926, 47.298251]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004a1cc3adcc2058c0e97fb9162da6474032ace28dcc2058c05b5540eb2ba64740f9742b3ac82058c084e85ac52ca6474040aec387c82058c041bf4a992fa647409757aeb7cd2058c0dc4191932ea6474032ee618acd2058c0ad951aeb2ca647404a1cc3adcc2058c0e97fb9162da64740",-96.5124331,47.2982612)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-4.6,15.6,-4.5,5.2,0,4.2)  # nave
    s.roof_gable(-4.6,15.6,-4.5,5.2,4.2,9.5,axis='u',over=0.35)
    s.walls(-8.6,-4.6,-0.5,5.2,0,4.2)  # west front gable bay (footprint projection)
    s.roof_gable(-8.6,-4.6,-0.5,5.2,4.2,8.2,axis='u',over=0.3,gable='accent')
    s.walls(-4.6,-0.2,-4.5,-0.1,0,9.0)  # southwest tower
    s.cyl(-2.4,-2.3,1.65,9.0,11.1,mat='wall',seg=8)  # octagonal belfry
    s.cone(-2.4,-2.3,1.95,11.1,13.0,seg=8)  # domical roof, approximated
    s.prism([(13.8,-2.2),(15.6,-1.2),(15.6,1.8),(13.8,2.8)],0,3.8,mat='wall',cap='roof')  # rear apse inside footprint
    s.walls(11.5,15.6,-4.5,-2.6,0,3.2)  # southeast addition
    s.roof_shed_v(11.5,15.6,-4.5,-2.6,3.2,3.9)

    WF=((-8.6,5.2),(-8.6,-0.5))
    s.win(WF,0.5,2.0,1.4,6.4,'gothic')  # massive front window
    TF=((-0.2,-4.5),(-4.6,-4.5))
    s.win(TF,0.5,1.7,0.7,3.4,'gothic')
    s.win(TF,0.5,1.5,0.15,2.9,'door')  # paired tower doors
    SF=((15.6,-4.5),(-4.6,-4.5)); NF=((-4.6,5.2),(15.6,5.2))
    for seg in (SF,NF):
        for t in (0.30,0.52,0.74):
            for dt in (-0.035,0,0.035): s.win(seg,t+dt,0.62,1.5,3.9)  # triple windows
    for u in (1.5,6.0,10.5): s.dormer(u,-2.6,'S',5.6,w=1.1,h=1.3,depth=1.2)
    for u in (3.5,8.5): s.dormer(u,3.3,'N',5.6,w=1.1,h=1.3,depth=1.2)

    for i in range(6):  # tower crenellation
        s.box(-4.6+i*0.78,-4.05+i*0.78,-4.62,-4.38,9.0,9.55,mat='wall')
        s.box(-4.6+i*0.78,-4.05+i*0.78,-0.22,0.02,9.0,9.55,mat='wall')
    s.box(-3.6,-1.2,-5.15,-4.45,3.35,3.6,mat='accent')  # projecting overdoor
    s.brackets(((-3.5,-4.9),(-1.3,-4.9)),3.35,n=2)
    for u in (0.2,4.7,9.2,13.2):  # pilaster/buttresses, south and north
        s.box(u-0.35,u+0.35,-4.85,-4.45,0,4.2,mat='wall')
        s.box(u-0.35,u+0.35,5.15,5.55,0,4.2,mat='wall')
    s.chimney(14.6,4.3,6.5,11.0,0.85)  # tall northeast chimney
    s.steps(((-0.2,-4.5),(-4.6,-4.5)),0.5,w=2.2,top=0.7,n=4)
    s.column(-2.4,-2.3,13.0,13.9,0.05,mat='trim')  # belfry finial
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 13.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
