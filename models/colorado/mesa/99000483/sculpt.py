#!/usr/bin/env python3
"""Pipe Line School (99000483), 101 16.5 S Rd., Glade Park, Colorado.
Evidence: Section 7 + Photo 1 viewed: Pipe Line School one-story wood drop siding white tan trim classroom 63x24ft central hipped vestibule east, hipped brown asphalt wide eaves rafter tails, five windows each side entry, high west windows.
MATCH: assumptive nearest score21 dist19m 187m2 vs documented 153m2+vestibule; flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -86.2deg, W=19.8m D=10.7m centred CU=0.02 CV=-1.77 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99000483"; NAME='Pipe Line School'; GERS="454a0469-18a8-4c74-948d-b7698c6bab67"
ANG=-86.2; EAVE=3.8; TOTAL=6.2; W=19.8; D=10.7; CU=0.02; CV=-1.77
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.5, 0.42, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-108.7412843875,38.9971212)
FOOTPRINTS=[
 {'gersId': '454a0469-18a8-4c74-948d-b7698c6bab67', 'version': 1, 'outline': [[-108.7412714, 38.9972114], [-108.7413743, 38.9972062], [-108.7413592, 38.9970274], [-108.7412564, 38.9970326], [-108.741262, 38.9970995], [-108.741241, 38.9971005], [-108.7412449, 38.9971465], [-108.7412659, 38.9971455], [-108.7412714, 38.9972114]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000731D99FD702F5BC06419879FA47F4340132631AD722F5BC0292FE873A47F4340AEA5DB6D722F5BC0A31B06989E7F4340D8FCAEBE702F5BC0DE05A5C39E7F434020F12BD6702F5BC0D1ADD7F4A07F4340145D177E702F5BC0A2293BFDA07F4340EAF4728E702F5BC012691B7FA27F4340F68887E6702F5BC042EDB776A27F4340731D99FD702F5BC06419879FA47F4340",-108.7412843875,38.9971212)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.4,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=1
    for i,(h0,h1) in enumerate([(0.9, 3.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-1.9,CU+1.9,CV+D2,CV+D2+1.8,0,3.4,mat='wall')
    s.roof_hip(CU-1.9,CU+1.9,CV+D2,CV+D2+1.8,3.4,4.8,1.2,over=0.25)
    s.steps(F,0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story school form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
