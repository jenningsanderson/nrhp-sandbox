#!/usr/bin/env python3
"""Greene, Moses, House (83000169), Warwick, Kent County, RI.
Evidence: ca.1750 Colonial, rectangular 2.5-story gable-roofed timber-frame clapboard/shingle, brick center chimney, stone foundation, late-19th-c. rear ell, five-bay south facade central entrance (veranda removed 1979). Photo ph-1 facing east: SW facade 5 bays, west gable end 2 bays + attic window, centre chimney, white trim on weathered shingle/clapboard.
Match: Chosen ea45bc31 score 33.4 dist 6.6m area 126.6m2, nearest footprint; 11.6x9.3m main block with rear ell notch NE converging with south-facing 5-bay plan. Rejected e26f5e7d (22.7, 17.3m, N-S rectangle NE neighbour, facade would face E/W) and 545e76cd (15.7, 24.3m NW). Assumptive (score <34), identity provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -59 deg.
No procedural generator; explicit dimensions from evidence above. Final model only (stage-5 judge fix folded in; earlier stages in rounds/)."""
import sys
from pathlib import Path
REF="83000169"; NAME="Greene, Moses, House"; GERS="ea45bc31-6b56-49cb-b285-be0a15a6ec92"
ANG=-59; EAVE=6.0; TOTAL=8.8
WALL=[0.62, 0.58, 0.52]; ROOF=[0.3, 0.29, 0.27]; ACCENT=[0.52, 0.27, 0.21]; TEXTURE="clapboard"
ANCHOR=(-71.37045962, 41.71362460)
FOOTPRINTS=[
 {'gersId': 'ea45bc31-6b56-49cb-b285-be0a15a6ec92', 'version': 4, 'outline': [[-71.3705719, 41.7136302], [-71.3704997, 41.7135404], [-71.3704037, 41.7135833], [-71.3704291, 41.7136149], [-71.370385, 41.7136347], [-71.3704187, 41.7136767], [-71.3704779, 41.7136502], [-71.370491, 41.7136664], [-71.3705719, 41.7136302]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000043d43373b7d751c00e38013c58db444061ab5f44b6d751c0f82fb54a55db44405074b8b1b4d751c0633c94b256db4440267f411cb5d751c01bb8a8bb57db4440747b4963b4d751c038e5c06158db4440eb94a2f0b4d751c0673513c259db44400219f0e8b5d751c055e4c6e358db4440971de21fb6d751c08520ac6b59db444043d43373b7d751c00e38013c58db4440",-71.37045962,41.71362460)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    win=lambda *a,**k: s.win(*a,mat="roof",**k)  # dark sash; accent = brick/stone/teal
    # stage-1 massing: main u -5.3..6.3 facade SW v=-7.7, rear ell NE v 1.6..5.9
    s.walls(-5.3,6.3,-7.7,1.6,0,6.0); s.roof_gable(-5.3,6.3,-7.7,1.6,6.0,8.8,axis="u")
    s.walls(-2.6,1.8,1.6,5.2,0,3.6); s.roof_gable(-2.6,1.8,1.6,5.2,3.6,5.6,axis="v")  # lowered rear ell
    for u in (-4.0,-1.7,2.9,5.2):
        win(((-5.3,-7.7),(6.3,-7.7)),(u+5.3)/11.6,0.95,1.0,3.0); win(((-5.3,-7.7),(6.3,-7.7)),(u+5.3)/11.6,0.95,3.8,5.7)
    win(((-5.3,-7.7),(6.3,-7.7)),0.5,0.95,3.8,5.7); win(((-5.3,-7.7),(6.3,-7.7)),0.5,1.15,0.15,2.8,"door")
    for v in (-5.2,-1.4):
        win(((-5.3,1.6),(-5.3,-7.7)),(v+7.7)/9.3,1.0,1.0,3.0); win(((-5.3,1.6),(-5.3,-7.7)),(v+7.7)/9.3,1.0,3.8,5.7)  # west gable 2 bays
        win(((6.3,-7.7),(6.3,1.6)),(v+7.7)/9.3,0.9,1.0,3.0); win(((6.3,-7.7),(6.3,1.6)),(v+7.7)/9.3,0.9,3.8,5.7)
    win(((-5.3,1.6),(-5.3,-7.7)),0.5,0.75,6.4,7.8)
    for u in (-1.6,0.8): win(((-2.6,5.2),(1.8,5.2)),(u+2.6)/4.4,0.9,0.9,2.6)
    s.chimney(0.5,-3.0,7.6,9.9,w=1.1,mat="accent")  # brick centre chimney
    s.steps(((-5.3,-7.7),(6.3,-7.7)),0.5,w=1.8,top=0.4,n=3)
    s.band(-5.3,6.3,-7.7,1.6,5.75,6.02,mat="trim",off=0.09); s.band(-5.3,6.3,-7.7,1.6,0,0.55,mat="roof",off=0.06)  # stone foundation
    for u in (-0.35,1.15): s.box(u,u+0.2,-7.88,-7.68,0.15,3.0,mat="trim")  # door pilasters
    s.box(-0.45,1.45,-7.88,-7.68,3.0,3.3,mat="trim")  # door entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/ridge 8.8m from 2.5 stories + photo; Overture h6.54 ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
