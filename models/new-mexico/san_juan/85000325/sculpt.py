#!/usr/bin/env python3
"""Aztec Motor Company Building (85000325), 301 S. Main, Aztec.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed. Aztec Motor Co. 301 S. Main c.1906, intact single-story Decorative Brick commercial, stone foundation, common bond brick, original fixed store windows with transom, door with sidelights, single side door with sidelight + splayed segmental arch projecting cap, decorative brick cornice, across Main from American Hotel. Photo: wide storefront glass left, sign band, parapet, lower annex right.
MATCH: Assumptive nearest <=25m: 250m2 footprint 14.7m west of point, west side of Main St opposite American Hotel (300 S. Main) as documented; score 25.3, road evidence Main St. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at -110deg, v outward to front (+v = front);
model envelope 16.0x13.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000325"; NAME='Aztec Motor Company Building'; GERS="f38dfd24-c136-49b0-b0e9-8035d96f96a2"
ANG=-110; EAVE=4.6; TOTAL=5.4; W=16.0; D=13.5
OU=0.0; OV=0.0
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-108.00000435000001,36.8187986)
FOOTPRINTS=[
 {'gersId': 'f38dfd24-c136-49b0-b0e9-8035d96f96a2', 'version': 1, 'outline': [[-108.0000794, 36.8188779], [-108.0000928, 36.8187287], [-107.9999293, 36.8187193], [-107.9999159, 36.8188685]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d019074d01005bc065f5b3fdd0684240c43d3b8501005bc0f7651f1acc684240fb7376d7feff5ac0500d45cbcb6842400750429ffeff5ac0bf9cd9aed0684240d019074d01005bc065f5b3fdd0684240",-108.00000435000001,36.8187986)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat='roof')
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,2.2,0.7,3.3); s.win(F,t,2.2,3.45,4.05)
    s.win(F,0.5,1.5,0.15,3.3,'door')
    s.win(Rt,0.82,1.1,0.15,3.0,'door')
    for t in (0.3,0.6): s.win(Bk,t,1.0,1.4,3.2,'arch')
    s.band(U0,U1,V0,V1,4.15,4.6,mat='trim',off=0.1)
    s.box(U0+1.0,U1-1.0,V1,V1+0.12,3.55,4.15,mat='accent')
    s.band(U0,U1,V0,V1,0,0.45,mat='trim',off=0.06)
    s.steps(F,0.5,w=2.2,top=0.25,n=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Single story + parapet from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
