#!/usr/bin/env python3
"""Lee Hotel (84000750), 390 Main St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Two-story reinforced-concrete hotel, rectangular plan 115x70ft, flat roof concealed by equidistant stepped parapets with ornamental plaster cartouche, second story projects over first at front on piers, casement windows separated by small rectangular windows at front and by arched openings with iron balconets at north/south facades, belt course across building. Photo: stepped parapets, projecting upper front, arched side windows.
MATCH: identity_held: nearest e7139587 (27.8m2) rejected as wrong/tiny; reassigned to 7874d009 (780m2, 38x26m, h7.2) by 115x70ft=748m2 size convergence, paired with post office taking Gowan footprint north of it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.8m at 96.3deg, v depth 36.5m, front facade at +v (front W). Modelled main mass u -15.6..5.4, v -20.4..13.9; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Front moved to the long wall (115 ft side): projecting second story on piers, stepped parapets, casement/small-window rhythm and door now span the long front; arched openings on the north/south short ends. Axes no longer swapped.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000750"; NAME="Lee Hotel"; GERS="7874d009-b5a2-4f0d-9a2a-437497af28c1"
ANG=96.29; EAVE=7.0; TOTAL=7.9; W=21.84; D=36.50
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.55, 0.5, 0.45, 1]; ACCENT=[0.38, 0.32, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-114.61807728,32.72119811)
U0,U1,V0,V1=-15.59,5.38,-20.37,13.94  # modelled main mass
FOOTPRINTS=[
 {'gersId': '7874d009-b5a2-4f0d-9a2a-437497af28c1', 'version': 2, 'outline': [[-114.6182405, 32.7212349], [-114.6182181, 32.7210391], [-114.6178316, 32.7210752], [-114.6178561, 32.7212704], [-114.6180725, 32.7212515], [-114.6180716, 32.7212406], [-114.6181636, 32.7212323], [-114.6181642, 32.7212409], [-114.6182405, 32.7212349]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000003249a4091a75cc0ee1dda6c515c4040e652a6e290a75cc092d15c024b5c4040dd1b8d8d8aa75cc074fa30314c5c404095c84ff48aa75cc053c9a596525c4040a583f57f8ea75cc071581af8515c404087252f7c8ea75cc012c6aa9c515c4040f8640ffe8fa75cc0d0a80a57515c4040b6a3930090a75cc0d0042f9f515c404003249a4091a75cc0ee1dda6c515c4040",-114.61807728,32.72119811)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,7.0)  # 70 ft (u) x 115 ft (v); front = long -u wall
    s.box(U0,U1,V0,V1,6.88,7.0,mat='roof')
    s.band(U0,U1,V0,V1,7.0,7.9,mat='wall',off=0.04)
    for t in (0.12,0.3,0.7,0.88):  # casements on long front wall
        s.win(((U0,V0),(U0,V1)),t,1.5,0.7,2.9,'rect')
        s.win(((U0-0.85,V0),(U0-0.85,V1)),t,1.5,4.0,6.3,'rect')  # on projecting upper front wall
    for t in (0.21,0.5,0.79):  # small rectangular windows between casements
        s.win(((U0-0.85,V0),(U0-0.85,V1)),t,0.65,4.6,5.7,'rect')
    s.win(((U0,V0),(U0,V1)),0.5,1.7,0.15,3.1,'door')
    for t in (0.25,0.5,0.75):  # arched openings, north/south short ends
        s.win(((U0,V1),(U1,V1)),t,1.1,4.0,6.2,'arch')
        s.win(((U1,V0),(U0,V0)),t,1.1,4.0,6.2,'arch')
        s.win(((U1,V1),(U1,V0)),t,1.1,4.0,6.2,'arch')
    for i in range(6): s.box(U0-0.85,U0,V0+0.4+(V1-V0-0.8)*i/6,V0+0.4+(V1-V0-0.8)*(i+1)/6,3.45,7.0,mat='wall')  # 2nd story projecting on piers, long front
    for t in (0.08,0.36,0.64,0.92):
        v=V0+(V1-V0)*t; s.box(U0-0.85,U0-0.25,v-0.3,v+0.3,0,3.45,mat='trim')
    s.band(U0,U1,V0,V1,3.35,3.65,mat='trim',off=0.09)  # belt course
    for t in (0.15,0.38,0.62,0.85):  # stepped parapets spanning the long front
        v=V0+(V1-V0)*t; s.box(U0-0.95,U0-0.15,v-1.1,v+1.1,7.55,8.35,mat='trim')
    s.win(((U0-0.85,V0),(U0-0.85,V1)),0.5,0.9,7.7,8.25,'disc')  # cartouche
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.9m from nomination form, story count and photo proportion; Overture height 7.226802825927734 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
