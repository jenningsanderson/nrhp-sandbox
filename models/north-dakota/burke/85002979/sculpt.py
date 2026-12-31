#!/usr/bin/env python3
"""Burke County Courthouse (1928, Toltz King Day), Main St, Bowbells. Section 7 +
Photo from NW viewed: Federalist/Adamesque brick, flat inconspicuous roof,
projecting entry bay with segmental arched door hood, sandstone sills, recessed
header brick scoring at entry/base/corners every sixth course, original 6/6 and
9/9 double-hung windows, decorative stone at cornice, main-floor lintel level
and base dividing facade in three, 1979 rear addition (SE, low, modelled plain),
aluminium front doors. Photo: centre bay tall window over entry, three bays
each side, stone banding.
Match: certain: point-in-footprint; rotated plan 31x17.5m + NW entry bay matches photo from NW, Main St front NW. Chosen edfab2be-64b6-4f9e-9345-c9194479face v1 score 90.0 0.0m 557.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; separate judge follows, sculptor does not self-judge)."""
import sys
from pathlib import Path
REF="85002979"; NAME='Burke County Courthouse'; GERS="edfab2be-64b6-4f9e-9345-c9194479face"
ANG=45; EAVE=10.4; TOTAL=11.0
WALL=[0.55, 0.38, 0.3, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.3, 0.34, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-102.2487416,48.800852963636366)
FOOTPRINTS=[
 {"gersId": "edfab2be-64b6-4f9e-9345-c9194479face", "version": 1, "outline": [[-102.2486179, 48.8009648], [-102.2487288, 48.8008908], [-102.2487413, 48.800899], [-102.2487636, 48.8008986], [-102.2487863, 48.8008834], [-102.248809, 48.8008683], [-102.2488093, 48.8008536], [-102.2487968, 48.8008455], [-102.2489135, 48.8007676], [-102.2487433, 48.8006569], [-102.2484478, 48.8008541], [-102.2486179, 48.8009648]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000d06c0d5be98f59c0a49fba0386664840b164332ceb8f59c069d5f89683664840882aa160eb8f59c01633c2db83664840db9b29beeb8f59c0c23467d883664840588c5f1dec8f59c06374e55883664840d47c957cec8f59c099733ada82664840349cd77dec8f59c02371ea5e826648405dd66949ec8f59c00bd3f71a826648401b82e332ee8f59c024d97e8d7f66484058a60469eb8f59c08b68e0ec7b664840d7f09991e68f59c00b2f1c6382664840d06c0d5be98f59c0a49fba0386664840",-102.2487416,48.800852963636366)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-15.5,15.3,-15.2,2.3,0,10.4)                # main block, front NW (+v)
    s.box(-15.7,15.5,-15.4,2.5,10.4,11.0,mat="wall")    # parapet flat roof
    s.box(-14.8,14.6,-14.5,1.6,10.95,11.05,mat="roof")
    s.walls(-3.5,3.6,2.3,4.7,0,10.9)                    # projecting entry bay
    s.box(-3.7,3.8,2.2,4.9,10.9,11.25,mat="trim")
    s.walls(-8.0,8.0,-18.2,-15.2,0,4.4)                 # 1979 rear addition SE
    s.box(-8.2,8.2,-18.4,-15.0,4.4,4.7,mat="wall")

def identity(s):
    s.win(((-3.5,4.7),(3.6,4.7)),0.5,1.9,0.3,3.4,"door")     # entry, arched hood below
    s.win(((-3.5,4.7),(3.6,4.7)),0.5,1.8,4.6,9.6,"arch")     # tall centre window
    for u in (-12.5,-9.0,-5.8,6.0,9.3,12.7):            # front bays, three levels
        for h0,h1 in ((1.0,3.2),(4.4,7.2),(7.9,9.9)):
            s.win(((-15.5,2.3),(15.3,2.3)),(u+15.5)/30.8,1.45,h0,h1)
    for v in (-12,-8,-4,0):                             # NE/SW ends
        for h0,h1 in ((4.4,7.2),(7.9,9.9)):
            s.win(((15.3,2.3),(15.3,-15.2)),(2.3-v)/17.5,1.45,h0,h1)
            s.win(((-15.5,-15.2),(-15.5,2.3)),(v+15.2)/17.5,1.45,h0,h1)
    for u in (-12,-6,0,6,12):                           # rear SE windows
        s.win(((15.3,-15.2),(-15.5,-15.2)),(15.3-u)/30.8,1.45,7.9,9.9)

def finish(s):
    for h in (3.7,7.55,10.05):                          # stone division bands
        s.band(-15.5,15.3,-15.2,2.3,h,h+0.35,mat="trim",off=0.08)
    s.band(-3.5,3.6,2.3,4.7,3.55,4.15,mat="trim",off=0.1)    # arched door hood band
    for u in (-15.2,15.0):                              # scored corner piers
        s.box(u-0.45,u+0.45,2.3,2.65,0,10.4,mat="wall")
    s.steps(((-3.5,4.7),(3.6,4.7)),0.5,w=3.0,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three levels (raised basement+2) eave 10.4m/parapet 11.0m from photo; Overture height absent. Frame u NE, v NW, front +v.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
