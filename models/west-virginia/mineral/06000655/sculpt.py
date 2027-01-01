#!/usr/bin/env python3
"""Travelers Rest (1 mi. E of Ridgeville on US 50, Burlington).
Evidence: Stone L-shaped Greek Revival tavern: phase 1 two-story stone block (1827) with cellar, end fireplaces, front/rear 2 windows + centre door first, 3 windows second, paired attic gable windows; 1927 ell two stories plus attic, 5 windows front second, 5 side each floor, porticos and 2-story rear porches removed, slate replaced by tin, cornice returns. Photo: long stone front, metal gable roof, 3 chimneys, regular sash, boarded openings right.
MATCH: Dist 0.6 m score 39.4, 327.5 m2 L footprint incl. both phases; accepted.
Frame u at 164 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000655"; NAME='Travelers Rest'; GERS="b5ab58e6-f2dd-452e-9667-aabaabe22335"
ANG=164; EAVE=6.6; TOTAL=9.4
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.55, 0.56, 0.55, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-78.97680795000001, 39.34014461666667)
FOOTPRINTS=[
 {'gersId': 'b5ab58e6-f2dd-452e-9667-aabaabe22335', 'version': 4, 'outline': [[-78.9768295, 39.3401464], [-78.9766608, 39.3401077], [-78.9766282, 39.3401926], [-78.9769043, 39.340256], [-78.9769661, 39.3400948], [-78.9768588, 39.3400702], [-78.9768295, 39.3401464]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002711e15f84be53c013edcfea89ab434041d24c9c81be53c0134f2ca688ab43407cd6901381be53c0adab5d6e8bab434098f49c9985be53c0462234828dab43403e33d29c86be53c014c5f53988ab4340d4b3c5da84be53c00eac996b87ab43402711e15f84be53c013edcfea89ab4340",-78.97680795000001,39.34014461666667)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-13.3,11.5,-9.5,9.1,0,0.7,mat='trim')
    s.walls(-13.3,1.8,-9.5,0.3,0.7,6.6)
    s.roof_gable(-13.3,1.8,-9.5,0.3,6.6,9.4,axis='u',over=0.35)
    s.walls(1.8,11.5,-9.5,9.1,0.7,6.6)
    s.roof_gable(1.8,11.5,-9.5,9.1,6.6,9.4,axis='v',over=0.35)
    W(((-13.3,0.3),(1.8,0.3)),[0.18,0.82],0.95,1.5,3.8); W(((-13.3,0.3),(1.8,0.3)),[0.18,0.5,0.82],0.9,4.5,6.2)
    W(((-13.3,0.3),(1.8,0.3)),[0.5],1.1,0.7,3.5,'door')
    W(((1.8,9.1),(11.5,9.1)),[0.14,0.32,0.5,0.68,0.86],0.9,4.5,6.2); W(((1.8,9.1),(11.5,9.1)),[0.14,0.32,0.68,0.86],0.95,1.5,3.8)
    W(((1.8,9.1),(11.5,9.1)),[0.5],1.3,0.7,3.5,'door')
    W(((11.5,-9.5),(11.5,9.1)),[0.14,0.32,0.5,0.68,0.86],0.95,1.5,3.8); W(((11.5,-9.5),(11.5,9.1)),[0.14,0.32,0.5,0.68,0.86],0.9,4.5,6.2)
    W(((11.5,-9.5),(-13.3,-9.5)),[0.12,0.3,0.5,0.7,0.88],0.95,1.5,3.8); W(((11.5,-9.5),(-13.3,-9.5)),[0.12,0.3,0.5,0.7,0.88],0.9,4.5,6.2)
    s.band(-13.3,1.8,-9.5,0.3,6.3,6.6,mat='trim',off=0.07); s.band(1.8,11.5,-9.5,9.1,6.3,6.6,mat='trim',off=0.07)
    s.chimney(-12.6,-4.6,7.4,10.0,w=1.0); s.chimney(1.2,-4.6,7.4,10.0,w=1.0); s.chimney(6.6,8.4,7.4,10.0,w=1.0); s.chimney(6.6,-8.8,7.4,10.0,w=1.0)
    s.steps(((-13.3,0.3),(1.8,0.3)),0.5,w=1.9,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6 m / total 9.4 m from nomination description + photo proportion; Overture height 5.056570053100586 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
