#!/usr/bin/env python3
"""Frisco Schoolhouse (83001333), 120 Main St., Frisco.
Evidence (text+photos): Three-bay log schoolhouse dovetail notching overall incl addition 92x26ft, central north entrance Main Street large flathead cottage windows either side stained-glass transoms, diamond window north front gable scalloped shingles, open bell tower bell-cast roof semicircular sunburst arches weathervane, corrugated tin main roof, east three windows+double door gabled porch, west three rear windows, one-story 1950s rear frame addition plank siding board-batten gable. Photo 1 viewed dark log front, white trim, diamond gable window, ornate bell tower.
MATCH: score47.1 name Frisco Historic Park & Museum dist6.3m margin11.2; footprint 22x9.4m vs text 28x7.9m incl addition, shorter/wider flagged. Smaller candidates rejected fragments.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=22.0m at -78.1deg, v=9.4m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001333"; NAME='Frisco Schoolhouse'; GERS="65b6eff6-cb7c-48b1-9e66-33a4825a71f9"
ANG=-78.1; EAVE=3.8; TOTAL=7.0; W=22.0; D=9.4
WALL=[0.36, 0.27, 0.2, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="wood"
ANCHOR=(-106.1005114,39.575260275)
FOOTPRINTS=[
 {'gersId': '65b6eff6-cb7c-48b1-9e66-33a4825a71f9', 'version': 2, 'outline': [[-106.1004842, 39.5753661], [-106.1005913, 39.5753489], [-106.1005386, 39.5751544], [-106.1004315, 39.5751717], [-106.1004842, 39.5753661]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f13048556e865ac0105dab98a5c94340c7f07d1670865ac011a56208a5c9434014bf73396f865ac04413cda89ec943403fff3d786d865ac0d88aec399fc94340f13048556e865ac0105dab98a5c94340",-106.1005114,39.575260275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+5,W2,-D2+0.7,D2-0.7,0,EAVE)
    s.roof_gable(-W2+5,W2,-D2+0.7,D2-0.7,EAVE,TOTAL,axis='u',over=0.5)
    s.walls(-W2,-W2+5,-D2+1,D2-1,0,3.2,mat='accent'); s.roof_gable(-W2,-W2+5,-D2+1,D2-1,3.2,5.2,axis='u',over=0.35)
    #STAGE2
    s.win(Rt,0.5,1.5,0.2,2.9,'door'); s.win(Rt,0.2,1.5,1.1,3.1); s.win(Rt,0.8,1.5,1.1,3.1); s.win(Rt,0.5,0.85,4.7,5.9,'disc')
    for t in (0.55,0.72,0.88): s.win(F,t,0.9,1.2,3.0); s.win(Bk,t,0.9,1.2,3.0)
    s.win(F,0.38,1.4,0.2,2.7,'door')
    #STAGE3
    s.box(W2-3.2,W2-0.9,-1.0,1.0,6.6,8.7,mat='wall')
    s.win(((W2-0.9,-1.0),(W2-0.9,1.0)),0.5,1.2,7.0,8.4,'arch')
    s.pyramid(W2-2.05,0,1.45,1.45,8.7,10.3,mat='roof')
    s.cyl(W2-2.05,0,0.05,10.3,11.0,mat='trim',seg=6)
    s.roof_gable(-1.5,1.5,D2-0.7,D2+1.2,2.9,3.9,axis='v',over=0.2)
    for u in (-1.3,1.3): s.column(u,D2+1.0,0.2,2.9,0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8/total 7.0m steep gable, tower 10.3m photo; Overture 3.7m eave corroborates.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
