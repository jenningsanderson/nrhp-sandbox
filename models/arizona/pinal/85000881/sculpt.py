#!/usr/bin/env python3
"""Casa Grande Hotel (85000881), 201 W. Main Ave., Casa Grande.
Evidence: Casa Grande/Gould Hotel: originally single-storey double-bay adobe commercial, stuccoed arcade with arches (brackets made into arches) and north/east walls, exposed adobe west, red-tile roof over arcade replacing sleeping porch, low-pitched metal gable main roof concealed east/north by red-tile-trimmed parapet, two-storey cast-concrete stucco addition south end medium gable, eight double-hung windows east facade.
MATCH: score 39.0 at 1.0m margin 11.8; irregular 365m2 footprint modelled as long arcade block + south two-storey addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at 56.1deg, modelled rect fractions (0.02, 0.98, 0.02, 0.98) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="85000881"; NAME="Casa Grande Hotel"; GERS="5031791f-bbd6-4f3c-b11a-f4df9a530be1"
ANG=56.07; EAVE=4.1; TOTAL=8.0
WALL=[0.9, 0.85, 0.75, 1]; ROOF=[0.64, 0.31, 0.21, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-111.75633505,32.87572995)
FOOTPRINTS=[{'gersId': '5031791f-bbd6-4f3c-b11a-f4df9a530be1', 'version': 4, 'outline': [[-111.7563657, 32.8756564], [-111.7562971, 32.8756179], [-111.7561626, 32.875787], [-111.7563323, 32.8758822], [-111.756424, 32.875767], [-111.7563674, 32.8757352], [-111.7563879, 32.8757094], [-111.7563434, 32.8756845], [-111.7563657, 32.8756564]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003c54ae4b68f05bc03c44488215704040d1a3f32b67f05bc06725523f14704040555dd1f764f05bc088a1d5c919704040245a97bf67f05bc003136ee81c704040357a354069f05bc041f50f2219704040adb0cf5268f05bc05ffa4d1718704040c465cba868f05bc05fe6e03e17704040e9e225ee67f05bc09b8e006e167040403c54ae4b68f05bc03c44488215704040",-111.75633505,32.87572995)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-8.35, 14.23, -9.86, 9.19)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.98; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.98
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: red tile only over arcade + parapet trim; main block low
    # metal (trim) gable concealed by parapet; eight east windows; dense arcade.
    ym=c+4.2
    s.walls(a+1.9,b,ym,d,0,EAVE)
    s.roof_gable(a+1.9,b,ym,d,EAVE,5.05,axis='v',over=0.18,mat='accent',gable='wall')
    s.walls(a+1.9,b,ym,d,3.95,4.62,mat='wall')          # concealing parapet
    s.band(a+1.9,b,ym,d,4.42,4.68,mat='roof',off=0.12)  # red-tile parapet trim
    s.walls(a+1.2,b,c,ym,0,6.4)
    s.roof_gable(a+1.2,b,c,ym,6.4,8.0,axis='v',over=0.32,mat='accent',gable='wall')
    s.band(a+1.2,b,c,ym,6.12,6.45,mat='roof',off=0.1)
    s.box(a,a+1.9,c,d,0,0.2,mat='trim')
    front=((a+1.9,d),(b,d))
    for i in range(8): s.win(front,(i+0.5)/8,0.85,1.15,3.35)  # eight east windows
    for t in (0.25,0.5,0.75):
        s.win(((b,ym),(b,d)),t,1.0,1.15,3.35)
        s.win(((b,c),(b,ym)),t,1.0,3.9,5.9); s.win(((b,c),(a+1.2,c)),t,1.0,3.9,5.9)
    # exposed adobe west wall of main block, behind arcade
    s.box(a+1.78,a+1.92,ym,d,0,EAVE,mat='accent')
    for t in (0.25,0.55,0.85): s.win(((a+1.78,d),(a+1.78,ym)),t,1.0,0.3,3.2,'arch')
    # arcade: red-tile shed roof, seven arches, piers between
    s.roof_shed_u(a-0.15,a+2.0,c,d,3.15,3.9,over=0.18,mat='roof')
    for i in range(7):
        t=(i+0.5)/7; s.win(Lf,t,1.25,0.25,3.0,'arch')
    for i in range(8):
        v=c+(d-c)*i/7; s.box(a-0.05,a+0.6,v-0.34,v+0.34,0,3.18,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 8.0m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
