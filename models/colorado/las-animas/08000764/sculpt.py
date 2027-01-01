#!/usr/bin/env python3
"""Pleasant Valley School (08000764), Co. Rd. 143 just S. of US Hwy 160, Branson, Colorado.
Evidence: Section 7 + Photo 1 viewed: one-story rectangular stone WPA school hipped roof (less common), windows grouped south, undivided interior, isolated prairie, chimney.
MATCH: score90 point-in only candidate; 130m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.0deg, W=15.2m D=8.5m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08000764"; NAME='Pleasant Valley School'; GERS="3d513f88-ae92-4994-9a99-7d159b2349aa"
ANG=1.0; EAVE=3.4; TOTAL=5.6; W=15.2; D=8.5; CU=0.0; CV=-0.0
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.5, 0.52, 0.5, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='sandstone'
ANCHOR=(-103.85072485,37.16153445)
FOOTPRINTS=[
 {'gersId': '3d513f88-ae92-4994-9a99-7d159b2349aa', 'version': 4, 'outline': [[-103.8506382, 37.1614972], [-103.8506399, 37.1615742], [-103.8508115, 37.1615717], [-103.8508098, 37.1614947], [-103.8506382, 37.1614972]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009D6E34DB70F659C0A232B4F0AB9442400ECB55E270F659C04D70A076AE944240E3E313B273F659C0C5BAA761AE9442407187F2AA73F659C0197DBBDBAB9442409D6E34DB70F659C0A232B4F0AB944240",-103.85072485,37.16153445)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 2.85)]):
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
    s.chimney(CU+W2-2,CV,4.6,6.6,0.6)
    s.steps(F,0.5,w=2.2,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story school form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
