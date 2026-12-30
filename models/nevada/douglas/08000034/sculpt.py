#!/usr/bin/env python3
"""Minden Elementary School (1638 Mono Ave., Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1918 Renaissance Revival T-shaped 1-story+basement red-brick elementary, raised 3-4ft, belt course, 8/8 sash, central projecting facade 3 arched openings fanlights, parapet cornice 4 medallions, white trim (description in 08000033 PDF; sheets cross-swapped).
MATCH: score 39.0 at 1.0m, margin 30.3. Chosen GERS 3e2da93e-f241-40ce-ae1e-1f995337a807 v2, 516.5 m2,
dist 1.0 m, score 39.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 1.0m'].
Anchor = footprint ring vertex-mean (-119.7678936375, 38.9537470625), never NRHP point.
Frame u at 153 deg (footprint long axis), front -v. Heights eave 5.4 /
total 6.0 m from text/photos/Overture height 6.943708419799805.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="08000034"; NAME="Minden Elementary School"; GERS="3e2da93e-f241-40ce-ae1e-1f995337a807"
ANG=153; EAVE=5.4; TOTAL=6.0
WALL=[0.66, 0.34, 0.26, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.94, 0.92, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-119.7678936375, 38.9537470625)
FOOTPRINTS=[
 {'gersId': '3e2da93e-f241-40ce-ae1e-1f995337a807', 'version': 2, 'outline': [[-119.7679563, 38.9538984], [-119.768021, 38.953799], [-119.7679748, 38.9537808], [-119.7680429, 38.9536761], [-119.7678804, 38.9536121], [-119.7678125, 38.9537164], [-119.7677631, 38.953697], [-119.7676981, 38.9537967], [-119.7679563, 38.9538984]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000075502e3226f15dc076dabf57197a43400a698d4127f15dc08ffaeb15167a4340bd89c67f26f15dc0bfc63f7d157a4340335b689d27f15dc0093df60e127a4340524fd5f324f15dc0f24817f60f7a4340713d0ad723f15dc055d40561137a4340d664d70723f15dc08ba548be127a4340e32c36f721f15dc030c4a002167a434075502e3226f15dc076dabf57197a4340",-119.7678936375,38.9537470625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: central projecting pavilion at full scale; T wing fenestrated.
    s.box(-11.34,11.18,-11.30,11.58,0,1.05,mat='trim')  # raised 3-4 ft basement
    s.walls(-11.09,10.93,-11.05,11.33,1.05,5.40)
    s.roof_hip(-11.09,10.93,-11.05,11.33,5.40,5.95,7.5,over=0.4)
    s.walls(-4.48,4.32,11.33,20.28,1.05,5.40)  # T stem
    s.roof_hip(-4.48,4.32,11.33,20.28,5.40,5.90,3.0,over=0.4)
    for t in [0.3,0.7]:
        s.win(((-4.48,11.33),(-4.48,20.28)),t,1.15,1.70,4.70,'rect')
        s.win(((4.32,20.28),(4.32,11.33)),t,1.15,1.70,4.70,'rect')
    s.walls(-3.60,3.44,-12.75,-11.05,1.05,5.65)  # central projecting pavilion
    s.box(-3.85,3.69,-13.0,-11.05,5.65,5.95,mat='trim')  # pavilion parapet cap
    for t in [0.22,0.5,0.78]: s.win(((3.44,-12.75),(-3.60,-12.75)),t,1.55,1.05,4.95,'arch')  # 3 arched fanlights
    for t in [0.14,0.86]: s.win(((10.93,-11.05),(-11.09,-11.05)),t,1.25,1.70,4.70,'rect')  # 8/8 sash flanks
    for t in [0.25,0.75]:
        s.win(((-11.09,-11.05),(-11.09,11.33)),t,1.2,1.70,4.70,'rect')
        s.win(((10.93,11.33),(10.93,-11.05)),t,1.2,1.70,4.70,'rect')
        s.win(((10.93,-11.05),(-11.09,-11.05)),t,1.1,0.20,0.85,'rect')  # basement
    s.band(-11.09,10.93,-11.05,11.33,2.95,3.25,mat='trim',off=0.10)  # belt course
    s.band(-11.09,10.93,-11.05,11.33,5.40,6.10,mat='wall',off=0.06)  # parapet
    s.band(-11.09,10.93,-11.05,11.33,6.10,6.28,mat='trim',off=0.10)  # parapet cornice
    for t in [0.16,0.38,0.62,0.84]: s.win(((10.93,-11.20),(-11.09,-11.20)),t,0.62,5.48,6.10,'disc')  # 4 medallions
    s.steps(((3.44,-12.75),(-3.60,-12.75)),0.5,w=3.4,top=1.05,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4/total 6.0 m from Section 7/photos; Overture height 6.943708419799805. Match: score 39.0 at 1.0m, margin 30.3",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
