#!/usr/bin/env python3
"""Harvey Hotel (87002219), 408 W. Coal Ave., Gallup.
Evidence: 1928 two-story flat-roof Decorative Brick facade/Stone Commercial side walls, blond brick stepped dentil parapet, five evenly spaced upper front windows segmental arches, storefront below, entry up four steps east end, stone side walls evenly spaced 1/1 windows, brick chimney NE corner. Photo viewed.
MATCH: reassigned: nearest 105m2 fragment (2.8m) too small for 5-bay hotel; 'Old Hotel' 668m2 at 17.4m likely merged; chosen 316m2 footprint 6.7m from point fits front/side proportions - provisional. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15m at -160deg, v depth 20m, front facade at +v, centre offset (1.5,2.0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002219"; NAME='Harvey Hotel'; GERS="2992609b-b819-4525-bce7-359d0542970d"
ANG=-160; EAVE=8.0; TOTAL=9.0; W=15; D=20; CU=1.5; CV=2.0
WALL=[0.84, 0.69, 0.47, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.13, 0.11, 1]; TEXTURE='brick'
ANCHOR=(-108.74553835,35.5266219)
FOOTPRINTS=[
 {'gersId': '2992609b-b819-4525-bce7-359d0542970d', 'version': 1, 'outline': [[-108.7454962, 35.5267308], [-108.7456564, 35.5266836], [-108.7455805, 35.526513], [-108.7454203, 35.5265602], [-108.7454962, 35.5267308]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000b592b135b62f5bc0e1e533ea6bc3414066039fd5b82f5bc076ab425e6ac3414043024697b72f5bc09df529c764c34140929158f7b42f5bc007301b5366c34140b592b135b62f5bc0e1e533ea6bc34140',-108.74553835,35.5266219)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): single storefront + raised east entry with steps/canopy replacing four bays, HOTEL blade sign with letter bars/bracket, stone side-wall overlays, stepped dentil parapet
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL-0.25,mat='wall')
    for i,h in enumerate((8.75,9.35,8.75)):  # stepped dentil parapet
        s.box(U0+i*W/3,U0+(i+1)*W/3,V1-0.3,V1+0.14,TOTAL-0.25,h,mat='wall')
    for i in range(12):
        u=U0+0.6+i*(W-1.2)/11; s.box(u-0.15,u+0.15,V1-0.02,V1+0.28,7.55,7.92,mat='trim')
    for t in (0.13,0.31,0.5,0.69,0.87): s.win(F,t,1.2,5.0,7.25,'arch')  # five upper front
    # stone side walls (overlay panels) with evenly spaced windows
    s.box(U0-0.14,U0,V0,V1,0,EAVE,mat='trim'); s.box(U1,U1+0.14,V0,V1,0,EAVE,mat='trim')
    for seg in (((U0-0.14,V0),(U0-0.14,V1)),((U1+0.14,V1),(U1+0.14,V0))):
        for t in (0.25,0.52,0.79): s.win(seg,t,1.0,5.0,7.1,'rect'); s.win(seg,t,1.0,1.15,3.3,'rect')
    # SINGLE storefront + raised east entry (not four bays)
    s.win(F,0.34,6.4,0.55,3.35,'rect'); s.win(F,0.34,6.4,3.48,3.95,'rect')
    s.box(U0+1.6,U0+8.6,V1,V1+0.15,0,0.55,mat='trim')
    s.win(F,0.86,1.7,0.75,3.55,'door')
    s.steps(F,0.86,w=2.4,top=0.75,n=4)
    s.roof_shed_v(U1-3.1,U1-0.2,V1-0.1,V1+1.5,4.35,3.9,over=0.08,mat='roof')  # entry canopy
    # HOTEL blade sign: panel + letter bars + bracket, offset from windows
    SX=U1-0.55  # blade sign at east end, clear of upper windows
    s.box(SX-0.13,SX+0.13,V1,V1+1.6,4.9,7.4,mat='trim')
    for i in range(5): s.box(SX+0.13,SX+0.21,V1+0.28,V1+1.32,5.18+i*0.46,5.46+i*0.46,mat='accent')
    s.box(SX-0.06,SX+0.06,V1-0.5,V1+0.55,7.15,7.3,mat='accent')
    s.chimney(U1-1.1,V0+1.6,7.6,10.3,0.85,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 9.0m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
