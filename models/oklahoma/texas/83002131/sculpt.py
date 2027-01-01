#!/usr/bin/env python3
"""Baker Woodframe Grain Elevator (83002131), Off U.S. 64, Baker.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1926 Baker Riffe & Gilmore wood-plank elevator, corrugated metal, stepped gable metal roof; east loft two single + larger paired windows, east lean-to shed single door and open unloading entrance; south open bay loading window, single door, two loading spouts, small window at loft base; west loft two windows, gabled covered unloading entrance double swinging doors; north loft window, conveyor tube to two large storage bins behind. Photos viewed.
MATCH: score4.4 dist35.6 area329.6, 23.3x25.8m includes bins/sheds; paired with 83002130, south position converges; identity_held assumptive (>25m), merged bins. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.3m at 0deg, v depth 25.8m, centre offset (0.8,1.2) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002131"; NAME='Baker Woodframe Grain Elevator'; GERS="4e48dc84-7c40-4b24-8e50-55968b81ad35"
ANG=0; EAVE=13.5; TOTAL=20.0; W=23.3; D=25.8; CU=0.8; CV=1.2
WALL=[0.56,0.51,0.44,1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.4, 0.38, 0.34, 1]; TEXTURE="metal"
ANCHOR=(-101.01746568,36.86980667)
FOOTPRINTS=[
 {'gersId': '4e48dc84-7c40-4b24-8e50-55968b81ad35', 'version': 4, 'outline': [[-101.0173252, 36.8697011], [-101.0173248, 36.8698299], [-101.017474, 36.8698302], [-101.0174737, 36.8699341], [-101.0175863, 36.8699343], [-101.0175868, 36.8697905], [-101.0174982, 36.8697903], [-101.0174983, 36.8697775], [-101.0174446, 36.8697774], [-101.0174449, 36.8697014], [-101.0173252, 36.8697011]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000063d927db1b4159c0cae59a5d526f4240395a7ad91b4159c09eca0e96566f4240f1a1444b1e4159c05d099398566f42409182024a1e4159c06d9626005a6f4240e4d64922204159c09615d4015a6f4240d8b56224204159c08def8b4b556f42404a2fc5b01e4159c06370de49556f4240148f30b11e4159c0f8a57ede546f42407a9ff4cf1d4159c063e6a7dd546f4240d9be36d11d4159c088241f60526f424063d927db1b4159c0cae59a5d526f4240",-101.01746568,36.86980667)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-7.3,1.2999999999999998,-4.3,4.3,0,13.5)
    s.roof_gable(-7.3,1.2999999999999998,-4.3,4.3,13.5,15.1,axis='u',over=0.3)
    s.box(-6.6,0.5999999999999999,-3.5,3.5,14.7,18.6,mat='wall')
    s.roof_gable(-6.6,0.5999999999999999,-3.5,3.5,18.6,20.0,axis='v',over=0.25)
    # Stage 2
    s.win(((1.3,-4.3),(1.3,4.3)),0.35,0.85,11.0,12.5); s.win(((1.3,-4.3),(1.3,4.3)),0.65,1.5,11.0,12.5)
    s.win(((-7.3,-4.3),(1.3,-4.3)),0.5,1.2,15.0,16.7,'door'); s.win(((-7.3,-4.3),(1.3,-4.3)),0.5,1.0,0.05,2.3,'door')
    s.box(-4.6,-4.1,-6.0,-4.3,7.5,8.0,mat='accent'); s.box(-2.6,-2.1,-6.0,-4.3,7.5,8.0,mat='accent')
    s.win(((-7.3,4.3),(-7.3,-4.3)),0.35,0.85,11.0,12.5); s.win(((-7.3,4.3),(-7.3,-4.3)),0.65,0.85,11.0,12.5)
    s.box(-10.5,-7.3,-2.2,2.2,0,3.8,mat='wall'); s.roof_gable(-10.5,-7.3,-2.2,2.2,3.8,5.0,axis='u',over=0.2)
    s.win(((-10.5,2.2),(-10.5,-2.2)),0.5,2.2,0.05,2.8,'door')
    s.box(1.3,5.5,-3.5,1.5,0,3.2,mat='wall'); s.roof_shed_u(1.3,5.5,-3.5,1.5,3.8,3.0)
    s.cyl(7.5,7.5,3.2,0,11.0,mat='wall',seg=14); s.cone(7.5,7.5,3.4,11.0,12.6,mat='roof',seg=14)
    s.cyl(7.5,13.5,3.2,0,11.0,mat='wall',seg=14); s.cone(7.5,13.5,3.4,11.0,12.6,mat='roof',seg=14)
    s.box(-3.4,-2.6,4.3,8.5,9.5,10.1,mat='accent')
    # Stage 3
    for h in (2.6,5.2,7.8,10.4): s.band(-7.3,1.2999999999999998,-4.3,4.3,h,h+0.18,mat='accent',off=0.06)
# Stage 5 fix: loading spouts/bays simplified (identity_held unchanged)
    for uu in (-4.35,-2.35):
        for i in range(4): s.box(uu-0.42,uu+0.42,-4.3-i*0.55,-3.6-i*0.55,7.6-i*0.75,8.25-i*0.75,mat='accent')
    s.win(((-7.3,-4.3),(1.3,-4.3)),0.5,2.6,0.05,3.4,'door')
    s.win(((1.3,-4.3),(1.3,4.3)),0.5,2.2,0.05,3.2,'door')
    s.box(-3.6,-2.4,4.3,9.0,9.2,10.4,mat='wall')
    for i in range(6): s.box(-7.0+i*1.6,-6.75+i*1.6,-4.65,-4.3,0,13.5,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 20.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
