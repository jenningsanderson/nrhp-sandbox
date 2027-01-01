#!/usr/bin/env python3
"""Hayden Rooming House (99001144), 295 S. Poplar St., Hayden, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1910 2.5-story ornamental concrete block rooming house, rock-faced block walls plain block foundation, central hipped roof four intersecting gables decorative wood-shingle gable ends, standing-seam metal roof, small widow walk at peak, full-width front porch, white wood windows, faces east Poplar St.
MATCH: score37.5 dist2.5m margin9.6; 76m2/9.4x8.0m house footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.7deg, W=9.4m D=8.0m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99001144"; NAME='Hayden Rooming House'; GERS="e1ad908d-d40c-491d-951b-f3224fd1ca89"
ANG=-0.7; EAVE=6.6; TOTAL=9.8; W=9.4; D=8.0; CU=-0.0; CV=0.0
WALL=[0.72, 0.68, 0.62, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='concrete-block'
ANCHOR=(-107.25921847500001,40.49212695)
FOOTPRINTS=[
 {'gersId': 'e1ad908d-d40c-491d-951b-f3224fd1ca89', 'version': 4, 'outline': [[-107.2592735, 40.4921638], [-107.2592747, 40.4920911], [-107.2591634, 40.4920901], [-107.2591623, 40.4921628], [-107.2592735, 40.4921638]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000CCEE0EF97D05AC036A33039FF3E4440894BE9F497D05AC08B9356D7FC3E44407ED4152296D05AC0BA17F3CEFC3E4440CBB6781D96D05AC06627CD30FF3E44400CCEE0EF97D05AC036A33039FF3E4440",-107.25921847500001,40.49212695)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,2.6,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.75), (4.3, 6.05)]):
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
    s.dormer(CU,CV+D2-1.8,'S',6.9,w=2.2,h=1.8,depth=1.8)
    s.box(CU-0.9,CU+0.9,CV-0.9,CV+0.9,9.5,9.85,mat='trim')
    s.box(CU-W2+0.3,CU+W2-0.3,CV+D2,CV+D2+2.0,3.0,3.25,mat='roof')
    for u in (CU-W2+0.7,CU,CU+W2-0.7): s.column(u,CV+D2+1.8,0.4,3.0,0.12)
    s.steps(F,0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 2.80m is one-story, rejected; 2.5-story form/photo eave 6.6 total 9.8.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
