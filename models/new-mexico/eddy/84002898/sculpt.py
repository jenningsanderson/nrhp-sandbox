#!/usr/bin/env python3
"""Baskin, William, House (84002898), 811 W. Quay Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (rear + looking south). William Baskin House square two-story hipped artificial stone hipped-box, Doric porch across first facade wooden columns denticulated entablature, asymmetrical fenestration offset double-hung single-pane, rock-face blocks, smooth lintels/sills, rear service building + lean-to excluded, asbestos shingle roof, painted blue.
MATCH: Assumptive nearest <=25m: 172m2 ML footprint 7.3m south of point, south side W. Quay Ave odd address front north (road evidence); score 32.7. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 13.5x12.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002898"; NAME='Baskin, William, House'; GERS="b42e6f81-b484-4516-8d64-6a6ef80eefab"
ANG=0; EAVE=6.7; TOTAL=9.0; W=13.5; D=12.5
OU=0.0; OV=0.0
WALL=[0.52, 0.58, 0.66, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.40703205,32.84083916666667)
FOOTPRINTS=[
 {'gersId': 'b42e6f81-b484-4516-8d64-6a6ef80eefab', 'version': 4, 'outline': [[-104.407124, 32.8407775], [-104.406959, 32.8407737], [-104.4069566, 32.8408445], [-104.4070172, 32.8408459], [-104.4070155, 32.8408955], [-104.40712, 32.8408979]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ab5ad2510e1a5ac038dbdc989e6b404006f4c29d0b1a5ac0206bfc789e6b40400cf9b1930b1a5ac0c042e6caa06b404035bade910c1a5ac0e3bca4d6a06b4040c45dbd8a0c1a5ac042edb776a26b40400b630b410e1a5ac036e3d98aa26b4040ab5ad2510e1a5ac038dbdc989e6b4040",-104.40703205,32.84083916666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0+1.8,V1-1.9,0,EAVE)
    s.roof_hip(U0,U1,V0+1.8,V1-1.9,EAVE,TOTAL,3.0,over=0.5)
    s.box(U0,U1,V1-1.9,V1,0,0.4,mat='trim')  # open Doric porch floor (was solid)
    CF=((U0,V1-1.9),(U1,V1-1.9))
    s.win(CF,0.36,1.2,0.2,2.9,'door')
    for t in (0.14,0.62,0.86): s.win(CF,t,1.0,1.05,2.9)
    for t in (0.22,0.5,0.78): s.win(CF,t,1.0,4.3,6.2)
    for t in (0.3,0.68):
        s.win(Lf,t,1.0,1.05,2.9); s.win(Lf,t,1.0,4.3,6.2)
        s.win(Rt,t,1.0,4.3,6.2); s.win(Bk,t,1.0,4.3,6.2)
    for i in range(5): s.column(U0+0.8+i*(W-1.6)/4,V1-0.35,0.4,3.2,0.16)  # wooden Doric columns
    s.rail(((U0+0.5,V1-0.32),(U1-0.5,V1-0.32)),0.45,1.2,n=13)
    s.box(U0-0.15,U1+0.15,V1-2.05,V1+0.15,3.2,3.6,mat='trim')
    s.brackets(F,3.2,n=11)
    s.chimney(OU+2.5,OV,8.0,9.5,0.65,mat='wall')
    s.steps(F,0.36,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories + hip from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
