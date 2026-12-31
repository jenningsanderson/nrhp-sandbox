#!/usr/bin/env python3
"""Big Springs Ranger Station (93000519), Along Ryan Rd., Kaibab NF, Big Springs.
Evidence (text+photos): Section 7 + photo viewed: Big Springs Ranger Station historic core 1934: dwelling (A-1N bungalow, low cross-gable asphalt shingles, exposed purlins/rafters wide eaves, open two-bay porch square posts, narrow clapboard, external stone chimney flanked by 6-light casements, 6/1-4/1 sash), office (B-2, cross-gabled two-bay porch, two doors), barn/garage board-and-batten. Photo shows dwelling+office pair.
MATCH: Score 35.9 dist 4.1 m area 76.0 m2; second core building 142.2 m2 at 11.6 m. Modelled as dwelling-type cross-gable bungalow; which core building this footprint is cannot be proven from candidate data. GERS 543df1c6-4ea0-4328-a2bd-2d76e2896f74 v4 score 35.9 dist 4.1m area 76.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -79.56deg (footprint longest edge),
u -5.2..5.2m, v -3.7..3.7m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000519"; NAME="Big Springs Ranger Station"; GERS="543df1c6-4ea0-4328-a2bd-2d76e2896f74"
ANG=-79.56; EAVE=3.1; TOTAL=5.3
WALL=[0.62, 0.58, 0.5, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.35038365,36.60341030)
FOOTPRINTS=[
 {'gersId': '543df1c6-4ea0-4328-a2bd-2d76e2896f74', 'version': 4, 'outline': [[-112.350354, 36.6034625], [-112.3504344, 36.6034507], [-112.3504133, 36.6033581], [-112.3503329, 36.6033699], [-112.350354, 36.6034625]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000075012f336c165cc063ee5a423e4d42402dd967846d165cc0c99f5edf3d4d424057e5e72b6d165cc06ba395d63a4d42409f0dafda6b165cc005f291393b4d424075012f336c165cc063ee5a423e4d4240",-112.35038365,36.60341030)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.2,5.2,-3.7,3.7,0,3.1)
    s.roof_gable(-5.2,5.2,-3.7,3.7,3.1,5.3,axis='u',over=0.75)   # main gable, wide eaves
    s.roof_gable(-2.2,2.2,2.0,5.5,3.0,4.35,axis='v',over=0.45)   # low porch cross-gable (stage-5: shrunk)
    return s
def stage2(s):
    F=((-5.2,3.7),(5.2,3.7)); Bk=((5.2,-3.7),(-5.2,-3.7))
    s.win(F,0.5,1.05,0.2,2.35,'door')
    s.win(F,0.18,1.0,1.05,2.5); s.win(F,0.82,1.0,1.05,2.5)
    for t in (0.25,0.55,0.85): s.win(Bk,t,1.0,1.05,2.5)
    for seg in (((5.2,3.7),(5.2,-3.7)),((-5.2,-3.7),(-5.2,3.7))):
        s.win(seg,0.5,0.95,1.05,2.45); s.win(seg,0.5,0.55,3.7,4.5)
def stage3(s):
    # open two-bay porch attached to modelled front wall
    s.box(-2.4,2.4,3.7,5.5,0,0.32,mat='trim')   # open two-bay porch, no rail (not evidenced)
    for u in (-2.25,0,2.25): s.box(u-0.11,u+0.11,5.24,5.46,0.32,3.0,mat='trim')  # square posts
    s.steps(((-5.2,5.5),(5.2,5.5)),0.5,w=1.7,top=0.32,n=2)
    s.chimney(5.45,0,0,5.9,0.95,mat='accent')    # external stone chimney at gable end
    for t in (0.22,0.78): s.win(((5.2,3.7),(5.2,-3.7)),t,0.6,1.1,2.4)  # casements flanking chimney
    s.brackets(((-5.2,3.7),(5.2,3.7)),3.0,n=10) # exposed rafter ends
    s.brackets(((5.2,-3.7),(-5.2,-3.7)),3.0,n=10)
    s.band(-5.2,5.2,-3.7,3.7,0,0.4,mat='accent',off=0.06)  # foundation

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1/total 5.3 m bungalow form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
