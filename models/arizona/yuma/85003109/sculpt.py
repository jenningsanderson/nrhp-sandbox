#!/usr/bin/env python3
"""US Post Office--Yuma Main (85003109), 370 W. Third St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Two-story Spanish Colonial Revival / Beaux-Arts post office, tile hipped roof, front entrance defined by six-column loggia with Corinthian capitals and accentuated arch voussoirs, granite steps (six flights noted), tile covered with terra cotta and carved tufa stone, full basement, light well, inscription band over loggia. Photo: five-arch loggia, upper rectangular windows, tile roof.
MATCH: identity_held: two candidates 7.3/7.8m; 7874d009 (h7.2, 780m2) assigned to Lee Hotel by size, this takes 11e53fd8 Gowan Company footprint (907m2, h9.4) by height/loggia-front convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34.3m at 185.7deg, v depth 26.9m, front facade at +v (front S). Modelled main mass u -16.1..16.1, v -11.9..12.3; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Loggia narrowed from near-full 32 m front to a central open five-arch portion (six columns, arches between them, recessed entry behind, podium/steps central); flanking front windows restored and inscription band added above loggia (lettering not modelled).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003109"; NAME="US Post Office--Yuma Main"; GERS="11e53fd8-16e7-4319-85ac-64173f418a1b"
ANG=185.71; EAVE=7.6; TOTAL=9.5; W=34.33; D=26.91
WALL=[0.83, 0.76, 0.65, 1]; ROOF=[0.63, 0.33, 0.25, 1]; ACCENT=[0.4, 0.34, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-114.61819893,32.72147130)
U0,U1,V0,V1=-16.13,16.14,-11.88,12.34  # modelled main mass
FOOTPRINTS=[
 {'gersId': '11e53fd8-16e7-4319-85ac-64173f418a1b', 'version': 3, 'outline': [[-114.618003, 32.7213718], [-114.6180309, 32.7216058], [-114.6183954, 32.7215749], [-114.6183664, 32.7213327], [-114.618003, 32.7213718]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001d75745c8da75cc0daa040e9555c4040b7da79d18da75cc04dcd2f945d5c4040ccbf4cca93a75cc0a78efa905c5c40407f3caa5093a75cc0870442a1545c40401d75745c8da75cc0daa040e9555c4040",-114.61819893,32.72147130)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,7.6)
    s.roof_hip(U0,U1,V0,V1,7.6,9.5,inset=10.29,over=0.32)
    for t in (0.1,0.24,0.38,0.62,0.76,0.9):
        s.win(((U0,V1),(U1,V1)),t,1.15,5.2,7.1,'rect')
    for t in (0.09,0.19,0.81,0.91):  # flanking ground windows outside loggia
        s.win(((U0,V1),(U1,V1)),t,1.3,1.3,4.2,'rect')
    for t in (0.25,0.5,0.75):
        s.win(((U0,V0),(U0,V1)),t,1.1,4.9,6.9,'rect')
        s.win(((U1,V1),(U1,V0)),t,1.1,4.9,6.9,'rect')
        s.win(((U1,V0),(U0,V0)),t,1.1,4.9,6.9,'rect')
    # open loggia as central portion only: 6 columns, 5 arches between them,
    # recessed entry wall behind, inscription band above (no lettering)
    L0,L1=-8.0,8.0
    s.box(L0-0.4,L1+0.4,V1,V1+2.1,4.75,5.15,mat='trim')  # entablature
    s.box(L0-0.4,L1+0.4,V1+1.85,V1+2.05,5.15,5.65,mat='trim')  # inscription band
    for i in range(6):
        u=L0+(L1-L0)*i/5; s.column(u,V1+1.85,1.0,4.75,0.21)
    for i in range(5):
        u=L0+(L1-L0)*(i+0.5)/5
        s.win(((u-1.6,V1+1.85),(u+1.6,V1+1.85)),0.5,2.3,1.15,4.55,'arch')
    s.win(((L0,V1),(L1,V1)),0.5,2.2,1.0,4.4,'door')
    s.box(L0-0.4,L1+0.4,V1,V1+2.3,0,1.0,mat='trim')  # podium
    s.steps(((L0,V1+2.3),(L1,V1+2.3)),0.5,w=5.0,top=1.0,n=5)
    s.band(U0,U1,V0,V1,7.25,7.6,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.5m from nomination form, story count and photo proportion; Overture height 9.382539749145508 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
