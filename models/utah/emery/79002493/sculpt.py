#!/usr/bin/env python3
"""Seeley, Justis Wellington II, House (Center and 100 South Sts., Castle Dale).
Evidence: Seeley House (1889): one-and-a-half-story red brick (adobe faced with brick) T-plan house, three-opening facade south, very plain wood trim/cornice, composition shingle roof (orig. wood), shed-roofed wing at right rear, tall brick chimneys. Exterior unaltered except roof.
MATCH: Nearest footprint 22.3 m but 374 m2 rotated trace, oversize for the house (merged/ML); model at documented house scale centred in trace, identity held. Smaller candidates 31.8-34.8 m rejected as neighbours/outbuildings.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="79002493"; NAME='Seeley, Justis Wellington II, House'; GERS="363236bf-b4f7-41d9-ab59-129ded74cfe7"
ANG=0; EAVE=4.9; TOTAL=8.0
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.34, 0.29, 0.26, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-111.01929955000001, 39.2111044)
FOOTPRINTS=[
 {'gersId': '363236bf-b4f7-41d9-ab59-129ded74cfe7', 'version': 5, 'outline': [[-111.0192583, 39.2112439], [-111.0194714, 39.2111749], [-111.0193954, 39.2110349], [-111.0192674, 39.2110759], [-111.0192444, 39.2110349], [-111.0191604, 39.2110619], [-111.0192583, 39.2112439]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004d2b2a873bc15bc060fd440a0a9b4340458df8043fc15bc0389e74c7079b4340572c34c63dc15bc046e80c31039b4340413855ad3bc15bc0a4bcfb88049b43406528dd4c3bc15bc046e80c31039b434036d88aec39c15bc03ff78a13049b43404d2b2a873bc15bc060fd440a0a9b4340",-111.01929955000001,39.2111044)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-8.2,8.2,-1.2,6.2,0,0.6,mat='trim'); s.box(-3.2,3.7,-6.2,-1.0,0,0.6,mat='trim')  # foundation under T only, not merged-trace slab
    s.walls(-8.0,8.0,-1.0,6.0,0.6,4.9)  # T crossbar, facade south
    s.roof_gable(-8.0,8.0,-1.0,6.0,4.9,8.0,axis='u',over=0.45)
    s.walls(-3.0,3.5,-6.0,-1.0,0.6,4.6); s.roof_gable(-3.0,3.5,-6.0,-1.0,4.6,7.4,axis='v',over=0.4)  # T stem rear
    s.walls(3.5,8.0,-5.0,-1.0,0.6,2.9); s.roof_shed_v(3.5,8.0,-5.0,-1.0,2.9,3.95,over=0.25)  # shed-roofed rear wing, lowered
    W((-8.0,-1.0),(8.0,-1.0),[0.5],1.25,0.6,3.2,'door'); W((-8.0,-1.0),(8.0,-1.0),[0.18,0.82],1.15,1.15,3.3)  # three-opening south facade, enlarged
    W((-8.0,-1.0),(8.0,-1.0),[0.32,0.68],0.95,3.7,4.9)  # upper half-story windows
    W((-8.0,6.0),(8.0,6.0),[0.3,0.7],1.0,1.2,3.2); W((8.0,-1.0),(8.0,6.0),[0.5],1.0,1.2,3.2); W((-8.0,6.0),(-8.0,-1.0),[0.5],1.0,1.2,3.2)
    W((3.5,-5.0),(8.0,-5.0),[0.5],0.95,1.1,2.8)
    s.band(-8.0,8.0,-1.0,6.0,4.62,4.92,mat='trim',off=0.08)  # plain cornice
    s.chimney(-6.5,2.5,6.8,8.6,0.9,mat='wall'); s.chimney(0.2,-3.5,6.4,8.0,0.9,mat='wall'); s.chimney(6.8,2.5,6.8,8.6,0.85,mat='wall')
    for u in (-5.12,0,5.12): s.box(u-0.85,u+0.85,-1.22,-0.98,3.32,3.58,mat='trim')  # plain south lintels
    for u in (-6.5,0.2,6.8): s.box(u-0.62,u+0.62,2.0 if u!=0.2 else -4.0,3.0 if u!=0.2 else -3.0,8.15,8.45,mat='wall')  # chimney caps (tall stacks)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.9/ridge 8.0 m 1.5-story photo proportion; Overture 3.4 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
