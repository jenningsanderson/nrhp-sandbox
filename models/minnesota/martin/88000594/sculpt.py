#!/usr/bin/env python3
"""First Church of Christ Scientist (88000594), 222 Blue Earth Ave., E., Fairmont.
Evidence: 1898 First Church of Christ Scientist: Richardsonian Romanesque, 45x65 ft, massive rock-faced red Sioux quartzite with buff limestone polychromy, steep hipped roof with short intersecting gables on north/west/east, three small round-arched stained-glass windows in each gable, main north entrance recessed behind pointed arch with buff voussoirs and round-arched transom, paired tall round-arched stained-glass windows flanking and on side/rear walls, square corner piers projecting above corners, heavy eave corbels, contrasting water table/foundation/belt courses, tall brick chimney on west wall. Section 7 read; Photos PDF viewed.
MATCH: Score 38.6, dist 1.4 m, area 243.7 m2 vs documented 45x65 ft (272 m2); footprint 12.7x19.1 m converges with documented plan, margin 16.4.
Frame: u width 13.0 m at 0 deg, v depth 19.4 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000594"; NAME="First Church of Christ Scientist"; GERS="08b25944-0fc3-4363-92d5-edd0bd2ec9dd"
ANG=0; EAVE=6.6; TOTAL=10.6
U0=-6.5; U1=6.5; V0=-9.7; V1=9.7; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.55, 0.3, 0.26, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.82, 0.74, 0.58, 1]; TEXTURE="stone"
ANCHOR=(-94.45967725, 43.65195122)
FOOTPRINTS=[
 {'gersId': '08b25944-0fc3-4363-92d5-edd0bd2ec9dd', 'version': 2, 'outline': [[-94.4597538, 43.6518638], [-94.4595964, 43.6518659], [-94.4596007, 43.6520386], [-94.4597581, 43.6520366], [-94.4597538, 43.6518638]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008dcd339b6c9d57c02039e34570d34540ffd604076a9d57c055f0805770d34540ffed0d196a9d57c0645d370076d345408de43cad6c9d57c0c46570ef75d345408dcd339b6c9d57c02039e34570d34540",-94.45967725,43.65195122)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4,over=0.4)
 
    # Stage 2: openings/features
    s.win(F,0.5,1.7,0.35,3.9,'gothic')
    for t in (0.2,0.3,0.7,0.8):
        s.win(F,t,0.85,1.7,4.9,'arch')
    for seg in (Lf,Rt):
        for t in (0.22,0.34,0.58,0.7,0.88):
            s.win(seg,t,0.85,1.7,4.9,'arch')
    for t in (0.3,0.5,0.7):
        s.win(Bk,t,0.9,1.9,4.7,'arch')
    for t in (0.42,0.5,0.58):
        s.win(F,t,0.5,7.0,8.5,'arch')  # triple gable windows, north
 
    # Stage 3: materials/refinement
    s.dormer(CU,V1-0.4,'N',6.4,w=3.4,h=2.6,depth=3.2)  # intersecting north gable
    s.dormer(U0+0.4,CV,'W',6.4,w=3.2,h=2.4,depth=3.0)
    s.dormer(U1-0.4,CV,'E',6.4,w=3.2,h=2.4,depth=3.0)
    for u,v in ((U0,V0),(U0,V1),(U1,V0),(U1,V1)):
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,7.6,mat='accent')  # square corner piers
    s.band(U0,U1,V0,V1,6.05,6.55,mat='accent',off=0.14)  # corbelled eaves
    s.band(U0,U1,V0,V1,0.85,1.2,mat='trim',off=0.1)  # contrasting water table
    s.band(U0,U1,V0,V1,5.15,5.45,mat='trim',off=0.08)  # belt course
    s.chimney(U0+0.5,CV+4,6.0,12.4,1.0)
    s.steps(F,0.5,w=2.6,top=0.5,n=4)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6 m / steep hip total 10.6 m, chimney to 12.4 m, from photo proportion.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
