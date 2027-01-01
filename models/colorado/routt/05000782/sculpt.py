#!/usr/bin/env python3
"""Crawford House (05000782), 1184 Crawford Ave., Steamboat Springs, Colorado.
Evidence: Section 7 + Photo 1 south facade viewed: 1892-94 rectangular 32x38ft 2.5-story Romanesque Revival, cut native blond sandstone ashlar both stories, belt courses, hipped standing-seam metal roof, hipped dormers S/W/E + shed dormer N, red brick ridge chimney, c.1920 full-width porch with pediment/columns, arched entry, 1930s 1-story rear addition.
MATCH: score38.1 dist1.9m margin7.5; footprint 322m2/19.7x25.1m is oversize vs 32x38ft house (113m2) — likely merged house+porch+addition/adjacent; chosen as nearest, flagged oversize.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.3deg, W=19.7m D=25.1m centred CU=-3.31 CV=-0.56 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05000782"; NAME='Crawford House'; GERS="22eb7696-f936-403a-a3f1-a85031e859c8"
ANG=-0.3; EAVE=6.8; TOTAL=10.2; W=19.7; D=25.1; CU=-3.31; CV=-0.56
WALL=[0.74, 0.62, 0.46, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='stone'
ANCHOR=(-106.83731645,40.49083871666667)
FOOTPRINTS=[
 {'gersId': '22eb7696-f936-403a-a3f1-a85031e859c8', 'version': 1, 'outline': [[-106.8372526, 40.49072], [-106.8372524, 40.4907431], [-106.83724, 40.490743], [-106.8372392, 40.4908561], [-106.8372691, 40.4908562], [-106.837269, 40.4908702], [-106.8372403, 40.49087], [-106.8372397, 40.4909406], [-106.837344, 40.490941], [-106.8373439, 40.4909472], [-106.837471, 40.4909478], [-106.8374715, 40.490871], [-106.8373085, 40.4908703], [-106.8373086, 40.4908564], [-106.8373639, 40.4908566], [-106.8373647, 40.4907435], [-106.8373588, 40.4907435], [-106.8373589, 40.4907204], [-106.8372526, 40.49072]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000006CDFED8B95B55AC01FBFB7E9CF3E4440D71F178B95B55AC06C9E7EABD03E4440CBB9145795B55AC0D7DEA7AAD03E444078BBB95395B55AC06445685FD43E4440E39C22D195B55AC0F9043F60D43E4440193DB7D095B55AC05ECAAFD5D43E44402BD9565895B55AC0344B02D4D43E44406C9AD25595B55AC0AAA33E24D73E44401EE0490B97B55AC0FDA19927D73E44405380DE0A97B55AC009089C5BD73E44404C16F71F99B55AC08685A460D73E444041F50F2299B55AC004C765DCD43E44406C0A647696B55AC0F28986D6D43E4440366ACF7696B55AC02284EC61D43E44407756C15E97B55AC04C039A63D43E4440CA541C6297B55AC0BF9CD9AED03E444024415D4997B55AC0BF9CD9AED03E4440EEA0C84997B55AC072BD12EDCF3E44406CDFED8B95B55AC01FBFB7E9CF3E4440",-106.83731645,40.49083871666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,4.0,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.85), (4.4, 6.25)]):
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
    s.dormer(CU,CV+D2-2.2,'S',7.4,w=2.6,h=1.7,depth=2.0)
    s.chimney(CU,CV,9.2,11.0,0.8)
    s.box(CU-W2+0.5,CU+W2-0.5,CV+D2,CV+D2+2.4,3.1,3.35,mat='roof')
    for u in (CU-W2+1.0,CU-2.0,CU+2.0,CU+W2-1.0): s.column(u,CV+D2+2.1,0.4,3.1,0.13)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5-story stone house/photo; hip ridge above dormers.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
