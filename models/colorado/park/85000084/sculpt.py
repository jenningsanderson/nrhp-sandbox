#!/usr/bin/env python3
"""Glenisle (85000084), Off US Hwy 285, Bailey, Colorado.
Evidence: Nomination + Photo 1 viewed: Glenisle rustic resort lodgepole/spruce log posts beams, three-story round tower conical roof NW, massive stone chimney, shed veranda wraps elevations, vertical split-log lower walls painted shingles above, diamond casements.
MATCH: assumptive nearest score31 dist9m 152m2; named resort candidate farther/larger flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 34.0deg, W=14.2m D=11.9m centred CU=-0.87 CV=0.8 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000084"; NAME='Glenisle'; GERS="cf80609b-4b7d-48f1-907d-22ffde3a7f57"
ANG=34.0; EAVE=9.0; TOTAL=12.0; W=14.2; D=11.9; CU=-0.87; CV=0.8
WALL=[0.56, 0.44, 0.34, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.62, 0.56, 0.5, 1]; TEXTURE='log'
ANCHOR=(-105.50043286666666,39.409427)
FOOTPRINTS=[
 {'gersId': 'cf80609b-4b7d-48f1-907d-22ffde3a7f57', 'version': 4, 'outline': [[-105.5004752, 39.4093487], [-105.5003827, 39.4093972], [-105.5004059, 39.4094236], [-105.5003626, 39.4094464], [-105.5004175, 39.4095087], [-105.5005533, 39.4094374], [-105.5004752, 39.4093487]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000611D22C907605AC07F94C78965B44340FDFE284506605AC07889A02067B443406ECE77A606605AC0F41A16FE67B443400FC9DAF005605AC083BB58BD68B4434026361FD706605AC0B8F6F4C76AB44340EA59B51009605AC03061D97168B44340611D22C907605AC07F94C78965B44340",-105.50043286666666,39.409427)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.6,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.45), (4.0, 5.45), (7.0, 8.45)]):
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
    s.cyl(CU-W2+3.0,CV+D2-3.0,3.0,0,10.2); s.cone(CU-W2+3.0,CV+D2-3.0,3.5,10.2,13.4)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.6,4.2,4.5,mat='roof')
    for u in (CU-W2+0.6,CU,CU+W2-0.6): s.column(u,CV+D2+2.3,0.6,4.2,0.16)
    s.chimney(CU-W2+5.6,CV+D2-3.0,8.0,12.8,1.1,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 6.21m below 3-story eave; form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
