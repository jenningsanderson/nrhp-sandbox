#!/usr/bin/env python3
"""Holy Angels Church (83003448), 231 S. Broad St., Globe.
Evidence: Tufa-stone church 96x46 ft, two-story symmetrical massing, square four-story bell tower at southwest corner, gabled sheet-metal (terne) roof, stepped parapet facade/baptistry with curvilinear apex, trio of recessed arch entry doors, quatrefoil stained-glass window in arched stone panel, tall arched side stained-glass windows, basement expressed on sloping site. Photos viewed.
MATCH: Rejected point-in 173.3m2 ancillary; named church 10.4m, area 424.3m2 matches documented 96x46ft=410m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.9m at 111.5deg, v depth 29.4m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003448"; NAME="Holy Angels Church"; GERS="837e4cbe-8d81-4db9-8bb4-8fd82b94a41a"
ANG=111.5; EAVE=8.6; TOTAL=15.3; W=14.9; D=29.4
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.7, 0.68, 0.65, 1]; ACCENT=[0.3, 0.25, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-110.78634112,33.3949837)
FOOTPRINTS=[{'gersId':'837e4cbe-8d81-4db9-8bb4-8fd82b94a41a','version':2,'outline':[[-110.7865458, 33.3949739], [-110.7864862, 33.3948486], [-110.7861925, 33.3949459], [-110.7862401, 33.3950462], [-110.7862851, 33.3950313], [-110.786297, 33.3950563], [-110.7865458, 33.3949739]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000098f331c456b25bc004a337818eb2404057f036ca55b25bc08aef1f668ab2404012f758fa50b25bc03b1856968db240407113ffc151b25bc05db4b6df90b240404175bd7e52b25bc0bc32b96290b2404059fca6b052b25bc0154a703491b2404098f331c456b25bc004a337818eb24040",-110.78634112,33.3949837)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: dominant 4-storey tower, stepped parapet, quatrefoil, trio entries
    s.walls(-W2,W2,-D2,12.4,0,EAVE)
    s.roof_gable(-W2,W2,-D2,12.4,EAVE,TOTAL,axis='v',over=0.32)
    s.band(-W2,W2,-D2,12.4,0,1.15,mat='trim',off=0.08)  # expressed basement
    s.walls(-W2,-3.8,10.9,14.7,0,13.6)  # SW bell tower, four storeys
    s.box(-W2-0.18,-3.62,10.72,14.88,13.6,13.95,mat='trim')
    s.pyramid(-5.62,12.8,2.05,2.05,13.95,15.3,mat='roof')
    Ft=((-W2,14.7),(-3.8,14.7))
    for h0,h1 in ((1.6,3.8),(5.0,7.2),(8.4,10.6),(11.5,13.2)):
        s.win(Ft,0.5,1.05,h0,h1,'arch')
    for h0,h1 in ((5.0,7.2),(11.5,13.2)):
        s.win(((-W2,10.9),(-W2,14.7)),0.5,1.0,h0,h1,'arch')
    # stepped/curvilinear facade parapet tiers beside tower
    s.box(-3.8,7.45,12.15,12.55,EAVE,9.7,mat='wall')
    s.box(-1.6,5.4,12.15,12.55,9.7,10.7,mat='wall')
    s.box(0.4,3.6,12.15,12.55,10.7,11.65,mat='wall')
    s.cone(2.0,12.35,1.15,11.65,12.35,mat='wall',seg=10)  # curvilinear apex read
    s.win(((0.7,12.57),(3.3,12.57)),0.5,1.35,9.75,11.1,'disc',mat='accent')  # quatrefoil
    F=((-3.8,12.4),(7.45,12.4))
    for t in (0.32,0.52,0.72):  # trio of recessed arch entries
        s.win(F,t,1.15,0.12,3.15,'arch')
        s.win(F,t,0.95,0.12,2.6,'door')
    for seg in (((-W2,-D2),(-W2,10.9)),((W2,12.4),(W2,-D2))):
        for t in (0.14,0.32,0.5,0.68,0.86):
            s.win(seg,t,1.1,2.0,7.7,'arch')       # tall single-level side windows
            s.win(seg,t,0.75,0.25,0.95,'rect')    # basement windows
    s.box(1.93,2.07,12.28,12.42,12.2,13.1,mat='trim')
    s.box(1.6,2.4,12.28,12.42,12.72,12.86,mat='trim')  # cross
    s.steps(F,0.52,w=4.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 15.3m after stage-5 fix; nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
