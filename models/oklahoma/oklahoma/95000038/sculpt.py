#!/usr/bin/env python3
"""Threatt Filling Station (95000038), Jct. of US 66 and Pottawatomi Rd., SW corner, Luther.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). One-story square native-stone house-type filling station c.1915, beaded mortar, concrete foundation, moderately pitched cross-gabled roof, clapboard gable ends, wide eaves/knee braces, central rear brick chimney, front gable over recessed double doors flanked display windows, diamond side windows, pumps in front.
MATCH: chosen GERS e6acdb42-8d19-46b0-b8a4-05dd45e701af v1 score 115.0 dist 0.0 m area 106.6 m2 name='Threatt Filling Station'. 
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 8.4 x 13.5 m within footprint extents, centre offset (1.5,-0.2) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000038"; NAME="Threatt Filling Station"; GERS="e6acdb42-8d19-46b0-b8a4-05dd45e701af"
ANG=-180; EAVE=4; TOTAL=7.2; W=8.37; D=13.49; UC=1.48; VC=-0.16
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-97.14147909,35.66635407)
FOOTPRINTS=[
 {'gersId': 'e6acdb42-8d19-46b0-b8a4-05dd45e701af', 'version': 1, 'outline': [[-97.1414492, 35.6664165], [-97.1415404, 35.6664143], [-97.1415417, 35.6662977], [-97.1414613, 35.6662945], [-97.1414626, 35.6663195], [-97.1414492, 35.6663195], [-97.1414492, 35.6664165]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e702f2800d4958c0e481c8224dd54140044477ff0e4958c01a0b54104dd541404c21eb040f4958c03473373e49d541409449b2b30d4958c099805f2349d54140db2626b90d4958c0f29716f549d54140e702f2800d4958c0f29716f549d54140e702f2800d4958c0e481c8224dd54140",-97.14147909,35.66635407)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 8.4 x 13.5 m, eave 4 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(3):
        t=(i+0.5)/3
        if abs(t-0.5)>0.01 or 1>2: s.win(F,t,1.0,0.35,3.40,'rect')
    for i in range(3):
        t=(i+0.5)/3
        for fl in range(1): s.win(Lf,t,0.80,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,0.80,fl*4.00+0.55,fl*4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.chimney(U1-W*0.18,VC,EAVE-1,TOTAL+0.9,0.95)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.column(U0+1.2,V1+2.6,0,5.6,0.12,mat='trim'); s.box(U0+0.5,U0+1.9,V1+2.45,V1+2.75,4.4,5.6,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4 m/total 7.2 m from 1 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
