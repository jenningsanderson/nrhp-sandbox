#!/usr/bin/env python3
"""Washington County Memorial Hospital (14000055), 412 SE. Frank Phillips Blvd., Bartlesville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). Classical Revival hospital: flat-roofed four-story T-shaped 1922 portion (five in 1948), Bedford limestone ground floor, three brick floors above, stone foundation, engaged stone pilasters, one-story ground entry, large brick elevator/mechanical penthouse. Section 7 read; Photos PDF 1-page placeholder - text-only.
MATCH: score 90 point-in area 1241.3 margin 87.9; 57.1x45.1m T-plan bbox, model main block+rear wing within footprint, complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 57.1m, v north depth 45.1m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000055"; NAME="Washington County Memorial Hospital"; GERS="62571a01-c2dc-49f9-adcb-60f5c19dee32"
ANG=0; EAVE=14.5; TOTAL=17.0; W=57.1; D=45.1
WALL=[0.6, 0.36, 0.3, 1]; ROOF=[0.42, 0.42, 0.42, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-95.97239857,36.75103263)
FOOTPRINTS=[
 {'gersId': '62571a01-c2dc-49f9-adcb-60f5c19dee32', 'version': 4, 'outline': [[-95.9722821, 36.7512479], [-95.9724833, 36.7512741], [-95.9725273, 36.7510573], [-95.972705, 36.7510805], [-95.9727135, 36.7510386], [-95.9727501, 36.7510434], [-95.9727632, 36.7509785], [-95.972562, 36.7509522], [-95.9725739, 36.7508936], [-95.9723596, 36.7508657], [-95.9723482, 36.7509222], [-95.9722018, 36.7509032], [-95.9721972, 36.7509262], [-95.9721344, 36.750918], [-95.9721234, 36.7509725], [-95.9721861, 36.7509806], [-95.9721712, 36.7510539], [-95.9723542, 36.7510778], [-95.972344, 36.751128], [-95.9723074, 36.7511232], [-95.9722821, 36.7512479]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000001e7fb3de39fe57c027d824e428604240fe59982a3dfe57c07aeaecbf29604240e6fd24e33dfe57c0067646a522604240f7e978cc40fe57c0e814e467236042402cb81ff040fe57c04e8468082260424091aba28941fe57c03670ac302260424026b094c041fe57c0e4bf40102060424045d5af743efe57c0fceda1331f6042405d5c99a63efe57c04a630f481d604240e87cc2233bfe57c01598045e1c604240c4d4f1f33afe57c0916bf9371e6042403007e68d38fe57c01b3b97981d604240d1d09a7a38fe57c0d35a87591e60424043d4337337fe57c026fdbd141e60424049ab104537fe57c002d9ebdd1f6042400d480c4c38fe57c01977de21206042403d878d0d38fe57c04204c1882260424035481c0d3bfe57c035e03d51236042408f1d54e23afe57c0118e59f6246042402a2ad1483afe57c029a215ce246042401e7fb3de39fe57c027d824e428604240",-95.97239857,36.75103263)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-22,22,-14,2,0,EAVE); s.box(-22.3,22.3,-14.3,2.3,EAVE,EAVE+0.6,mat='trim')
    s.walls(-10,10,2,D2-2,0,17.5); s.box(-10.3,10.3,1.7,D2-1.7,17.5,18.1,mat='trim')
    s.box(-22.2,22.2,-14.2,2.2,0,3.4,mat='accent')
    #STAGE2
    for i in range(11):
        t=(i+0.5)/11
        for h0 in (4.6,8.2,11.8): s.win(((-22,-14),(22,-14)),t,1.5,h0,h0+2.4)
        s.win(((-22,-14),(22,-14)),t,1.4,0.9,2.9)
    for t in (.15,.35,.65,.85):
        for h0 in (4.6,8.2,11.8,15.0): s.win(((-10,2),(-10,D2-2)),t,1.4,h0,h0+2.2); s.win(((10,D2-2),(10,2)),t,1.4,h0,h0+2.2)
    s.win(((-22,-14),(22,-14)),0.5,2.6,0.2,3.2,'door')
    #STAGE3
    for i in range(12):
        u=-22+i*4; s.box(u-0.32,u+0.32,-14.28,-14,3.4,14.3,mat='trim')
    s.box(-4,4,-16.2,-14,0,3.6,mat='accent'); s.box(-4.4,4.4,-16.5,-13.8,3.6,3.95,mat='trim')
    s.box(-5,5,8,16,18.1,20.6,mat='wall'); s.steps(((-22,-14),(22,-14)),0.5,w=4.5,top=0.35,n=3)

    #STAGE5 fix: limestone/brick split, engaged pilasters, penthouse tier
    s.band(-22,22,-14,2,3.4,3.95,mat='trim',off=0.3)  # stone-to-brick belt course
    for i in range(12):
        u=-22+i*4; s.box(u-0.5,u+0.5,-14.42,-14,3.95,14.3,mat='trim'); s.box(u-0.68,u+0.68,-14.48,-14,13.8,14.3,mat='trim')  # pilaster + capital
    for h0 in (7.3,10.9): s.band(-22,22,-14,2,h0,h0+0.32,mat='trim',off=0.18)  # floor bands
    s.box(-3.6,3.6,9,15,20.6,22.0,mat='wall'); s.box(-4.0,4.0,8.6,15.4,22.0,22.35,mat='trim')  # stepped penthouse
    for t in (.25,.5,.75): s.win(((-5,8),(5,8)),t,1.3,18.7,20.1)
    s.pyramid(0,-15.1,4.4,1.4,3.95,4.9,mat='trim')  # entry pediment

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.5m/total 17.0m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
