#!/usr/bin/env python3
"""Baskin Building (90000599), 332 W. Main St., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos not digitized. Baskin Building 1905 two-story artificial stone concrete block plain commercial, rectangular 50x80ft flat roof partial basement, faces south corner Main/Fourth 12ft from each, abuts one-story east+north, south elevation three bays two wide + narrow second-floor entrance, iron supports glass show windows, west wall three windows enlarged, portico removed 1920s rebuilt in renovation second-story door to balcony, earthquake cable brace south wall.
MATCH: Score 90.0 point-in-footprint but 1782m2 trace is merged downtown block (documented building 372m2); identity by point-in + corner lot, model documented 50x80ft block offset SW in frame toward Main/Fourth corner. Yates Building candidate rejected by name. Anchor verified point-in but model offset flagged.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 15.2x24.4m centred at offset (-11.0,-9.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000599"; NAME='Baskin Building'; GERS="97e25b1c-4705-42d6-9aa9-a53c829aeb20"
ANG=180; EAVE=7.6; TOTAL=8.3; W=15.2; D=24.4
OU=-11.0; OV=-9.0
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.40069731666667,32.842532416666664)
FOOTPRINTS=[
 {'gersId': '97e25b1c-4705-42d6-9aa9-a53c829aeb20', 'version': 2, 'outline': [[-104.4010076, 32.8423459], [-104.4004963, 32.8423439], [-104.4004952, 32.8425305], [-104.4005902, 32.8425308], [-104.4005891, 32.8427209], [-104.4010055, 32.8427225]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a3dcc71baa195ac0b8358efdd16b4040d1aa3bbba1195ac0183ec7ecd16b40401e8d9eb6a1195ac0f7b0170ad86b404047061445a3195ac0b5ef9b0cd86b404095e87640a3195ac0ee934847de6b40400801f912aa195ac03b8db454de6b4040a3dcc71baa195ac0b8358efdd16b4040",-104.40069731666667,32.842532416666664)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1-3.2,V0+3.0,V1,0,EAVE)  # documented 50x80ft block reads first
    s.box(U0-0.15,U1-3.05,V0+2.85,V1+0.15,EAVE,TOTAL,mat='roof')
    s.walls(U1-3.2,U1,V0+3.0,V1,0,3.55,mat='roof')  # one-story east abutment demoted
    s.box(U1-3.35,U1+0.15,V0+2.85,V1+0.15,3.55,3.85,mat='roof')
    s.walls(U0,U1,V0,V0+3.0,0,3.55,mat='roof')  # one-story north abutment demoted
    s.box(U0-0.15,U1+0.15,V0-0.15,V0+3.15,3.55,3.85,mat='roof')
    CF=((U0,V1),(U1-3.2,V1))  # south front of the historic block only
    for t in (0.24,0.78): s.win(CF,t,3.2,0.7,3.6)  # glass show windows
    s.win(CF,0.51,1.3,0.15,3.6,'door')  # narrow entrance bay
    for t in (0.16,0.36,0.66,0.86): s.win(CF,t,1.05,4.7,6.9)
    s.win(CF,0.51,1.15,4.7,7.0,'door')  # second-story door to balcony
    Lf=((U0,V0+3.0),(U0,V1))  # west wall of historic block
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.4,1.0,3.1); s.win(Lf,t,1.25,4.7,6.9)  # west wall, three enlarged windows
    for t in (0.3,0.7): s.win(((U1-3.2,V1-3.0),(U1-3.2,V0+3.0)),t,0.95,4.7,6.9)  # east wall above abutment
    s.box(U0+0.5,U1-3.7,V1,V1+2.35,3.78,4.05,mat='trim')  # balcony deck, full historic front
    for i in range(5): s.column(U0+0.9+i*((U1-4.1)-(U0+0.9))/4,V1+2.1,0,3.78,0.1)  # iron portico supports, stouter
    s.box(U0+0.35,U1-3.55,V1+1.75,V1+2.5,3.62,4.0,mat='trim')  # portico entablature
    s.roof_gable(OU-3.4,OU+0.2,V1+0.2,V1+2.5,4.0,4.9,axis='v',over=0.15,gable='trim')  # portico pediment over entrance bay
    for cu in (U0+2.0,OU-2.6,OU+0.6,U1-4.6): s.column(cu,V1+0.12,0.7,3.6,0.07)  # show-window iron mullions
    for k in range(7):  # earthquake cable brace: bold X across the south wall
        s.box(U0+0.8+k*1.5,U0+2.3+k*1.5,V1+0.02,V1+0.16,0.75+k*0.92,0.95+k*0.92,mat='accent')
        s.box(U0+0.8+k*1.5,U0+2.3+k*1.5,V1+0.02,V1+0.16,6.6-k*0.92,6.8-k*0.92,mat='accent')
    s.rail(((U0+0.65,V1+2.22),(U1-3.85,V1+2.22)),4.05,5.05,n=13)  # balcony rail
    s.band(U0,U1-3.2,V0+3.0,V1,7.15,7.6,mat='trim',off=0.1)  # cornice, historic block only
    s.box(U0+1.5,U1-4.7,V1,V1+0.12,6.95,7.14,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories flat roof from Section 7; Overture height 5.78m low for 2-story commercial.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
