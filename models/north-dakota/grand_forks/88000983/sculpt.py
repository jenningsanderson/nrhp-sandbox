#!/usr/bin/env python3
"""St. Michael's Church (88000983), 520 N. Sixth St., Grand Forks.
Evidence read/viewed 2026-12-30: Romanesque St Michael's Church brick sandstone asphalt roof, twin towers with spires, arched stained windows, raised basement steps; photo viewed. Site has rectory/school etc, church modelled.
Match: score 36.4 dist 3.6m area 1097m2 evidence ['dist 3.6m']. Held: held: church in 5-building complex, footprint may include adjoining buildings
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-34.82 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='88000983'; NAME="St. Michael's Church"; GERS='eb7a6509-aee2-453d-8fba-cd1727118212'
ANG=-34.82; EAVE=10.0; TOTAL=24.0
WALL=[0.48, 0.26, 0.18, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.03969926, 47.92677764)
FOOTPRINTS=[{'gersId': 'eb7a6509-aee2-453d-8fba-cd1727118212', 'version': 4, 'outline': [[-97.0394362, 47.9266719], [-97.0393952, 47.9266701], [-97.0393556, 47.926708], [-97.0395671, 47.9268073], [-97.0395205, 47.9268519], [-97.0395947, 47.9268867], [-97.0395915, 47.9269186], [-97.0396573, 47.9269494], [-97.0397089, 47.9269], [-97.0397662, 47.9269269], [-97.0397814, 47.9269276], [-97.0398407, 47.9269554], [-97.0398734, 47.9269569], [-97.039887, 47.9269438], [-97.0399511, 47.9269467], [-97.0399834, 47.9269158], [-97.0399899, 47.9268507], [-97.0400103, 47.9268516], [-97.0400594, 47.9268046], [-97.0399514, 47.9267539], [-97.0399325, 47.926772], [-97.039595, 47.9266136], [-97.0395926, 47.9266135], [-97.0395975, 47.9265645], [-97.0395695, 47.9265514], [-97.0395227, 47.9265493], [-97.0395236, 47.9265395], [-97.0395147, 47.926548], [-97.0395093, 47.926602], [-97.0394362, 47.9266719]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001e000000d351691f864258c0a44f502f9df64740a4e77173854258c02dd736209df6474086ba59cd844258c08578245e9ef64740d81f7244884258c0d798219fa1f6474061c1fd80874258c0245e4315a3f64740136635b8884258c076cc2f39a4f64740c66cc9aa884258c0ed86c844a5f647400da3c5be894258c0fe052747a6f647400cb732978a4258c0ca54c1a8a4f647401e1f88878b4258c02ea4688aa5f647404dff48c78b4258c040e14790a5f647402fe301c08c4258c0e0ec7b79a6f64740be3e29498d4258c099261186a6f64740462234828d4258c06f1d2d18a6f647401cfc0e8f8e4258c04cd18030a6f6474081d888168f4258c0a6924b2da5f64740e62acc318f4258c02a63320ba3f6474034805c878f4258c0651fbf12a3f647406f394d55904258c024647b88a1f647407c1b51908e4258c061f82ddf9ff647400b630b418e4258c09c6c0377a0f64740738577b9884258c0b10342469bf64740798a66af884258c01c446b459bf6474037e0f3c3884258c03a9160aa99f64740d21a834e884258c011887c3c99f64740c7fc378a874258c0dbd0de2a99f64740e45afe8d874258c0e179a9d898f64740850daa68874258c04c16f71f99f64740d3d80352874258c04034f3e49af64740d351691f864258c0a44f502f9df64740',-97.03969926,47.92677764)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.05),X(0.95),Y(0.18),Y(0.9),0,EAVE)
    s.roof_gable(X(0.05),X(0.95),Y(0.18),Y(0.9),EAVE,EAVE+4.5,axis='u')
    s.walls(X(0.05),X(0.20),Y(0.1),Y(0.24),0,16); s.cone(X(0.12),Y(0.14),min(WD,DP)*0.11,16,TOTAL,mat='roof',seg=8)
    s.walls(X(0.80),X(0.95),Y(0.1),Y(0.24),0,14); s.cone(X(0.88),Y(0.14),min(WD,DP)*0.10,14,TOTAL-3,mat='roof',seg=8)
def identity(s):
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.071,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.214,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.357,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.643,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.786,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.929,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.071,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.214,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.357,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.500,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.643,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.786,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.929,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.071,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.214,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.357,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.500,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.643,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.786,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.929,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.071,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.214,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.357,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.643,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.786,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.929,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.071,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.214,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.357,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.500,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.643,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.786,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.929,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.071,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.214,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.357,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.500,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.643,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.786,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.9)),(X(0.05),Y(0.9))),0.929,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.100,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.300,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.700,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.900,1.1,0.90,2.80,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.100,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.300,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.500,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.700,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.900,1.1,3.83,5.73,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.100,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.300,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.500,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.700,1.1,6.77,8.67,'arch')
    s.win(((X(0.95),Y(0.1)),(X(0.95),Y(0.9))),0.900,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.100,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.300,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.700,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.900,1.1,0.90,2.80,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.100,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.300,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.500,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.700,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.900,1.1,3.83,5.73,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.100,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.300,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.500,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.700,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.9)),(X(0.05),Y(0.1))),0.900,1.1,6.77,8.67,'arch')
    s.win(((X(0.05),Y(0.1)),(X(0.95),Y(0.1))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.05),X(0.95),Y(0.1),Y(0.9),0,0.85,mat='trim',off=0.06)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): twin towers extended into taller narrower spires with arched belfry and entrance openings, six large arched nave windows between buttresses, central door and raised-basement steps (complex footprint unchanged, still flagged; accent now glass).

    # taller twin spires, large arched stained windows, buttresses, steps
    s.walls(X(0.06),X(0.19),Y(0.11),Y(0.23),15,19.5); s.cone(X(0.125),Y(0.17),2.6,19.5,TOTAL+2.5,mat='roof',seg=8)
    s.walls(X(0.81),X(0.94),Y(0.11),Y(0.23),13,17.5); s.cone(X(0.875),Y(0.17),2.4,17.5,TOTAL-0.5,mat='roof',seg=8)
    for xf in (0.125,0.875):
        s.win(((X(xf)-1.4,Y(0.10)-0.20),(X(xf)+1.4,Y(0.10)-0.20)),0.5,1.1,11.5,15.5,'arch')
        s.win(((X(xf)-1.4,Y(0.10)-0.20),(X(xf)+1.4,Y(0.10)-0.20)),0.5,1.5,0.4,4.2,'arch')
    for i in range(6):
        t=(i+0.5)/6
        s.win(((X(0.20),Y(0.18)-0.20),(X(0.80),Y(0.18)-0.20)),t,1.7,2.2,8.2,'arch')
        s.box(X(0.20+0.60*i/6)-0.35,X(0.20+0.60*i/6)+0.35,Y(0.18)-0.85,Y(0.18),0,7.5,mat='wall')
    s.win(((X(0.20),Y(0.18)-0.24),(X(0.80),Y(0.18)-0.24)),0.5,2.4,0.15,4.6,'door')
    s.steps(((X(0.20),Y(0.18)-1.6),(X(0.80),Y(0.18)-1.6)),0.5,w=4.0,top=0.9)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.0m total 24.0m from Section 7/photo proportions; Overture height 6.686380386352539.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
