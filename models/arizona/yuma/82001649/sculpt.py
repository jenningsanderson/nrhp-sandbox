#!/usr/bin/env python3
"""Norton House (82001649), 226 S. 1st Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. c.1894 one-story adobe, rectangular 40x35ft, original 12ft walls, exterior plaster removed exposing adobe, truncated hip replaced by flat roof in 1970s rehab, front/rear porches removed, main entry pair of French doors to central hall, discrete facade openings. Photo: east elevation.
MATCH: score>=34 nearest; footprint 16x14m larger than 40x35ft core (additions/porch footprint), modelled core inset within it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.2m at -89.0deg, v depth 15.3m, front facade at +v (front E). Modelled main mass u -5.9..5.9, v -5.8..6.9; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Modelled core resized to documented 40x35 ft (12.19x10.67 m, front-aligned within oversize footprint); undocumented parapet band removed, flat roof with thin coping only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001649"; NAME="Norton House"; GERS="de078c28-a676-482b-b6ec-833397bf5d48"
ANG=-88.97; EAVE=3.66; TOTAL=3.74; W=14.15; D=15.32
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="adobe"
ANCHOR=(-114.62114668,32.72281102)
U0,U1,V0,V1=-6.1,6.09,-3.77,6.9  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': 'de078c28-a676-482b-b6ec-833397bf5d48', 'version': 2, 'outline': [[-114.6212298, 32.7228737], [-114.621227, 32.7227458], [-114.6210635, 32.7227483], [-114.6210664, 32.7228763], [-114.6212298, 32.7228737]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003d93a23ac2a75cc0bb511a20875c40401a19e42ec2a75cc0222933ef825c4040514f1f81bfa75cc0abde2b04835c40403f29498dbfa75cc0d9c6e935875c40403d93a23ac2a75cc0bb511a20875c4040",-114.62114668,32.72281102)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,3.66)
    s.box(U0,U1,V0,V1,3.54,3.66,mat='roof')  # flat replacement roof, no parapet
    s.band(U0,U1,V0,V1,3.66,3.74,mat='trim',off=0.03)  # thin coping only
    for t in (0.18,0.82): s.win(((U0,V1),(U1,V1)),t,0.95,0.8,2.9,'rect')
    s.win(((U0,V1),(U1,V1)),0.5,1.7,0.15,2.95,'door')
    for t in (0.3,0.65):
        s.win(((U0,V0),(U0,V1)),t,0.9,0.9,2.8,'rect')
        s.win(((U1,V1),(U1,V0)),t,0.9,0.9,2.8,'rect')
        s.win(((U1,V0),(U0,V0)),t,0.9,0.9,2.8,'rect')
    s.band(U0,U1,V0,V1,3.45,3.66,mat='trim',off=0.06)
    s.steps(((U0,V1),(U1,V1)),0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.66m/total 3.95m from nomination form, story count and photo proportion; Overture height 5.5511298179626465 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
