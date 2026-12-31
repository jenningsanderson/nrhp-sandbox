#!/usr/bin/env python3
"""White Meetinghouse (80000274), S of Eaton Center on Towle Hill Rd., Eaton Center.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). Rectangular framed gable meetinghouse, exterior chimney rear gable, fieldstone foundation, clapboard, corrugated metal roof, simplified Greek Revival; facade two 6-panel doorways sidelights, elevated central window, diamond louver in gable; sides 3 windows 16/12 with blinds, rear 2. Photos side+facade, white, metal roof, diamond louver, chimney rear.
MATCH: Chosen a37b2bbd v1 score10.6 dist29.4m area146.9, 11.1x13.2m OSM rectangle nearest and meetinghouse-scale. Rejected fd07d989 222.5m2 ML duplicate overlapping south-east, larger/irregular. 25-50m band, nearest+size only, assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-71.07448719399997, 43.85872122200004].
Frame: u at -71deg, U -5.39..5.39, V -6.51..6.51 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000274"; NAME='White Meetinghouse'; GERS="a37b2bbd-d5cf-479a-9b57-226b6d15c987"
ANG=-71; EAVE=4.2; TOTAL=7.2
U0=-5.39; U1=5.39; V0=-6.51; V1=6.51
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.78, 0.78, 0.76, 1]; ACCENT=[0.3, 0.3, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.0748864, 43.8585645)
FOOTPRINTS=[
 {'gersId': 'a37b2bbd-d5cf-479a-9b57-226b6d15c987', 'version': 1, 'outline': [[-71.0749872, 43.8585921], [-71.0749415, 43.8584977], [-71.0747856, 43.8585369], [-71.0748313, 43.8586313], [-71.0749872, 43.8585921]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000097e71c97ccc451c04f0d8f58e6ed45403ee76ed7cbc451c07a98ac40e3ed45408d8d8a49c9c451c061f48189e4ed4540e68d3809cac451c0366964a1e7ed454097e71c97ccc451c04f0d8f58e6ed4540",-71.0748864,43.8585645)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)

    for t in (0.28,0.72): s.win(F,t,1.05,0.15,2.7,'door')
    s.win(F,0.5,0.95,2.2,3.9)  # elevated central window
    s.win(F,0.5,0.8,5.2,6.3,'disc')  # diamond louver approximated
    for t in (0.22,0.5,0.78): s.win(Lf,t,1.0,1.3,3.3); s.win(Rt,t,1.0,1.3,3.3)
    for t in (0.32,0.68): s.win(Bk,t,1.0,1.3,3.3)

    s.band(U0,U1,V0,V1,0,0.5,mat='accent',off=0.06)
    s.band(U0,U1,V0,V1,3.85,4.25,mat='trim',off=0.09)
    s.chimney(0,V0-0.35,0,7.9,0.85,mat='accent')  # exterior rear chimney
    s.steps(F,0.28,w=1.5,top=0.35,n=2); s.steps(F,0.72,w=1.5,top=0.35,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
