#!/usr/bin/env python3
"""Robinson, Leonard, House (82002935), 202 2nd Ave., S., Sauk Rapids.
Evidence read/viewed: NPS nomination Text (Section 7/description) + Photos PDF, cache-mn3.
1873 locally quarried granite (later stuccoed) rectangular two-story house, truncated hip roof, central gable-roofed dormer on front, truncated-hip two-story south wing (stone first level, frame second), two two-story rear additions and attached garage; quoined corners, stone lintels/slipsills, angled bay windows north/west(front)/south, principal entrance offset south on front and secondary wing entrance under simple gable awnings, double-hung windows except small arched dormer window. Photo 1 viewed: light stucco, quoins, front bay, entrance right.
MATCH: Chosen score 90.0 point-in-footprint, dist 0.0 m, area 339.4 m2; margin 76.7 over 13.3. Footprint is stepped merged plan (main+wing+rear additions+garage) on 25.5-degree axes; masses follow its steps, front at -v (west/northwest). Which step is the documented south wing is inferred; flag merged-additions footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 25.5deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002935"; NAME="Robinson, Leonard, House"; GERS="2069f152-2ba3-45f9-b34d-7c9c2a62a617"
ANG=25.5; EAVE=7.0; TOTAL=9.4
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-94.16293364,45.58793391)
FOOTPRINTS=[
 {'gersId': '2069f152-2ba3-45f9-b34d-7c9c2a62a617', 'version': 2, 'outline': [[-94.162989, 45.587802], [-94.162882, 45.587838], [-94.162916, 45.587888], [-94.162837, 45.587915], [-94.162887, 45.587987], [-94.162821, 45.588009], [-94.162884, 45.5881], [-94.163028, 45.588051], [-94.162964, 45.587959], [-94.163073, 45.587922], [-94.162989, 45.587802]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000e5266a696e8a57c0ff428f183dcb4640dac69fa86c8a57c04bac8c463ecb4640b0ff3a376d8a57c0fddafae93fcb46400a65e1eb6b8a57c0f7e978cc40cb4640637c98bd6c8a57c090bc732843cb46408786c5a86b8a57c0786000e143cb4640ab4203b16c8a57c088635ddc46cb46404415fe0c6f8a57c0a7b0524145cb4640399b8e006e8a57c0c631923d42cb46401477bcc96f8a57c0a94c310741cb4640e5266a696e8a57c0ff428f183dcb4640",-94.16293364,45.58793391)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1
    s.walls(-10.2,0.5,-11.3,3.5,0,7.0)  # granite main block
    s.roof_hip(-10.2,0.5,-11.3,3.5,7.0,9.4,3.2,over=0.4)  # truncated hip
    s.walls(-0.9,5.9,-5.2,3.7,0,6.2)  # two-story wing/addition step
    s.roof_hip(-0.9,5.9,-5.2,3.7,6.2,8.2,2.4,over=0.35)
    s.walls(5.8,11.5,3.7,14.9,0,5.6)  # rear additions/garage mass
    s.roof_gable(5.8,11.5,3.7,14.9,5.6,7.8,axis='v',over=0.3)
    # STAGE2
    F=((-10.2,-11.3),(0.5,-11.3))
    for t in (0.16,0.84): s.win(F,t,1.0,1.1,3.1); s.win(F,t,1.0,4.2,6.3)
    s.win(F,0.62,1.15,0.3,2.8,'door')  # principal entrance offset south (photo right)
    for t in (0.2,0.5,0.8):
        s.win(((-10.2,3.5),(-10.2,-11.3)),t,1.0,1.1,3.1); s.win(((-10.2,3.5),(-10.2,-11.3)),t,1.0,4.2,6.3)
        s.win(((0.5,-11.3),(0.5,3.5)),t,1.0,4.2,6.3)
    s.win(((-0.9,-5.2),(5.9,-5.2)),0.5,1.05,0.3,2.7,'door')
    s.win(((-0.9,-5.2),(5.9,-5.2)),0.2,1.0,1.1,3.0); s.win(((-0.9,-5.2),(5.9,-5.2)),0.8,1.0,1.1,3.0)
    # STAGE3
    s.prism([(-6.2,-11.3),(-3.4,-11.3),(-3.9,-12.5),(-5.7,-12.5)],0.5,3.6,mat='wall',cap='roof')  # front angled bay
    s.win(((-5.7,-12.5),(-3.9,-12.5)),0.5,1.3,1.0,3.1)
    s.prism([(-10.2,-4.5),(-10.2,-1.7),(-11.4,-2.2),(-11.4,-4.0)],0.5,3.6,mat='wall',cap='roof')  # side bay
    s.dormer(-4.8,-9.6,'S',6.9,w=1.7,h=1.9,depth=2.2)  # central front dormer (arched window simplified)
    for u,v in ((-10.2,-11.3),(0.5,-11.3),(-10.2,3.5),(0.5,3.5)):  # quoined corners
        for i in range(6): s.box(u-0.32,u+0.32,v-0.32,v+0.32,i*1.15,i*1.15+0.55,mat='trim')
    s.box(-2.6,-0.2,-12.6,-11.2,3.0,3.2,mat='roof')  # entrance gable awning slab
    s.band(-10.2,0.5,-11.3,3.5,6.65,7.0,mat='trim',off=0.1)
    s.steps(F,0.62,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.4m from nomination description + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
