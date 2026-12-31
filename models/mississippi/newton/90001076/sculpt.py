#!/usr/bin/env python3
"""Alabama and Vicksburg Railroad Depot (90001076), S. Main St., Newton.
Evidence: 1904 one-story two-by-eleven-bay brick depot approx 170x28 ft, brick pilasters dividing bays, granite belt course, gable-on-hip west end and gabled east end, widely overhanging eaves on brackets, exposed purlins and round gable ventilators, corbelled brick cornice, symmetrical west facade, box bay, baggage/freight doors. Photo 1 viewed (west front).
MATCH: score 90.0 point-in-footprint, area 933.7 m2; footprint 64x29.5 m includes platform/canopy, model uses documented 51.8 m length inside it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 90deg, +v toward front (180deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 12, 54, 4.4, 'gable_v')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='90001076'; NAME='Alabama and Vicksburg Railroad Depot'; GERS='be4dd8f0-d335-4ebd-8981-9385b68c686a'
ANG=90; EAVE=4.4; TOTAL=7.2; W=12; D=51.8
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE='brick'  # dark glass
ANCHOR=(-89.1623374,32.3203364)
FOOTPRINTS=[
 {'gersId': 'be4dd8f0-d335-4ebd-8981-9385b68c686a', 'version': 2, 'outline': [[-89.1619974, 32.320334], [-89.1626385, 32.32047], [-89.1626775, 32.3203388], [-89.1620364, 32.3202028], [-89.1619974, 32.320334]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005fc2572a5e4a56c000e65ab40029404083a44fab684a56c0b0ac342905294040e292e34e694a56c0e8d19edc00294040beb0ebcd5e4a56c0370bc567fc2840405fc2572a5e4a56c000e65ab400294040',-89.1623374,32.3203364)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: documented 170 ft (51.8 m) length inside the platform-inclusive
    # footprint; gable-on-hip west end, gabled east end, brick pilasters between
    # eleven bays, granite belt course, bracketed wide eaves, box bay, freight
    # doors at scale, round gable ventilators, dark glass.
    s.walls(-6.0,6.0,-25.9,25.9,0,4.4)
    s.roof_gable(-6.0,6.0,-19.0,25.9,4.4,7.2,axis='v',over=0.7)  # wide bracketed eaves
    s.roof_hip(-6.0,6.0,-25.9,-16.5,4.4,6.7,inset=3.6,over=0.7)  # gable-on-hip west end
    F=((-6.0,25.9),(6.0,25.9)); Bk=((6.0,-25.9),(-6.0,-25.9))
    Lf=((-6.0,-25.9),(-6.0,25.9)); Rt=((6.0,25.9),(6.0,-25.9))
    s.win(F,0.5,1.6,0.15,2.75,"door")
    s.win(F,0.22,1.05,1.1,3.6); s.win(F,0.78,1.05,1.1,3.6)
    s.win(Bk,0.5,1.4,0.15,2.7,"door")
    for i in range(11):
        t=(i+0.5)/11
        if i in (8,9):  # baggage/freight doors at scale, both long sides
            s.win(Lf,t,2.5,0.15,3.45,"door"); s.win(Rt,1-t,2.5,0.15,3.45,"door")
        elif i==5:  # box bay on the platform side
            s.win(Lf,t,1.05,1.1,3.6)
        else:
            s.win(Lf,t,1.05,1.1,3.6); s.win(Rt,1-t,1.05,1.1,3.6)
    s.box(6.0,7.15,-2.6,2.6,0.4,3.35,mat="wall")  # box bay
    s.roof_hip(6.0,7.15,-2.6,2.6,3.35,3.95,inset=0.55,over=0.15)
    s.win(((7.15,-2.6),(7.15,2.6)),0.5,2.6,1.1,3.1)
    for i in range(12):  # brick pilasters dividing the bays
        v=-25.9+51.8*i/11
        s.box(-6.2,-6.0,v-0.28,v+0.28,0,4.4,mat="wall"); s.box(6.0,6.2,v-0.28,v+0.28,0,4.4,mat="wall")
    s.band(-6.0,6.0,-25.9,25.9,1.02,1.32,mat="trim",off=0.1)  # granite belt course
    s.band(-6.0,6.0,-25.9,25.9,4.02,4.4,mat="wall",off=0.12)  # corbelled cornice
    s.brackets(Lf,4.38,n=18); s.brackets(Rt,4.38,n=18)  # eave brackets/purlins
    s.win(F,0.5,0.85,5.15,6.45,"disc"); s.win(Bk,0.5,0.85,4.95,6.15,"disc")  # round ventilators
    s.box(6.0,8.4,-25.9,25.9,0.12,0.42,mat="trim")  # platform
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
