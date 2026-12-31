#!/usr/bin/env python3
"""Dill, Richard E., House (73001077), Off SR 76, Alexandria, Nebraska.
Evidence: NPS nomination Section 7 + Photos PDF read/viewed in cache-ne1-1. 1936 one-story prestressed-concrete channel-plank house, rectangular 38x32 ft interior, entire south facade glass for solar heat, central fireplace, flat/low plank roof. Photo 1 south facade viewed: glass panel groups, door right of centre, plain concrete piers.
MATCH: Chosen 9295b768 score90.0 point-in-footprint dist0 area276.2 bbox21.0x22.8m: footprint is merged L (NW block ~13x12m + SE wing); house modelled in NW block at nomination 38x32ft, SE wing not modelled. footprintProblem expected too-big/merged. Anchor = footprint ring vertex-mean, never NRHP point [-97.38866324199995, 40.24804965100003].
Frame: u east width 11.6m, v north depth 9.8m (angle 0deg).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73001077"; NAME='Dill, Richard E., House'; GERS="9295b768-23bf-4d48-9fd0-d5725d938b4e"
ANG=0; EAVE=3.0; TOTAL=3.18; W=11.6; D=9.8
WALL=[0.78, 0.76, 0.72, 1]; ROOF=[0.55, 0.54, 0.52, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-97.38858400,40.24800475)
FOOTPRINTS=[
 {'gersId': '9295b768-23bf-4d48-9fd0-d5725d938b4e', 'version': 4, 'outline': [[-97.388475, 40.24802], [-97.388561, 40.248018], [-97.388566, 40.248106], [-97.388716, 40.248101], [-97.38871, 40.247993], [-97.38859, 40.247996], [-97.388585, 40.2479], [-97.388469, 40.247904], [-97.388475, 40.24802]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000012143fc6dc5858c080608e1ebf1f444011e0f42ede5858c0e068c70dbf1f44409a95ed43de5858c07ff8f9efc11f4440a5db12b9e05858c06d8d08c6c11f44403468e89fe05858c08751103cbe1f44405e6397a8de5858c0f8c43a55be1f4440d6ad9e93de5858c0d656ec2fbb1f4440a1a014addc5858c017467a51bb1f444012143fc6dc5858c080608e1ebf1f4440",-97.38858400,40.24800475)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)

    # main house in NW block of merged footprint; u -10.3..1.3, v -0.2..9.6 rel anchor
    s.walls(-10.3,1.3,-0.2,9.6,0,EAVE)
    s.box(-10.6,1.6,-0.5,9.9,EAVE,TOTAL,mat='roof')  # thin channel-plank slab
    for _v in (1.2,3.4,5.6,7.8):  # plank seams on the flat roof
        s.box(-10.6,1.6,_v,_v+0.07,TOTAL,TOTAL+0.035,mat='trim')

    S=((1.3,-0.2),(-10.3,-0.2)); N=((-10.3,9.6),(1.3,9.6))
    Wf=((-10.3,-0.2),(-10.3,9.6)); E=((1.3,9.6),(1.3,-0.2))
    # entire south wall of glass between concrete piers (Section 7/Photo 1):
    # two wide glass bays, narrow sidelight, glazed door, wide glass bay east
    for t,w in ((0.853,3.05),(0.560,3.05),(0.349,0.55),(0.091,1.9)):
        s.win(S,t,w,0.35,2.72)
    s.win(S,0.259,1.0,0.1,2.6,'door')
    for t in (0.25,0.55,0.85):
        s.win(N,t,1.1,0.9,2.4)
    s.win(Wf,0.5,1.1,0.9,2.4); s.win(E,0.4,1.1,0.9,2.4); s.win(E,0.75,1.0,0.1,2.4,'door')

    for u in (-10.3,-6.9,-3.5,-0.1,1.3):
        s.box(u-0.18,u+0.18,-0.42,-0.02,0,3.0,mat='trim')  # concrete piers, south
    s.band(-10.3,1.3,-0.2,9.6,2.78,3.0,mat='trim',off=0.06)
    s.box(-5.0,-4.0,4.2,5.2,3.0,4.2,mat='wall')  # central fireplace masonry stack
    s.box(-5.08,-3.92,4.12,5.28,4.2,4.32,mat='trim')  # chimney cap
    s.box(-9.5,0.5,-1.15,-0.2,0,0.14,mat='trim')  # south slab/terrace
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 3.18m from nomination form, story count and photo proportion; no Overture height used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
