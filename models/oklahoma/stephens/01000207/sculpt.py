#!/usr/bin/env python3
"""Simmons, Louis B., House (01000207), 401 N. 9th ST., Duncan.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). c.1922 one-story Spanish Eclectic, 40x62 ft incl. west L projection, flat parapetted castellated roof, stucco walls, strip/multi-light windows west/south/east, red tile pent (visor) roofs, massive east entry porch on heavy octagonal wood columns raised five steps, symmetrical east elevation central entrance, internal central chimney, patio. Photo viewed: low stucco mass, tile pent, strip windows.
MATCH: Score 28.7 dist 11.3 m area 232 m2, margin 28.0 over next; bbox 25.2x10.5 m vs 18.9x12.2 m incl. vault projection; nearest <=25 m assumptive, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -5.2deg, u -14.0..11.2 m, v -5.5..5.0 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="01000207"; NAME="Simmons, Louis B., House"; GERS="cec1775e-cd2f-4490-80f3-3e7bdda3b0e0"
ANG=-5.20; EAVE=3.7; TOTAL=4.6; W=25.2; D=10.5
U0=-14.00; U1=11.24; V0=-5.50; V1=4.96
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-97.95799345,34.50657046)
FOOTPRINTS=[
 {'gersId': 'cec1775e-cd2f-4490-80f3-3e7bdda3b0e0', 'version': 4, 'outline': [[-97.9581457, 34.5065796], [-97.9581244, 34.506578], [-97.9581296, 34.5065308], [-97.9579195, 34.5065149], [-97.957916, 34.5065467], [-97.9578734, 34.5065435], [-97.9578687, 34.5065862], [-97.9579095, 34.5065893], [-97.9579073, 34.506609], [-97.9581404, 34.5066266], [-97.9581457, 34.5065796]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000065935742527d58c00f69af99d7404140fadf00e9517d58c0c16f438cd74041401855d0fe517d58c057355200d6404140d82c978d4e7d58c0e637f17ad54041402b14e97e4e7d58c0c832b385d640414055ad3bcc4d7d58c02d40db6ad64041402c1785b84d7d58c06ecd0cd1d7404140c6c1a5634e7d58c074000eebd740414061866b5a4e7d58c0fc6d4f90d84041407dbe1c2c527d58c04f24f323d940414065935742527d58c00f69af99d7404140",-97.95799345,34.50657046)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: total length constrained to documented 62 ft incl. L
    # projection; flat stucco parapet (red tile only as sloped pent visors),
    # castellations reduced onto a parapet band, openings on wall planes,
    # symmetrical east elevation behind heavy-column entry porch.
    s=UVSculptor(PTS,T,_th)
    A,B=-7.0,7.5                # main block; L proj. -10..-7, porch 7.5..9.7
    F1=((A,V1),(B,V1)); B1=((B,V0),(A,V0)); E=((B,V0),(B,V1))
    LfL=((-10.0,V1-2.5),(-10.0,V0+1.0))
    s.walls(A,B,V0,V1,0,3.7)
    s.box(A+0.25,B-0.25,V0+0.25,V1-0.25,3.7,3.92,mat='wall')  # flat roof, stucco
    s.band(A,B,V0,V1,3.7,4.12,mat='wall',off=0.1)             # parapet band
    s.walls(-10.0,A,V0+1.0,V1-2.5,0,3.3)                      # west L projection
    s.box(-10.0,A,V0+1.0,V1-2.5,3.3,3.55,mat='wall')
    for t in (0.16,0.38,0.62,0.84):                           # strip windows
        s.win(F1,t,1.7,1.35,2.9); s.win(B1,t,1.7,1.35,2.9)
    s.win(E,0.5,1.35,0.55,2.95,'door')                        # symmetrical east front
    s.win(E,0.18,1.55,1.35,2.9); s.win(E,0.82,1.55,1.35,2.9)
    s.win(LfL,0.5,1.5,1.35,2.9)
    for u in [A+0.7+i*1.85 for i in range(8)]:                 # castellations on parapet
        s.box(u,u+0.95,V1-0.22,V1+0.1,4.12,4.48,mat='wall')
        s.box(u,u+0.95,V0-0.1,V0+0.22,4.12,4.48,mat='wall')
    # red-tile pent (visor) roofs, sloped and wall-supported
    s.roof_shed_v(A,B,V1,V1+0.85,3.42,3.12,over=0.02)
    s.roof_shed_v(A,B,V0-0.85,V0,3.12,3.42,over=0.02)
    s.roof_shed_u(B,9.7,V0+1.4,V1-1.4,3.35,3.02,over=0.02)    # entry porch tile roof
    s.box(B,9.7,V0+1.4,V1-1.4,0,0.55,mat='trim')              # raised porch deck
    for v in (V0+2.0,V1-2.0): s.column(9.25,v,0.55,3.05,0.32)  # heavy columns
    s.chimney(0.25,0,3.85,5.0,0.85,mat='wall')                # internal central chimney
    s.steps(E,0.5,w=2.6,top=0.55,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 4.6m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
