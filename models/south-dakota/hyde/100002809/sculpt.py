#!/usr/bin/env python3
"""Hyde County Memorial Auditorium (100002809) — NPS Text PDF Section 7 read; Photos PDF not digitized, photos embedded in Text PDF viewed (south facade). 1951 Art Deco/Moderne two-story brick auditorium, front-gable (south) stepped parapet with concrete cap, HYDE COUNTY MEMORIAL AUDITORIUM letters, engaged pilasters with flagstaffs, full-width one-story south lobby with modern shallow metal gable cap (maroon), paired entrances + glass-block windows, one-story E/W wings five bays with glass-block/aluminum windows, exterior brick chimney NE, tar/rubber roof, short parapets. Match: Top candidate accepted: point-in-footprint + polygon-overlap 1.00, score 120.0, 43.6x40.8 m outline with narrower south lobby projection exactly as described; outline merges two-story hall, one-story E/W wings and south lobby, subdivided inside. Held pending judge."""
FOOTPRINTS=[
 {'gersId': '4f6d5def-626f-4f70-88cd-92681988460a', 'version': 4, 'outline': [[-99.4427131, 44.5194507], [-99.4427135, 44.5195072], [-99.4426062, 44.5195075], [-99.4426081, 44.5198192], [-99.4431552, 44.5198175], [-99.4431534, 44.5195077], [-99.4430461, 44.519508], [-99.4430457, 44.5194497], [-99.4427131, 44.5194507]]},
]
import sys
from pathlib import Path
REF="100002809"; NAME="Hyde County Memorial Auditorium"
GERS="4f6d5def-626f-4f70-88cd-92681988460a"
ANG=0; EAVE=8.6; TOTAL=11.6
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.35, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-99.4428801625, 44.5195709375)
WKB="01030000000100000009000000b180536955dc58c031314c5c7d424640daff006b55dc58c0ad0441367f4246407080f4a853dc58c06c43c5387f424640769cecb053dc58c09cea7f6f894246405ac3a0a75cdc58c0ba313d61894246401e0714a05cdc58c095c2723a7f424640b48707de5adc58c05401f73c7f4246408a085adc5adc58c061b5e8537d424640b180536955dc58c031314c5c7d424640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local metres: u=east, v=north about footprint ring vertex-mean anchor.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)

    s.prism([(-15.5,-7.0),(15.5,-7.0),(15.5,27.3),(-15.5,27.3)],0,EAVE,mat="wall")  # two-story hall
    s.roof_gable(-15.5,15.5,-7.0,27.3,EAVE,TOTAL,axis="v",over=0.15)  # front-gable roof, ridge N-S
    for x0,x1 in ((-21.7,-15.5),(15.5,21.7)):  # one-story E/W wings
        s.prism([(x0,-7.0),(x1,-7.0),(x1,27.3),(x0,27.3)],0,4.4,mat="wall")
        s.box(x0,x1,-7.0,27.3,4.4,4.65,"roof")
    s.prism([(-13.2,-13.35),(13.2,-13.35),(13.2,-7.0),(-13.2,-7.0)],0,4.0,mat="wall")  # south lobby
    s.roof_gable(-13.2,13.2,-13.35,-7.0,4.0,5.15,axis="u",over=0.3,mat="accent")  # maroon metal lobby cap
    if stage<2: return s
    S=((13.2,-13.35),(-13.2,-13.35))
    for t in (0.38,0.62): s.win(S,t,1.9,0.15,3.1,"door")  # paired entrances
    s.win(S,0.5,1.6,1.2,2.9)  # glass block between
    for t in (0.16,0.84): s.win(S,t,2.6,1.55,2.55)  # lobby band windows
    for x in (-18.6,18.6): s.win(((x+3.1,-7.0),(x-3.1,-7.0)),0.5,1.05,0.15,3.0,"door")  # wing side entries S
    for side in (-1,1):  # wing five bays + hall glass-block pairs
        x=side*21.7; seg=((x,-7.0),(x,27.3)) if side>0 else ((x,27.3),(x,-7.0))
        for i in range(5): s.win(seg,(i+0.5)/5,2.2,1.25,3.35)
        xh=side*15.5; segh=((xh,-7.0),(xh,27.3)) if side>0 else ((xh,27.3),(xh,-7.0))
        for i in range(5): s.win(segh,(i+0.5)/5,2.0,5.6,7.6)
    N=((15.5,27.3),(-15.5,27.3))
    for t in (0.35,0.65): s.win(N,t,1.4,5.8,7.2)  # rear glass block x2
    s.chimney(16.8,20.0,4.4,10.6,w=1.1,mat="wall")  # NE exterior brick chimney
    if stage<3: return s
    # stepped gable parapet suggestion + pilasters/flagstaffs + sign band, south
    for w,z0,z1 in ((31,8.6,9.5),(22,9.5,10.5),(12,10.5,11.55)):  # filled stepped parapet
        s.box(-w/2,w/2,-7.35,-6.95,z0,z1,"wall"); s.box(-w/2,w/2,-7.42,-6.9,z1,z1+0.17,"trim")  # concrete cap
    s.box(-4.6,4.6,-7.45,-7.3,9.55,10.15,"trim")  # lettering band
    for x in (-7.5,7.5):
        s.box(x-0.55,x+0.55,-7.55,-6.95,4.0,10.3,"wall")  # engaged pilasters
        s.column(x,-7.75,8.6,13.4,r=0.06,mat="trim")  # flagstaffs
    s.band(-13.2,13.2,-13.35,-7.0,2.95,3.3,mat="accent",off=0.06)  # decorative lobby brick band
    s.band(-21.7,21.7,-13.35,27.3,0,0.55,mat="trim",off=0.05)  # concrete base (envelope)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights: Red-brick hall: stepped south gable parapet (eave 8.6, apex 11.6 m), maroon-capped south lobby, one-story side wings, pilasters/flagstaffs, NE chimney. Held pending independent judge.")
if __name__=="__main__":
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":"merged","heldReason":"pending independent judge; Wing/hall split inside merged outline inferred from facade photo; lettering as sign band only; Overture height 4.67 m disregarded as wing height."}))
