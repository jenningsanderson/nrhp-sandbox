#!/usr/bin/env python3
"""Hall Cabin / Kress Cabin (76000162), Great Smoky Mountains NP.
Evidence: NPS nomination text + photo viewed. 1910 rectangular 24x17ft, 1.5-story,
split hewn-log walls, dovetail corners, board-and-batten gable ends, gable roof with
asbestos shingles, 6ft porch across front on log posts, masonry piers, five windows
(attic 6-light, 4/4 north, 3/3 and 6/6 east), three doors, no chimney. Photo: front
from southwest, raised porch deck, board-batten gable with attic window.
MATCH: sole candidate, OSM name 'Kress / Hall Cabin' (name-sim 0.77), score 29.3
dist 29.9m -- identity held on name+size despite score/dist below usual thresholds;
61.7m2 footprint includes porch. Anchor=footprint vertex-mean.
Frame: u along long front (-81.5deg), v toward rear (NE), porch at -v. No generator."""
import math, sys
from pathlib import Path
REF="76000162"; NAME="Hall Cabin"; GERS="bb0445ef-2a25-4e43-a75c-c6de9834fe3d"
ANG=-81.5; EAVE=2.9; TOTAL=5.0
WALL=[0.36, 0.26, 0.18, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.2, 0.16, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-83.67909238, 35.52038045)
FOOTPRINTS=[{'gersId': 'bb0445ef-2a25-4e43-a75c-c6de9834fe3d', 'version': 1, 'outline': [[-83.679129, 35.5204205], [-83.6791417, 35.5203508], [-83.6790557, 35.5203404], [-83.6790431, 35.5204101], [-83.679129, 35.5204205]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f9307bd976eb54c080d591239dc2414064b6bf0e77eb54c04639e2da9ac2414065ea09a675eb54c0cf64a4839ac24140c4c4307175eb54c0090154cc9cc24140f9307bd976eb54c080d591239dc24140",-83.67909238,35.52038045)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (log cabin block, porch deck/roof)
    s.walls(-3.9,3.9,-1.2,3.9,0.45,EAVE)
    s.roof_gable(-3.9,3.9,-1.2,3.9,EAVE,TOTAL,axis='u',over=0.35)
    s.box(-3.9,3.9,-3.9,-1.2,0.32,0.48,mat='trim')
    s.roof_shed_v(-3.9,3.9,-3.9,-1.2,2.45,2.95,over=0.18)
    # Stage 2: openings/features (documented doors/windows, attic gable lights)
    F=((3.9,-1.2),(-3.9,-1.2)); Bk=((-3.9,3.9),(3.9,3.9))
    E1=((3.9,-1.2),(3.9,3.9)); E2=((-3.9,3.9),(-3.9,-1.2))
    s.win(F,0.35,1.0,0.5,2.45,'door')
    s.win(F,0.12,0.8,1.25,2.35); s.win(F,0.78,0.8,1.25,2.35)
    s.win(Bk,0.30,0.95,0.5,2.45,'door'); s.win(Bk,0.72,0.8,1.25,2.35)
    s.win(E1,0.5,0.65,3.55,4.45); s.win(E2,0.5,0.65,3.55,4.45)
    s.win(E1,0.5,0.8,1.25,2.35)
    # Stage 3: materials/refinement (log porch posts, masonry piers; no chimney per text)
    for u in (-3.65,-1.25,1.25,3.65):
        s.column(u,-3.65,0.48,2.45,0.11,mat='wall')
    for u,v in ((-3.5,-3.5),(0,-3.5),(3.5,-3.5),(-3.5,3.5),(3.5,3.5)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,0.45,mat='accent')
    s.steps(F,0.35,w=1.4,top=0.48,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 5.0m from documented 24x17ft 1.5-story form + NPS photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
