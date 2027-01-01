#!/usr/bin/env python3
"""Fairmont Opera House (80004530), Downtown Plaza and Blue Earth Ave., Fairmont.
Evidence: Fairmont Opera House / Nicholas Theatre: two-story rectangular brick building with hipped roof and Mankato stone trim; front facade three bays, slightly projecting center bay capped by complete pediment with pilaster strips, originally name plate, open second-story balcony with two Ionic columns and recessed double doors over short stairs, altered with lowered pediment, enclosed balcony, sunburst marquee and ticket window; side bays with parapet and modillioned cornice, bricked-in arched/rectangular windows, rusticated stone base; north facade projecting front and rear stage sections. Section 7 read; Photos PDF viewed (front marquee + long north side).
MATCH: Assumptive match: nearest footprint 7.1 m, score 32.9, area 756.9 m2, 40.1x19.5 m elongated auditorium plan at Downtown Plaza/Blue Earth Ave; small 32 m2 neighbour rejected on size. Identity_held flagged (below 34 threshold).
Frame: u width 19.5 m at 90 deg, v depth 40.0 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004530"; NAME="Fairmont Opera House"; GERS="c78ecac4-878c-42cd-98cb-5a8919780c55"
ANG=90; EAVE=9.0; TOTAL=11.6
U0=-9.8; U1=9.7; V0=-20.1; V1=19.9; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.5, 0.3, 0.25, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.8, 0.74, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-94.46189165, 43.65196902)
FOOTPRINTS=[
 {'gersId': 'c78ecac4-878c-42cd-98cb-5a8919780c55', 'version': 2, 'outline': [[-94.4616486, 43.6520565], [-94.4621385, 43.6520532], [-94.462137, 43.651886], [-94.4616425, 43.6518804], [-94.4616486, 43.6520565]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a1cf91a68b9d57c076525f9676d345403dee5bad939d57c046a0b07a76d34540615111a7939d57c0315c1d0071d3454065fcfb8c8b9d57c0a37323d170d34540a1cf91a68b9d57c076525f9676d34540",-94.46189165,43.65196902)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.0,over=0.35)
    s.walls(CU-3.4,CU+3.4,V1-0.7,V1+0.7,0,9.6)  # projecting center front bay
 
    # Stage 2: openings/features
    for t in (0.18,0.82):
        s.win(F,t,1.5,1.6,4.2); s.win(F,t,1.5,5.4,8.0,'arch')
    s.win(((CU-3.4,V1+0.7),(CU+3.4,V1+0.7)),0.32,1.5,0.4,3.4,'door')
    s.win(((CU-3.4,V1+0.7),(CU+3.4,V1+0.7)),0.68,1.5,0.4,3.4,'door')
    s.win(((CU-3.4,V1+0.7),(CU+3.4,V1+0.7)),0.5,2.2,5.2,8.1)
    for seg in (Lf,Rt):
        for t in (0.16,0.34,0.52,0.7,0.86):
            s.win(seg,t,1.2,1.8,4.4); s.win(seg,t,1.2,5.6,8.1,'arch')
    for t in (0.3,0.55,0.8):
        s.win(Bk,t,1.2,2.0,4.6); s.win(Bk,t,1.2,5.8,8.1)
 
    # Stage 3: materials/refinement
    s.pyramid(CU,V1+0.1,3.7,0.85,9.6,10.9,mat='trim')  # center-bay pediment
    s.box(CU-3.8,CU+3.8,V1+0.7,V1+3.0,3.9,4.35,mat='accent')  # marquee canopy
    s.box(CU-3.8,CU+3.8,V1+2.85,V1+3.05,4.35,5.35,mat='trim')  # marquee sign face (lettering not modelled)
    s.band(U0,U1,V0,V1,8.45,9.05,mat='trim',off=0.14)  # modillioned cornice/parapet
    s.band(U0,U1,V0,V1,0,1.1,mat='accent',off=0.09)  # rusticated stone base
    for u in (CU-3.7,CU+3.7):
        s.box(u-0.3,u+0.3,V1,V1+0.35,0.4,9.4,mat='trim')  # pilaster strips
    s.steps(F,0.5,w=3.2,top=0.45,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0 m / hip ridge 11.6 m from two-story theatre form and photo proportion.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
