#!/usr/bin/env python3
"""Pierce Block (79002033), 301 E. 3rd St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Pierce Block 1909 three-story painted brick hotel/commercial, utilitarian, stone string course between first two stories, segmental-arch upper windows in regular bays, street-level storefronts with awning, flat parapet roof; photos south + long side.
MATCH: score 53.6 dist 11.4m area 409 name exact. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -66.1deg from east; model rect u[-15.27,15.29] v[-6.8,6.72] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002033"; NAME='Pierce Block'; GERS="7afb567c-92e5-4dc7-889b-834fdf940643"
ANG=-66.10; EAVE=11; TOTAL=12
U0,U1,V0,V1=-15.27,15.29,-6.8,6.72
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.45, 0.35, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-95.98745743,36.15492770)
FOOTPRINTS=[
 {'gersId': '7afb567c-92e5-4dc7-889b-834fdf940643', 'version': 3, 'outline': [[-95.9873202, 36.1548259], [-95.9874574, 36.1550776], [-95.9875937, 36.1550297], [-95.9874584, 36.1547776], [-95.9873202, 36.1548259]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000886b104130ff57c07189c855d11342405dcc858032ff57c0cc2b3295d913424015cf34bc34ff57c050b46103d8134240458ab78432ff57c0a2139dc0cf134240886b104130ff57c07189c855d1134240",-95.98745743,36.15492770)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.45,mat='roof')
    [s.win(F,t,1.1,h,h+2.2,'arch') for t in (0.08,0.18,0.28,0.38,0.48,0.58,0.68,0.78,0.88,0.96) for h in (4.6,8.2)]; [s.win(Rt,t,1.1,h,h+2.2,'arch') for t in (0.15,0.35,0.55,0.75,0.92) for h in (4.6,8.2)]; [s.win(F,t,2.2,0.4,3.4) for t in (0.2,0.45,0.7,0.9)]
    s.band(U0,U1,V0,V1,4.1,4.55,mat='trim',off=0.08); s.box(U0+4,U1-4,V1,V1+1.4,3.5,3.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11m/total 12m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
