#!/usr/bin/env python3
"""Hagerman State Bank, Limited (89001000), 100 S. State St., Hagerman, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Romanesque Revival one-story brick bank, corner lot, recessed covered entrance in NE corner, stretcher bond with light-grey brick highlighting arched openings and impost/sill string courses, hipped roof (orig. wood shingles, brick chimney at ridge), 3ft parapet-like corner towers, north elevation two large round-arched openings (10x8ft window with semicircular panel; 8x12ft porch arch), east porch arch 8x14ft, diagonal door wall, four 6x8ft arched windows on east, plain south/west walls later covered by additions. Photos viewed NE and porch detail.
MATCH: Chosen top candidate 53e25c80 (711.2 m2, 10.0 m): corner-lot merged envelope at State/Main with NE corner, matching recessed NE entrance, north two-arch elevation and long east elevation; historic bank modelled at evidence size 14.5x21.0 m in the north/east portion, south/west additions envelope left empty. Rejected 7f63ce1b (203.1 m2, 19.1 m, across State St) and 7b9d092f (424.1 m2, 30.4 m). Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `53e25c80-7531-4374-81cd-ed50cf8536ed` v2, score 30.0, dist 10.0 m, area 711.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.898880783, 42.816271183), never the NRHP point.
Anchor = footprint ring vertex-mean (-114.898880783, 42.816271183), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89001000"; NAME='Hagerman State Bank, Limited'; GERS="53e25c80-7531-4374-81cd-ed50cf8536ed"
ANG=0; EAVE=5.1; TOTAL=7.1; W=14.5; D=21.0
WALL=[0.62, 0.42, 0.32, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.78, 0.74, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-114.898880783,42.816271183)
FOOTPRINTS=[
 {'gersId': '53e25c80-7531-4374-81cd-ed50cf8536ed', 'version': 2, 'outline': [[-114.899001, 42.8160678], [-114.8987455, 42.8160673], [-114.8987444, 42.8163883], [-114.8988969, 42.8163885], [-114.898897, 42.8163575], [-114.8989999, 42.8163577], [-114.899001, 42.8160678]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000090847d3b89b95cc0ca28e0e874684540577bd80b85b95cc0e26aaee474684540a45d3b0785b95cc024ab6c697f68454073fedc8687b95cc04e2a1a6b7f6845403e5e488787b95cc0132c0e677e684540de66e03689b95cc03cabbb687e68454090847d3b89b95cc0ca28e0e874684540",-114.898880783,42.816271183)
T,_th=uv_transform(ANG)
OU=3.9; OV=2.5  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
def build():
    # Orientation: north face = +v (two arches), east face = +u (porch arch +
    # four arched windows), recessed NE corner entrance; south/west later
    # additions demoted low. Stage-6: corner towers are flush parapet piers
    # 3 ft above eave with caps (not protruding eave cubes), hip roof lightened
    # (small overhang, thin fascia, long ridge), historic bank inset NE.
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2-3.4,-W2,-D2,D2-2,0,3.3)                 # west addition, demoted
    s.box(-W2-3.4,-W2,-D2,D2-2,3.3,3.46,mat='roof')
    s.walls(-W2,W2-2,-D2-3.2,-D2,0,3.3)                 # south addition, demoted
    s.box(-W2,W2-2,-D2-3.2,-D2,3.3,3.46,mat='roof')
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.band(-W2,W2,-D2,D2,EAVE-0.34,EAVE-0.10,mat='accent',off=0.10)  # eave fascia/string
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.1,over=0.18)
    s.box(-0.16,0.16,-D2+3.1,D2-3.1,TOTAL-0.04,TOTAL+0.10,mat='accent')  # ridge cap
    for u,v in ((-W2,D2),(W2,D2),(-W2,-D2),(W2,-D2)):   # parapet-like corner towers
        u0=u if u<0 else u-0.95; v0=v if v<0 else v-0.95
        s.box(u0,u0+0.95,v0,v0+0.95,0,EAVE+0.91,mat='wall')
        s.box(u0-0.07,u0+1.02,v0-0.07,v0+1.02,EAVE+0.58,EAVE+0.74,mat='accent')
        s.box(u0-0.10,u0+1.05,v0-0.10,v0+1.05,EAVE+0.91,EAVE+1.05,mat='trim')
    N=((-W2,D2),(W2,D2)); E=((W2,D2),(W2,-D2))
    s.win(N,0.30,3.0,1.05,4.55,'arch',mat='roof')        # 10x8 ft window + semicircular panel
    s.win(N,0.79,2.45,0.55,4.55,'arch',mat='roof')      # 8x12 ft porch arch
    s.win(E,0.13,2.45,0.55,4.70,'arch',mat='roof')       # 8x14 ft east porch arch
    for t in (0.38,0.55,0.72,0.89):                     # four 6x8 ft east windows
        s.win(E,t,1.80,1.05,4.30,'arch',mat='roof')
    s.win(((W2-2.7,D2-2.7),(W2-0.95,D2-0.95)),0.5,1.25,0.55,3.45,'door')  # diagonal door wall
    for seg,t in ((N,0.79),(E,0.13)): s.steps(seg,t,w=2.7,top=0.55,n=3)
    for h0,h1 in ((0.92,1.14),(3.52,3.74)):              # impost/sill string courses N+E
        s.seg((-W2,D2),(W2,D2),h0,h1,'accent',off=0.09)
        s.seg((W2,D2),(W2,-D2),h0,h1,'accent',off=0.09)
    s.chimney(0,0,6.35,7.75,0.82)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.1m/total 7.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
