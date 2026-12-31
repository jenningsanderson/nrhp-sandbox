#!/usr/bin/env python3
"""Riley, Clara Smith, House (82001654), 734 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. One-and-a-half-story concrete block cast as rusticated stone, rectangular first story, high-pitched hipped roof with attic gable perpendicular to central ridge, originally L porch inset under roof on north and east, part enclosed leaving recessed entry, discrete windows/doors. Photo: hip roof, front attic gable, stone walls.
MATCH: assumptive nearest <=25m with matching road (2nd Ave); identity_held. Neighbour north is Ewing House footprint, south is another house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.6m at -91.1deg, v depth 15.6m, front facade at +v (front E). Modelled main mass u -5.5..5.5, v -7.3..7.3; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Chimney moved onto the rear ridge and rooted from eave height through the roof (was floating detached over the rear hip slope); inset L-porch built out with decks, beams, columns and enclosed front portion around the recessed entry.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001654"; NAME="Riley, Clara Smith, House"; GERS="080b6899-8c6e-4231-b01e-ff8a68604ebf"
ANG=-91.10; EAVE=3.4; TOTAL=6.1; W=11.62; D=15.58
WALL=[0.55, 0.47, 0.4, 1]; ROOF=[0.48, 0.44, 0.4, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="stone"
ANCHOR=(-114.62238085,32.71386640)
U0,U1,V0,V1=-5.46,5.46,-7.32,7.32  # modelled main mass
FOOTPRINTS=[
 {'gersId': '080b6899-8c6e-4231-b01e-ff8a68604ebf', 'version': 4, 'outline': [[-114.6222965, 32.7139176], [-114.6224628, 32.7139203], [-114.6224652, 32.7138152], [-114.6222989, 32.7138125], [-114.6222965, 32.7139176]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000094fab2b4d3a75cc0f804e4a6615b4040803e366ed6a75cc0aa398abd615b40407a394778d6a75cc0a0b1e54b5e5b40408ef5c3bed3a75cc0ee7c3f355e5b404094fab2b4d3a75cc0f804e4a6615b4040",-114.62238085,32.71386640)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,3.4)
    s.roof_hip(U0,U1,V0,V1,3.4,6.1,inset=4.64,over=0.32)
    for t in (0.2,0.8): s.win(((U0,V1),(U1,V1)),t,0.95,0.9,2.7,'rect')
    s.win(((U0,V1),(U1,V1)),0.5,1.1,0.15,2.7,'door')
    for t in (0.3,0.7):
        s.win(((U0,V0),(U0,V1)),t,0.9,0.9,2.7,'rect')
        s.win(((U1,V1),(U1,V0)),t,0.9,0.9,2.7,'rect')
        s.win(((U1,V0),(U0,V0)),t,0.9,0.9,2.7,'rect')
    s.dormer(0,V1-0.4,'N',3.9,w=1.7,h=1.7,depth=2.2)
    # inset L-porch (front + north/-u side) under the hip eave: decks,
    # beams, columns, enclosed portion on the front leg, recessed entry
    s.box(U0,U1,V1-1.5,V1,0,0.25,mat='trim')
    s.box(U0-1.5,U0,V1-6.0,V1,0,0.25,mat='trim')
    s.box(U0,U1,V1-0.28,V1,2.9,3.35,mat='trim')          # front porch beam
    s.box(U0-0.28,U0,V1-6.0,V1,2.9,3.35,mat='trim')      # side porch beam
    for u in (U0+0.3,-1.8,1.8,U1-0.3): s.column(u,V1-0.15,0.25,2.9,0.1)
    for v in (V1-5.7,V1-3.0): s.column(U0-0.15,v,0.25,2.9,0.1)
    s.box(2.2,U1-0.2,V1-0.18,V1,0.25,2.9,mat='wall')     # enclosed porch portion
    s.win(((2.2,V1),(U1-0.2,V1)),0.5,1.0,0.95,2.5,'rect')
    s.chimney(0,-2.0,3.4,6.7,0.65)  # rooted through rear ridge, not floating
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.1m from nomination form, story count and photo proportion; Overture height 5.073122978210449 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
