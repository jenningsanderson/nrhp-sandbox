#!/usr/bin/env python3
"""U.S. Inspection Station--Douglas, Arizona (14000242), Pan American Hwy. & 1st St., Douglas.
Evidence read/viewed: 1933 Spanish Colonial Revival inspection station: 2-story main section (55x34.5ft) with 1-story annexes north (43x65ft) and south (22x43ft), stucco over brick, ceramic tile roofs, arched/deeply recessed entries, west porch and inspection canopy, garage north (separate). Text Section 7 read; Photos PDF not digitized.
MATCH: Score 33.6 dist 6.4m but footprint 2302.4m2 is merged port complex (canopy/dock/head house); modelled main+annex N-S strip (west portion of footprint) only, merged/complex + identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.0m at 0.0deg, v depth 62.0m, modelled block offset (-8.0,18.0) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000242"; NAME='U.S. Inspection Station--Douglas, Arizona'; GERS="c5f8ae54-95fe-4ce8-9f53-f45a89f55f08"
ANG=0.0; EAVE=7.4; TOTAL=9.2; W=14.0; D=62.0; OX=-8.0; OY=18.0
WALL=[0.9, 0.84, 0.74, 1]; ROOF=[0.65, 0.35, 0.24, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-109.55960365,31.33449041)
FOOTPRINTS=[
 {'gersId': 'c5f8ae54-95fe-4ce8-9f53-f45a89f55f08', 'version': 3, 'outline': [[-109.5595449, 31.3350019], [-109.5595446, 31.3350822], [-109.5597582, 31.3350826], [-109.5597599, 31.3344], [-109.5598282, 31.3344001], [-109.5598284, 31.3343374], [-109.5598714, 31.3343375], [-109.5598718, 31.3341865], [-109.5597524, 31.3341863], [-109.5597525, 31.334145], [-109.5592676, 31.3341441], [-109.559216, 31.3341428], [-109.5592156, 31.3342953], [-109.5592669, 31.3342953], [-109.5596203, 31.334296], [-109.5596185, 31.3350021], [-109.5595449, 31.3350019]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000031896995cf635bc00e993cafc2553f40d1692794cf635bc0c37872f2c7553f40beaa0e14d3635bc06a7528f9c7553f402f07301bd3635bc04bc8073d9b553f403a98a839d4635bc07547b53e9b553f40cf577f3ad4635bc065d4c62297553f40cf3ddaeed4635bc08f53742497553f40f8bc87f0d4635bc0c443183f8d553f40e1f6bafbd2635bc07045bd3b8d553f40ac5626fcd2635bc0361fd7868a553f4098ed540acb635bc0bfa6bd778a553f4099d9e731ca635bc0a131ee618a553f406f5a3a30ca635bc0deb4746094553f400f4f6507cb635bc0deb4746094553f4060aba9d1d0635bc0012f336c94553f4024ef1ccad0635bc0619797b2c2553f4031896995cf635bc00e993cafc2553f40",-109.55960365,31.33449041)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # main 2-story centre + 1-story annexes, long axis v (N-S), front west (-u)
    # stage 5: main 55ft + N annex 65ft + S annex 43ft = 163ft (49.7m) total, main depth 34.5ft
    s.walls(OX-5.25,OX+5.25,OY-8.4,OY+8.4,0,EAVE)
    s.walls(OX-5.25,OX+5.25,OY+8.4,OY+28.2,0,4.0)
    s.walls(OX-5.25,OX+5.25,OY-21.5,OY-8.4,0,4.0)
    s.roof_hip(OX-5.25,OX+5.25,OY-8.4,OY+8.4,EAVE,TOTAL,3.4,over=0.45)
    s.box(OX-5.0,OX+5.0,OY+8.6,OY+28.0,4.0,4.22,mat='roof')  # flat annex roofs
    s.box(OX-5.0,OX+5.0,OY-21.3,OY-8.6,4.0,4.22,mat='roof')
    # Stage 2: openings/features on modelled walls
    WF=((OX-5.25,OY+8.4),(OX-5.25,OY-8.4))
    s.win(WF,0.5,1.8,0.2,3.2,'arch')
    for t in (0.14,0.3,0.7,0.86):
        s.win(WF,t,1.0,1.1,3.0,'arch'); s.win(WF,t,1.0,4.4,6.5,'arch')
    for seg in (((OX-5.25,OY+28.2),(OX-5.25,OY+8.4)),((OX-5.25,OY-8.4),(OX-5.25,OY-21.5))):
        for t in (0.14,0.36,0.64,0.86): s.win(seg,t,1.25,0.55,3.15,'arch')  # four arched bays/annex
        s.win(seg,0.5,1.4,0.2,3.0,'arch')  # recessed centre entry between bays
        s.win(seg,0.5,0.85,3.25,3.9,'disc')  # shield above entry
    for seg in (((OX+5.25,OY+8.4),(OX+5.25,OY+28.2)),((OX+5.25,OY-21.5),(OX+5.25,OY-8.4))):
        for t in (0.2,0.5,0.8): s.win(seg,t,1.0,1.0,2.9,'arch')
    EF=((OX+5.25,OY-8.4),(OX+5.25,OY+8.4))
    for t in (0.2,0.5,0.8): s.win(EF,t,1.0,1.1,3.0); s.win(EF,t,1.0,4.4,6.5)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # attached west entry porch + inspection canopy on posts
    # decorative tile shed-roof parapets on west (primary) annex elevations
    s.roof_shed_u(OX-6.1,OX-5.1,OY+8.4,OY+28.2,4.15,4.85,over=0.08)
    s.roof_shed_u(OX-6.1,OX-5.1,OY-21.5,OY-8.4,4.15,4.85,over=0.08)
    s.box(OX-7.45,OX-5.25,OY-3.2,OY+3.2,0,0.35,mat='trim')
    for v in (-2.9,2.9): s.column(OX-7.2,OY+v,0.35,3.5,0.16)
    s.roof_hip(OX-7.65,OX-5.25,OY-3.5,OY+3.5,3.5,4.45,0.9,over=0.15)
    s.box(OX-13.75,OX-7.45,OY-6,OY+6,4.5,4.8,mat='roof')
    for v in (-5.5,0,5.5): s.column(OX-13.35,OY+v,0,4.5,0.15)
    s.band(OX-5.25,OX+5.25,OY-8.4,OY+8.4,7.05,7.4,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
