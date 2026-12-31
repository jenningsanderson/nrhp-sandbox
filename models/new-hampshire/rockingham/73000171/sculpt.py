#!/usr/bin/env python3
"""Portsmouth Athenaeum (73000171), 9 Market Sq., Portsmouth.
Evidence: NPS Text Section 7 + Photos viewed. Narrow tall 3-main-story brick (mezzanine rear stair), cornice 43ft=13.1m above sidewalk, 3-bay facade: arched first-story door/windows web-like tracery, marble plinth + 4 wooden Composite pilasters through upper floors, round/oval paterae, graduated windows (3rd shortest, flanking narrower), delicate cornice, curved parapet/balustrade, pitched slate roof 1826 over original flat roof, observatory balustrade, chimneys front/rear in photo, party walls to lower neighbors.
MATCH assumptive identity_held: REJECTED top fcf46616 Market Square Visitor Kiosk 3.7m2 score45.3 (wrong identity/size); rejected f4a78ace 317m2 and de798f1f 199m2 east neighbors (too wide/deep). Chosen 7af756dd score24.8 dist15.2m area122.1m2, narrow 7.4m end-to-street x17.2m deep matching 3-bay narrow tall form and GNIS/exact location 43.07731,-70.75783 inside it.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 35.6deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="73000171"; NAME="Portsmouth Athenaeum"; GERS="7af756dd-cb37-4eb1-a1e5-bde20cef5d39"
ANG=35.6; EAVE=13.1; TOTAL=16.2
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-70.75780136,43.077271780000004)
FOOTPRINTS=[
 {'gersId': '7af756dd-cb37-4eb1-a1e5-bde20cef5d39', 'version': 1, 'outline': [[-70.757896, 43.0773051], [-70.7577766, 43.0771767], [-70.7577024, 43.0772161], [-70.7578048, 43.0773193], [-70.757827, 43.0773417], [-70.757896, 43.0773051]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000003b71395e81b051c031282e22e589454024ab6c697fb051c0b14115ede0894540720635327eb051c0c21c9837e28945401e30b4df7fb051c0c06c4c99e5894540a741d13c80b051c0fb0e3455e68945403b71395e81b051c031282e22e5894540",-70.75780136,43.077271780000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.45,2.95,-9.7,7.5,0,EAVE)
    s.roof_gable(-4.45,2.95,-8.85,7.5,EAVE,TOTAL,axis='v',over=0.25)  # roof set back behind parapet (stage-5)
    F=((-4.45,-9.7),(2.95,-9.7)); Bk=((2.95,7.5),(-4.45,7.5))
    s.win(F,0.18,1.25,1.0,4.6,'arch'); s.win(F,0.82,1.25,1.0,4.6,'arch')
    s.win(F,0.5,1.7,0.3,4.9,'arch')
    for t,w in ((0.18,1.05),(0.5,1.35),(0.82,1.05)):
        s.win(F,t,w,6.2,9.7); s.win(F,t,w*0.92,10.5,12.6)
    for t in (0.3,0.7):
        s.win(Bk,t,0.95,1.2,3.8); s.win(Bk,t,0.95,6.2,9.2); s.win(Bk,t,0.9,10.5,12.5)
    s.band(-4.45,2.95,-9.7,7.5,5.55,5.85,mat='trim',off=0.09)
    s.band(-4.45,2.95,-9.7,7.5,12.65,13.1,mat='trim',off=0.12)
    for u in (-4.15,-1.95,0.45,2.65): s.box(u-0.22,u+0.22,-9.95,-9.7,5.85,12.65,mat='trim')  # pilasters
    for u in (-3.05,-0.75,1.55): s.win(((-4.45,-9.78),(2.95,-9.78)),(u+4.45)/7.4,0.55,4.95,5.45,'disc',mat='trim')
    s.chimney(-2.8,-7.6,13.6,17.0,w=1.25,mat='wall'); s.chimney(1.2,5.2,13.8,17.2,w=1.25,mat='wall')  # brick, not cream
    # curved parapet (stepped arc) + balustrade hiding front gable (stage-5)
    for i in range(7):
        u0=-4.45+i*7.4/7; hh=14.15+0.75*(1-((i-3)/3)**2)
        s.box(u0,u0+7.4/7,-9.92,-9.55,13.05,hh,mat='wall')
    s.rail(((-4.3,-9.82),(2.8,-9.82)),14.55,15.05,n=13)
    s.band(-4.45,2.95,-9.7,7.5,0,0.9,mat='trim',off=0.1)  # marble plinth
    for u in (-3.12,1.62):  # web tracery mullions on arched first-story windows
        s.box(u-0.05,u+0.05,-9.84,-9.72,1.0,4.6,mat='trim'); s.box(u-0.55,u+0.55,-9.84,-9.72,2.75,2.85,mat='trim')
    # observatory deck + railed perimeter on ridge (replaces floating rails)
    s.box(-2.6,1.1,-6.4,3.8,15.25,15.5,mat='trim')
    s.rail(((-2.6,-6.4),(1.1,-6.4)),15.5,16.2,n=9); s.rail(((1.1,3.8),(-2.6,3.8)),15.5,16.2,n=9)
    s.rail(((-2.6,3.8),(-2.6,-6.4)),15.5,16.2,n=13); s.rail(((1.1,-6.4),(1.1,3.8)),15.5,16.2,n=13)
    s.steps(F,0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.1m = nomination cornice 43ft above sidewalk; total 16.2m pitched slate roof/observatory from photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
