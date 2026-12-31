#!/usr/bin/env python3
"""Sussex Post Office and Store (Sussex Community Hall), Sussex Rd, Kaycee
(98001377). Evidence: nomination Section 7 + Photos 1,3,5,7 viewed. 1914
one-story wood-frame hall 86x26 ft (26.2x7.9 m), concrete foundation,
original novelty siding, corrugated metal over asphalt-shingle gable roof,
wide overhanging eaves with knee braces/brackets, corner boards, plain
window surrounds; east facade door flanked by paired (now shorter fixed)
double windows, west back door flanked by windows, each long side three
long wood awning ventilation openings (one replaced by double fixed window,
others nailed shut) + sided-over side doors, two shed-roofed NE additions
(WPA/vestibule/storage), stove pipes. Match: top candidate 1807a2e6 exact
name 'Sussex Post Office and Store', 11.6 m, 25.6x9.9 m -- accepted;
footprint wider than 7.9 m hall (NE shed additions merged), modelled as
7.9 m hall on SW edge + NE shed strip. Local u ESE along hall, v NNE.
Origin = footprint vertex-mean. No arguments; writes candidate.gltf beside
itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1807a2e6-11b3-42d9-9025-eee4b114dfe9', 'version': 1, 'outline': [[-106.2952215, 43.6976159], [-106.2955357, 43.6976508], [-106.2955546, 43.6975619], [-106.2952404, 43.697527], [-106.2952215, 43.6976159]]},
]
import math, sys
from pathlib import Path
REF="98001377"; NAME='Sussex Post Office and Store'
GERS="1807a2e6-11b3-42d9-9025-eee4b114dfe9"
ANG=-8.7; EAVE=3.4; TOTAL=5.7
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.55, 0.57, 0.58, 1]
ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-106.29538805, 43.6975889)
WKB="01030000000100000005000000dee4b7e8e4925ac0b6d5517a4bd945403b93910eea925ac09d03159f4cd94540ac4bd75dea925ac0c2b755b549d945404f9dfd37e5925ac0db89929048d94540dee4b7e8e4925ac0b6d5517a4bd94540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # stage 1 massing: 26.2x7.9 m hall on SW edge of footprint + NE sheds
    s.walls(-12.8,12.8,-4.97,2.93,0,3.4)                  # hall
    s.roof_gable(-12.8,12.8,-4.97,2.93,3.4,5.7,axis="u",over=0.55)
    s.walls(-6.0,1.0,2.93,4.97,0,2.5)                     # NE shed addition 1
    s.roof_shed_v(-6.0,1.0,2.93,4.97,3.1,2.55,over=0.2)
    s.walls(3.0,9.5,2.93,4.97,0,2.5)                      # NE shed addition 2 (WPA/vestibule)
    s.roof_shed_v(3.0,9.5,2.93,4.97,3.1,2.55,over=0.2)
    # stage 2 openings: east/west doors + paired windows, long-side awnings
    east=((12.8,-4.97),(12.8,2.93)); west=((-12.8,2.93),(-12.8,-4.97))
    s.win(east,0.5,1.15,0.35,2.6,"door")                  # east front door
    for t in (0.18,0.82): s.win(east,t,2.1,1.35,2.55)     # paired double windows
    s.win(west,0.5,1.05,0.35,2.55,"door")                 # west back door
    for t in (0.18,0.82): s.win(west,t,1.15,1.35,2.55)
    south=((12.8,-4.97),(-12.8,-4.97)); north=((-12.8,2.93),(12.8,2.93))
    for seg in (south,north):
        for t in (0.2,0.5,0.8): s.win(seg,t,2.4,1.75,2.5,mat="trim")  # boarded awning openings
        s.win(seg,0.35,1.9,1.45,2.5)                      # replacement double window
    s.win(((3.0,4.97),(9.5,4.97)),0.5,1.0,0.3,2.3,"door") # vestibule entry
    # stage 3 materials/refinement: knee braces under wide eaves, corner
    # boards, stove pipes, foundation, entry stoop (white siding/metal roof)
    s.brackets(south,3.35,n=14); s.brackets(north,3.35,n=14)
    s.brackets(east,3.9,n=6); s.brackets(west,3.9,n=6)    # gable-end braces
    for u,v in ((-12.8,-4.97),(12.8,-4.97),(-12.8,2.93),(12.8,2.93)):
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,0,3.4,"trim")   # corner boards
    s.band(-12.8,12.8,-4.97,2.93,0,0.4,mat="accent",off=0.06)  # concrete foundation
    for u,v in ((8.5,-2.6),(-3.0,1.2),(-9.5,-2.2)):       # stove pipes
        s.cyl(u,v,0.09,4.6,5.95,mat="accent",seg=8)
    s.steps(east,0.5,w=1.9,top=0.35,n=2)
    s.steps(west,0.5,w=1.7,top=0.35,n=2)

    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights from nomination proportions/photos and Overture height where present; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":3,"status":"pending-judge","heldReason":'pending-judge; exact-named footprint accepted, width includes merged NE sheds, anchor unverified'}))
