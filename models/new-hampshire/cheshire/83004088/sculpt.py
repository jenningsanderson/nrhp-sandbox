#!/usr/bin/env python3
"""Wood House (83004088), NH 101 and 137, Dublin.
Evidence read/seen: NPS nomination Text (Section 7/inventory description) + Photos PDF viewed. 1890 2-story frame cottage covered with fish-scale shingles, upper story comprising 2 large interacting dormers extending over covered porch on first floor on north; prominent semi-circular almost Romanesque windows north and east; red painted with green trim; separate 2-story gabled barn (not modelled). Photos 1 and 3 viewed: house left of tall barn, shingled gable end with two upper windows, door and wide lower window, chimney.
MATCH: ASSUMPTIVE identity_held: top candidate 8f3dcf7e 74.6m2 dist17.0m score23.0 southern building = house; REJECTED 2nd c7928a8d 164.3m2 dist36.0m north as the 2-story barn in Photo 1. No name/address in Overture; identity_held flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front/facade as coded.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004088"; NAME="Wood House"; GERS="8f3dcf7e-cb38-421e-a722-71db174989d9"
ANG=0; EAVE=4.3; TOTAL=7.4
WALL=[0.48, 0.16, 0.13, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.32, 0.22, 1]; TEXTURE="shingle"
ANCHOR=(-72.02323435, 42.900328525)
FOOTPRINTS=[{'gersId': '8f3dcf7e-cb38-421e-a722-71db174989d9', 'version': 4, 'outline': [[-72.023292, 42.9003647], [-72.0232903, 42.9002909], [-72.0231767, 42.9002924], [-72.0231784, 42.9003661], [-72.023292, 42.9003647]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008a90ba9d7d0152c0867c86263f734540193499967d0152c0763172bb3c734540de2120ba7b0152c02e6b07c83c734540507e41c17b0152c0aaf644323f7345408a90ba9d7d0152c0867c86263f734540",-72.02323435,42.900328525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: upper story = two large interacting dormers extending over north porch (was gable + small dormers)
    s.walls(-4.7,4.7,-4.2,4.2,0,3.2)  # first story; steep roof above carries dormer story
    s.roof_gable(-4.7,4.7,-4.2,4.2,3.2,7.4,axis='u',over=0.4)
    N=((-4.7,4.2),(4.7,4.2)); E=((4.7,-4.2),(4.7,4.2)); S=((4.7,-4.2),(-4.7,-4.2))
    for t in (0.25,0.75): s.win(N,t,1.1,1.0,2.9)
    s.win(N,0.5,1.1,0.1,2.7,'door')
    s.win(E,0.5,1.4,1.0,3.0,'arch'); s.win(E,0.5,0.9,4.6,5.9)  # semi-circular east window + gable window
    for t in (0.3,0.7): s.win(S,t,1.0,1.0,2.9); s.win(((-4.7,4.2),(-4.7,-4.2)),t,1.0,1.0,2.9)
    s.box(-4.7,4.7,4.2,5.9,2.95,3.18,mat='roof')  # covered north porch roof, dormers extend over it
    for u in (-4.4,-0.15,0.15,4.4): s.column(u,5.7,0,2.95,0.09,mat='accent')
    for u in (-2.35,2.35):  # two large interacting dormers, fronts flush with porch outer edge
        s.walls(u-1.75,u+1.75,3.1,5.9,3.05,5.65,mat='wall')
        s.roof_gable(u-1.75,u+1.75,3.1,5.9,5.65,6.85,axis='v',over=0.15)
        s.win(((u-1.75,5.9),(u+1.75,5.9)),0.5,1.45,3.55,5.45,'arch')  # semi-circular dormer window
        s.box(u-1.85,u+1.85,5.82,5.98,3.05,3.3,mat='accent')  # green trim sill band
    s.band(-4.7,4.7,-4.2,4.2,2.95,3.2,mat='accent',off=0.07)  # green trim band
    s.chimney(-2.8,0,6.4,8.2,w=0.75,mat='roof')
    s.steps(N,0.5,w=1.5,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.4m from nomination description/photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
