#!/usr/bin/env python3
"""Baker Woodframe Elevator (83002130), SR 2847, Baker.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1926 Baker Kimber Milling wood-frame elevator, metal siding, stepped gable roof, horizontal support beams 3-4 ft apart; south unloading doors missing, loft single windows south/east/north, west loft loading bay, west single ground door, north double-door supply shed + double-door unloading entry. Photos viewed.
MATCH: score11.1 dist28.9 area152.9, 8.7x23.8m long footprint includes shed/unloading run; paired with 83002131 south elevator, relative north/south positions converge; identity_held assumptive (>25m). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.7m at 0deg, v depth 23.8m, centre offset (-0.5,0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002130"; NAME='Baker Woodframe Elevator'; GERS="423ced87-5edd-4dd2-bffc-3c8dd49ff2e7"
ANG=0; EAVE=13.0; TOTAL=19.0; W=8.7; D=23.8; CU=-0.5; CV=0
WALL=[0.56,0.51,0.44,1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.4, 0.38, 0.34, 1]; TEXTURE="metal"
ANCHOR=(-101.01821897,36.87062592)
FOOTPRINTS=[
 {'gersId': '423ced87-5edd-4dd2-bffc-3c8dd49ff2e7', 'version': 4, 'outline': [[-101.0182181, 36.8705184], [-101.0182161, 36.8705814], [-101.0181786, 36.8705807], [-101.0181758, 36.8706699], [-101.0182116, 36.8706706], [-101.0182096, 36.8707328], [-101.0182676, 36.870734], [-101.0182744, 36.8705196], [-101.0182181, 36.8705184]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007fec3f7c2a4159c07b489d256d6f4240af70dc732a4159c0c1c018366f6f42402c1f93d6294159c0af8339306f6f424008a5d4ca294159c0490e7d1c726f42401a9afc602a4159c05a4b5c22726f42404a1e99582a4159c0fac6212c746f4240e424de4b2b4159c0f4c13236746f4240a89663682b4159c07543ae2f6d6f42407fec3f7c2a4159c07b489d256d6f4240",-101.01821897,36.87062592)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-4.1,4.1,2.4000000000000004,10.6,0,13.0)
    s.roof_gable(-4.1,4.1,2.4000000000000004,10.6,13.0,14.6,axis='u',over=0.3)
    s.box(-3.3999999999999995,3.3999999999999995,3.2,9.799999999999999,14.2,17.6,mat='wall')
    s.roof_gable(-3.3999999999999995,3.3999999999999995,3.2,9.799999999999999,17.6,19.0,axis='v',over=0.25)
    # Stage 2
    s.win(((4.1,2.4),(4.1,10.6)),0.5,0.85,10.5,12.0); s.win(((4.1,10.6),(-4.1,10.6)),0.5,0.85,10.5,12.0)
    s.win(((-4.1,2.4),(4.1,2.4)),0.5,0.85,10.5,12.0); s.win(((-4.1,10.6),(-4.1,2.4)),0.5,1.2,14.5,16.2,'door')
    s.win(((-4.1,10.6),(-4.1,2.4)),0.5,1.0,0.05,2.3,'door')
    s.box(-3.6,3.6,-11.5,2.4,0,3.6,mat='wall'); s.roof_shed_v(-3.6,3.6,-11.5,2.4,3.2,4.1)
    s.win(((-3.6,-11.5),(3.6,-11.5)),0.5,2.4,0.05,2.8,'door'); s.win(((4.1,10.6),(-4.1,10.6)),0.3,2.0,0.05,2.6,'door')
    # Stage 3
    for h in (2.6,5.2,7.8,10.4): s.band(-4.1,4.1,2.4000000000000004,10.6,h,h+0.18,mat='accent',off=0.06)
# Stage 5 fix: loft windows/loading bay simplified (identity_held unchanged)
    for seg in (((4.1,2.4),(4.1,10.6)),((-4.1,10.6),(-4.1,2.4))):
        s.win(seg,0.3,1.15,10.3,12.3); s.win(seg,0.7,1.15,10.3,12.3); s.win(seg,0.5,1.3,14.3,16.5,'door')
    s.win(((-3.6,-11.5),(3.6,-11.5)),0.5,3.4,0.05,3.4,'door')
    for i in range(4): s.box(-0.42,0.42,10.6+i*0.55,11.3+i*0.55,8.2-i*0.75,8.85-i*0.75,mat='accent')
    for i in range(5): s.box(-3.8+i*1.9,-3.55+i*1.9,10.6,10.95,0,13.0,mat='accent')
    s.box(-3.4,3.4,10.6,10.85,11.9,13.0,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 19.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
