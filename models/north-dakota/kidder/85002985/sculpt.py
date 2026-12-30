#!/usr/bin/env python3
"""Kidder County Courthouse (1883, ex-hotel), Broadway Ave, Steele. Section 7 +
Photo (from NE, 1984) viewed: two-story brick Italianate, projecting three-story
tower, non-rectangular plan, double brackets, segmentally arched paired
double-hung windows (glass block since 1963, two bricked), mansardic roof
replaced 1913 by multiple hipped roof with two dormers, entrance shifted to
Broadway (south) side, small attached vault west, 1981 brick addition east via
30ft corridor (not modelled), brick piers/corbelling at cornice, front door
transom+sidelights.
Match: certain by name+form: named Kidder County Courthouse footprint 19.8x23.0m N of Broadway; nearer thin commercial footprints S/W rejected, 949m2 E block read as 1981 addition/corridor, not modelled. Chosen cc74cdd0-a4ac-4bfd-893c-97dac9107514 v1 score 31.9 33.1m 398.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: red-brick colour + wall factor, lowered hip roof, taller projecting tower with corner piers/corbelling, true paired segmental-arch windows (2 bricked E), brackets all sides, larger dormers."""
import sys
from pathlib import Path
REF="85002985"; NAME='Kidder County Courthouse'; GERS="cc74cdd0-a4ac-4bfd-893c-97dac9107514"
ANG=0; EAVE=9.6; TOTAL=13.7
WALL=[0.54, 0.29, 0.21, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.62, 0.68, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-99.91484583636363,46.85484731818181)
FOOTPRINTS=[
 {"gersId": "cc74cdd0-a4ac-4bfd-893c-97dac9107514", "version": 1, "outline": [[-99.9148742, 46.8547675], [-99.9147776, 46.8547675], [-99.9147776, 46.8548254], [-99.9147775, 46.8548514], [-99.9147775, 46.8548766], [-99.9147562, 46.8548766], [-99.9147561, 46.8549757], [-99.9150161, 46.8549758], [-99.9150163, 46.8548014], [-99.914901, 46.8548013], [-99.9148741, 46.8548013], [-99.9148742, 46.8547675]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000113d844c8dfa58c083177d05696d474041c758b78bfa58c083177d05696d474041c758b78bfa58c0236530eb6a6d47407767edb68bfa58c04cf84ac56b6d47407767edb68bfa58c0ce8eaf986c6d47400cb4965d8bfa58c0ce8eaf986c6d474042542b5d8bfa58c0f62fffd76f6d47401034b09f8ffa58c08befd5d86f6d4740a5f386a08ffa58c09ac9dc216a6d4740f984ecbc8dfa58c0050a06216a6d474047dd184c8dfa58c0050a06216a6d4740113d844c8dfa58c083177d05696d4740",-99.91484583636363,46.85484731818181)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-13.0,6.8,-5.1,14.2,0,9.6)                  # two-story brick main block
    s.roof_hip(-13.0,6.8,-5.1,14.2,9.6,11.7,5.5,over=0.45)   # 1913 multiple-hip roof, lowered
    s.walls(-2.2,5.2,-8.8,-5.1,0,12.9)                  # projecting three-story S tower
    for _x,_y in ((-2.2,-8.8),(5.2,-8.8),(-2.2,-5.1),(5.2,-5.1)):  # tower corner piers
        s.box(_x-0.42,_x+0.42,_y-0.42,_y+0.42,0,12.9,mat="wall")
    s.roof_hip(-2.2,5.2,-8.8,-5.1,12.9,13.7,1.9,over=0.4)
    s.walls(-15.2,-13.0,2.0,8.0,0,4.2)                  # small attached vault W
    s.roof_shed_u(-15.2,-13.0,2.0,8.0,4.2,4.7,over=0.2)

def identity(s):
    for u in (-10.5,-7.0,-3.5):                         # S paired segmental windows
        for d in (-0.48,0.48):
            s.win(((-13.0,-5.1),(-2.2,-5.1)),(u+d+13.0)/10.8,0.85,1.6,4.2,"arch")
            s.win(((-13.0,-5.1),(-2.2,-5.1)),(u+d+13.0)/10.8,0.85,5.6,8.4,"arch")
    s.win(((-2.2,-8.8),(5.2,-8.8)),0.5,1.9,0.2,3.6,"door")   # Broadway entrance
    for h in (5.4,9.4):
        s.win(((-2.2,-8.8),(5.2,-8.8)),0.5,1.7,h,h+2.4,"arch")
    for v in (-1,3,7,11):                               # E/W paired elevations (2 bricked on E)
        for d in (-0.48,0.48):
            _m="wall" if (v==7 and d>0) or (v==11 and d<0) else "accent"
            s.win(((6.8,14.2),(6.8,-5.1)),(14.2-v-d)/19.3,0.85,1.6,4.2,"arch",mat=_m)
            s.win(((6.8,14.2),(6.8,-5.1)),(14.2-v-d)/19.3,0.85,5.6,8.4,"arch",mat=_m)
            s.win(((-13.0,-5.1),(-13.0,14.2)),(v+d+5.1)/19.3,0.85,5.6,8.4,"arch")
    for u in (-9,-4,1):                                 # N elevation
        s.win(((6.8,14.2),(-13.0,14.2)),(6.8-u)/19.8,1.5,1.6,4.2,"arch")
        s.win(((6.8,14.2),(-13.0,14.2)),(6.8-u)/19.8,1.5,5.6,8.4,"arch")
    s.dormer(-6.0,-3.4,"S",9.9,w=1.8,h=2.0,depth=2.0)   # two roof dormers, enlarged
    s.dormer(2.0,12.5,"N",9.9,w=1.8,h=2.0,depth=2.0)

def finish(s):
    s.band(-13.0,6.8,-5.1,14.2,9.15,9.65,mat="trim",off=0.1)  # corbelled cornice
    s.brackets(((-13.0,-5.35),(6.8,-5.35)),9.15,n=16)        # double brackets S
    s.brackets(((6.95,14.2),(6.95,-5.1)),9.15,n=14)
    s.brackets(((-13.15,-5.1),(-13.15,14.2)),9.15,n=14)      # brackets W/N too
    s.brackets(((6.8,14.35),(-13.0,14.35)),9.15,n=16)
    s.band(-13.0,6.8,-5.1,14.2,4.85,5.15,mat="trim",off=0.08) # corbelled floor band
    s.band(-2.2,5.2,-8.8,-5.1,8.85,9.15,mat="trim",off=0.09)  # tower corbelling
    s.band(-2.2,5.2,-8.8,-5.1,12.4,12.95,mat="trim",off=0.1)
    s.steps(((-2.2,-8.8),(5.2,-8.8)),0.5,w=3.0,top=0.35,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories eave 9.6m, three-story tower 13.4m from 1984 photo; plan 19.8x19.3m + S tower projection.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
