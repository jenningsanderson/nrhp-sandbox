#!/usr/bin/env python3
"""Brannen-Devine House (86000912), 209 E. Cottage, Flagstaff.
Evidence (photos-only (inventory form), text not digitized): Text not digitized; Photos PDF is Arizona inventory form+photo viewed: 1892 1-story Queen Anne cottage, brick on stone foundation, 30x40 ft, gable roof asphalt shingles, box cornice with returns, 1/1 double-hung + 5/1 fixed sash, offset/recessed wood entry, wood deck porch only (canopy removed), carved brackets/shingle gable/brick quoins, brick chimney in photo.
MATCH: Nearest footprint 12.9 m, score 27.1, area 116.1 m2 matching 30x40 ft (111 m2) plan; no road/name evidence in candidate data, assumptive nearest<=25 m. GERS 72a2f46e-e969-4b93-9897-e722a162ae71 v2 score 27.1 dist 12.9m area 116.1m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -110.99deg (footprint longest edge),
u -7.0..5.3m, v -5.3..6.9m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000912"; NAME="Brannen-Devine House"; GERS="72a2f46e-e969-4b93-9897-e722a162ae71"
ANG=-110.99; EAVE=3.4; TOTAL=5.6
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-111.64746577,35.19460547)
FOOTPRINTS=[
 {'gersId': '72a2f46e-e969-4b93-9897-e722a162ae71', 'version': 2, 'outline': [[-111.6474073, 35.1945576], [-111.6473787, 35.1946197], [-111.6474545, 35.1946432], [-111.6474438, 35.1946666], [-111.6474929, 35.1946818], [-111.6475321, 35.1945977], [-111.6475148, 35.1945922], [-111.6475238, 35.1945726], [-111.6474592, 35.1945526], [-111.6474506, 35.1945707], [-111.6474073, 35.1945576]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000442c071f6fe95bc019987043e7984140212812a76ee95bc023545f4ce998414079c9ffe46fe95bc0c4318111ea984140dfbf1eb86fe95bc0cf4fccd5ea9841401a790f8670e95bc02e104e55eb9841400e277a2a71e95bc03cb0d293e8984140436beae170e95bc04287af65e89841406d18aa0771e95bc04ed944c1e7984140a35fb6f86fe95bc0072d7f19e7984140a331a4d46fe95bc042a154b1e7984140442c071f6fe95bc019987043e7984140",-111.64746577,35.19460547)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: one compact 30x40 ft (9.1x12.2 m) cottage; footprint
    # side projections are shallow low bays, not full cross-gabled wings.
    s.walls(-5.2,3.9,-5.3,6.9,0,3.4)            # main 30x40ft block
    s.roof_gable(-5.2,3.9,-5.3,6.9,3.4,5.6,axis='v',over=0.45)
    s.walls(-6.3,-5.2,-3.2,0.2,0,2.35)          # shallow side bay
    s.roof_shed_u(-6.3,-5.2,-3.2,0.2,2.05,2.55,over=0.22)
    s.walls(3.9,4.9,-2.4,1.6,0,2.35)            # shallow opposite bay
    s.roof_shed_u(3.9,4.9,-2.4,1.6,2.55,2.05,over=0.22)
    return s
def stage2(s):
    F=((-5.2,6.9),(3.9,6.9)); Bk=((3.9,-5.3),(-5.2,-5.3))
    Lf=((-5.2,0.2),(-5.2,6.9)); Rt=((3.9,1.6),(3.9,6.9))
    s.win(F,0.30,1.0,0.25,2.45,'door')          # offset recessed entry
    s.win(F,0.68,0.95,1.0,2.7); s.win(F,0.88,0.8,1.0,2.7)
    s.win(F,0.50,0.7,3.9,4.9)                   # shingle-gable window
    for t in (0.25,0.55,0.85): s.win(Lf,t,0.9,1.0,2.7)
    s.win(Rt,0.5,0.9,1.0,2.7)
    for t in (0.3,0.7): s.win(Bk,t,0.9,1.0,2.7)
    WF=((-6.3,0.2),(-6.3,-3.2)); s.win(WF,0.5,0.8,0.95,2.1)
    EF=((4.9,-2.4),(4.9,1.6)); s.win(EF,0.5,0.8,0.95,2.1)
def stage3(s):
    s.box(-4.2,-1.6,6.9,8.0,0,0.28,mat='trim')  # wood deck porch, canopy removed
    s.steps(((-5.2,8.0),(3.9,8.0)),0.30,w=1.6,top=0.28,n=2)
    s.band(-5.2,3.9,-5.3,6.9,3.15,3.42,mat='trim',off=0.09)  # box cornice
    s.brackets(((-5.2,6.9),(3.9,6.9)),3.15,n=9)  # carved cornice brackets
    s.chimney(-0.6,1.0,4.4,6.3,0.75,mat='wall') # brick chimney in photo
    for u,v in ((-5.2,6.9),(3.9,6.9),(-5.2,-5.3),(3.9,-5.3)):
        for i in range(6):  # segmented brick quoins, not full-height piers
            s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.25+i*0.52,0.62+i*0.52,mat='trim')
    s.band(-5.2,3.9,-5.3,6.9,0,0.45,mat='accent',off=0.06)   # stone foundation

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4/total 5.6 m from 1-story form + photo proportion; Overture height 7.09 rejected as too tall for cottage.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
