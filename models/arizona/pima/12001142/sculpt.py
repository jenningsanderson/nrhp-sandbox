#!/usr/bin/env python3
"""Owen Homesite (12001142), 1415 E. Prince Rd., Tucson.
Evidence: Owen adobe house c.1937 single-story four-room stucco adobe square plan, low-pitched roof low parapet rounded corners, west fired-brick shed addition, wood/metal casements concrete sills. Other homesite buildings not modelled. Section 7 read.
MATCH: identity_held: nearest 12.8m score27.2 area282m2 among 4-building homesite; modelled as adobe house, identity of footprint among cluster unconfirmed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 14m at 25.1deg, v depth 10m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12001142"; NAME="Owen Homesite"; GERS="91d14e7c-5d79-4eaf-80fa-00f3edc9c39d"
ANG=25.1; EAVE=3.2; TOTAL=4.1; W=14; D=10
WALL=[0.84, 0.74, 0.6, 1]; ROOF=[0.55, 0.3, 0.22, 1]; ACCENT=[0.12, 0.15, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.95051063,32.27563831)
FOOTPRINTS=[{'gersId': '91d14e7c-5d79-4eaf-80fa-00f3edc9c39d', 'version': 2, 'outline': [[-110.9504084, 32.27571], [-110.95061, 32.2757078], [-110.9506084, 32.275603], [-110.9505668, 32.2756035], [-110.9505662, 32.2755661], [-110.9504062, 32.2755678], [-110.9504084, 32.27571]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000fff5c07dd3bc5bc00f971c774a234040095053cbd6bc5bc04520a8644a23404062539dc4d6bc5bc0f9d687f54623404075aa2116d6bc5bc0e294b9f946234040b66b9d13d6bc5bc071b1fdbf452340409aba8674d3bc5bc0536a40ce45234040fff5c07dd3bc5bc00f971c774a234040",-110.95051063,32.27563831)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # square-plan stucco adobe main + west fired-brick shed (roof mat = brick; main roof pale trim hip)
    s.walls(-3,7,-5,5,0,3.2)
    s.walls(-7,-3,-4,4,0,2.9,mat='roof')
    s.roof_hip(-3,7,-5,5,3.2,4.1,3.2,over=0.35,mat='trim')  # low-pitched roof behind parapet
    s.band(-3,7,-5,5,3.0,3.45,mat='wall',off=0.10)  # low parapet
    s.roof_shed_u(-7,-3,-4,4,3.35,2.85,over=0.25,mat='roof')
    for cu,cv in ((-3,-5),(-3,5),(7,-5),(7,5)):
        s.cyl(cu,cv,0.42,0,3.35,mat='wall',seg=10)  # rounded corners
    # brick coursing lines on shed front/back
    for h in (0.7,1.4,2.1):
        s.box(-7,-3,4.0,4.08,h,h+0.09,mat='trim'); s.box(-7,-3,-4.08,-4.0,h,h+0.09,mat='trim')
    for u in (0.5,3.2,5.8):
        s.win(((-3,5),(7,5)),(u+3)/10,1.1,1.1,2.6); s.win(((7,-5),(-3,-5)),1-(u+3)/10,1.0,1.1,2.6)
        s.box(u-0.75,u+0.75,5.0,5.22,0.92,1.08,mat='trim')  # concrete sills
    s.win(((-3,5),(7,5)),0.32,1.1,0.15,2.5,'door')
    s.win(((-7,4),(-3,4)),0.5,1.0,1.1,2.4); s.win(((-7,-4),(-7,4)),0.5,1.0,1.1,2.4)
    s.band(-3,7,-5,5,0,0.4,mat='trim',off=0.05)
    s.steps(((-3,5),(7,5)),0.32,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 4.2m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
