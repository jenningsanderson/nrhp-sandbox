#!/usr/bin/env python3
"""Dudley House (71000051), 14 Front St., Exeter.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
c.1805 Federal clapboard town house, full three stories plus basement/attic, square plan, 2-column portico with fluted pilasters/sidelights/transom, two main brick chimneys, rear L (Civil-War era, kitchen/storage/bedroom) with kitchen chimney and attached former carriage house extending ~65 ft. Photo (1970, looking NE down Front St): Dudley right foreground, 5-bay front, 3 bays on side, dark shutters, low hip roof, two tall chimneys, white fence.
MATCH: confident: top candidate score 64.8, dist 0.2 m, area 223.8 m2, margin over next (35.9). Footprint main block u -13.5..-2.2, v -7.4..6.2 with SE ell/carriage extension to u 10.7, matching text L+carriage extension.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -33deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000051"; NAME="Dudley House"; GERS="b475d204-92ec-4375-a9aa-52466bf6b558"
ANG=-33; EAVE=9.6; TOTAL=11.4
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.18, 0.18, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-70.946578462,42.980471856)
FOOTPRINTS=[
 {'gersId': 'b475d204-92ec-4375-a9aa-52466bf6b558', 'version': 2, 'outline': [[-70.9465654, 42.9805329], [-70.9466745, 42.9805852], [-70.9467207, 42.9805335], [-70.946767, 42.9804819], [-70.9466611, 42.9804312], [-70.9466579, 42.9804348], [-70.9466484, 42.9804303], [-70.9466076, 42.980476], [-70.9465615, 42.9804539], [-70.9465536, 42.9804626], [-70.9465069, 42.9804403], [-70.9465005, 42.9804473], [-70.9464608, 42.9804284], [-70.9464363, 42.9804557], [-70.9464714, 42.9804725], [-70.9464618, 42.9804832], [-70.9465654, 42.9805329]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000009c210b8794bc51c07613211a827d4540425da45096bc51c08778dad0837d45408f3c6b1297bc51c0f390291f827d4540a67b9dd497bc51c0f4684f6e807d45404e39701896bc51c030fd01c57e7d45400140040b96bc51c01eee34e37e7d4540e3b32be395bc51c0f54075bd7e7d454048090b3895bc51c0a741d13c807d4540c689af7694bc51c02ade6d837f7d45404ffa8c5594bc51c0bff968cc7f7d45400e3cad9193bc51c0181758117f7d45407349d57693bc51c0cb79104c7f7d45408bbc51d092bc51c0e90885ad7e7d4540d30f8f6992bc51c0a15687927f7d45405b66c7fc92bc51c04d10751f807d4540737a83d492bc51c083233779807d45409c210b8794bc51c07613211a827d4540",-70.946578462,42.980471856)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13.5,-2.2,-7.4,6.2,0,9.6)  # main 3-story block
    s.roof_hip(-13.5,-2.2,-7.4,6.2,9.6,11.4,3.2,over=0.35)
    s.walls(-2.2,7.3,-0.9,5.0,0,6.4)  # rear L, 2 stories
    s.roof_hip(-2.2,7.3,-0.9,5.0,6.4,7.8,2.4,over=0.3)
    s.walls(7.3,10.7,1.2,4.8,0,4.6)  # attached former carriage house
    s.roof_gable(7.3,10.7,1.2,4.8,4.6,6.0,axis='u',over=0.25)
    F=((-13.5,6.2),(-2.2,6.2)); Bk=((-2.2,-7.4),(-13.5,-7.4)); Lf=((-13.5,-7.4),(-13.5,6.2)); Rt=((-2.2,6.2),(-2.2,-7.4))
    for t in (0.12,0.31,0.69,0.88):
            s.win(F,t,0.95,1.0,3.1); s.win(F,t,0.95,4.2,6.4); s.win(F,t,0.9,7.3,9.1)
    s.win(F,0.5,1.15,0.7,3.2,'door'); s.win(F,0.5,0.95,4.2,6.4); s.win(F,0.5,0.9,7.3,9.1)
    for t in (0.2,0.5,0.8):
            s.win(Lf,t,0.9,1.0,3.0); s.win(Lf,t,0.9,4.2,6.3); s.win(Lf,t,0.85,7.3,9.0)
            s.win(Bk,t,0.9,1.0,3.0); s.win(Bk,t,0.9,4.2,6.3)
    for t in (0.25,0.55,0.85): s.win(((-2.2,5.0),(7.3,5.0)),t,0.85,1.0,2.8); s.win(((-2.2,5.0),(7.3,5.0)),t,0.85,3.9,5.9)
    s.win(((7.3,4.8),(10.7,4.8)),0.5,1.6,0.2,2.6,'door')
    s.band(-13.5,-2.2,-7.4,6.2,0,0.7,mat='accent',off=0.06)
    s.band(-13.5,-2.2,-7.4,6.2,9.25,9.6,mat='trim',off=0.1)
    s.chimney(-10.5,1.5,9.6,12.6,w=1.1,mat='accent'); s.chimney(-5.2,1.5,9.6,12.6,w=1.1,mat='accent'); s.chimney(3.0,2.0,7.0,9.2,w=0.8,mat='accent')
    s.box(-9.3,-6.4,6.2,7.5,3.35,3.55,mat='trim')  # 2-column portico roof
    s.column(-9.0,7.3,0.7,3.35,0.11); s.column(-6.7,7.3,0.7,3.35,0.11)
    s.steps(F,0.5,w=1.8,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 11.4m from three-story form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
