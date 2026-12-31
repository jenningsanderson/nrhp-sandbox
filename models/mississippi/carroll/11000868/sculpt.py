#!/usr/bin/env python3
"""Midway Methodist Church and Cemetery (11000868), Cnty. Rd. 31, Vaiden.
Evidence: Mid-19th c. Greek Revival vernacular 1-story frame church, asbestos shingle siding over weatherboard, standing-seam metal gable roof, sandstone pier foundation raised; primary elevation south gable front with two symmetrically placed plank doors with concrete stoops, louvered vent in gable apex, broad cornice; east/west sides identical with 4 evenly spaced metal-frame windows; rear plain no openings, louvered vent; 18-ft ceiling. Cemetery west and restroom north not modeled. Text+Photos PDF read/viewed.
MATCH: 81711bba score 90.0 point-in-footprint; rectangle 12.3x15.8 m rotated ~8 deg, long axis N-S matching gable-front plan.
Frame: u width 10.3m at -171.6deg, v depth 14.5m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000868"; NAME="Midway Methodist Church and Cemetery"; GERS="81711bba-2efa-4919-a960-8a0c6c1dcde8"
ANG=-171.6; EAVE=4.4; TOTAL=7.0; W=10.3; D=14.5
WALL=[0.78, 0.79, 0.76, 1]; ROOF=[0.7, 0.72, 0.74, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="asbestos-shingle"
ANCHOR=(-89.8582813,33.3045313)
FOOTPRINTS=[
 {'gersId': '81711bba-2efa-4919-a960-8a0c6c1dcde8', 'version': 4, 'outline': [[-89.8582382, 33.3046028], [-89.8583474, 33.3045892], [-89.8583243, 33.3044598], [-89.8582152, 33.3044734], [-89.8582382, 33.3046028]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000634bea5fed7656c090227c39fda64040d3e6ee29ef7656c07f5b66c7fca640402d770bc9ee7656c02df9e989f8a64040873b72ffec7656c03fc0fffbf8a64040634bea5fed7656c090227c39fda64040",-89.8582813,33.3045313)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (south gable front at +v)
    s.walls(-W2,W2,-D2,D2,0.55,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.3)
    # Openings/features
    s.win(F,0.28,1.15,0.6,3.2,'door'); s.win(F,0.72,1.15,0.6,3.2,'door')  # twin plank doors
    for seg in (F,Bk):  # louvered apex vents
        s.win(seg,0.5,0.85,5.2,6.4)
        for hh in (5.45,5.75,6.05): s.box(-0.42,0.42,(D2-0.06 if seg is F else -D2-0.06),(D2+0.06 if seg is F else -D2+0.06),hh,hh+0.09,mat='trim')
    for seg in (Lf,Rt):
        for t in (0.18,0.39,0.61,0.82): s.win(seg,t,1.0,1.6,3.9)  # 4 evenly spaced each side
    # Features/materials (stage-5)
    for u in (-W2+0.6,0,W2-0.6):  # low sandstone piers
        for v in (-D2+0.6,-D2/2,0,D2/2,D2-0.6): s.box(u-0.27,u+0.27,v-0.27,v+0.27,0,0.58,mat='trim')
    s.band(-W2,W2,-D2,D2,4.12,4.4,mat='trim')  # broad cornice
    s.steps(F,0.28,w=1.7,top=0.6,n=3); s.steps(F,0.72,w=1.7,top=0.6,n=3)  # concrete stoops
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
