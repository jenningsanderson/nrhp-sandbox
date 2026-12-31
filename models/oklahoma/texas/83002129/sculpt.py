#!/usr/bin/env python3
"""Adams Woodframe Grain Elevator (83002129), N of OK 3, Adams.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1926 Adams Tex-Co wood-frame elevator, corrugated metal siding/roof, ~70 ft high 25 ft square, horizontal support beams 3-4 ft apart to stepped gable roof; east (rail) single door, loading spout, two loft windows stacked; south two single-story sheds (storage double sliding door, larger unloading double swinging door) and boarded loft windows; west like east sans spout; north double sliding unloading door, four windows. Photos: tall stepped headhouse, TEX-CO lettering (not modelled), sheds at base.
MATCH: score20.0 dist20.0 area170.4, nearest<=25m assumptive, identity_held; 18.8x9.8m includes sheds vs 7.6m square core. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.8m at 0deg, v depth 9.8m, centre offset (0,0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002129"; NAME='Adams Woodframe Grain Elevator'; GERS="29e3d90f-4814-4b15-8e7a-1917f06a5e15"
ANG=0; EAVE=14.5; TOTAL=21.3; W=18.8; D=9.8; CU=0; CV=0
WALL=[0.56,0.51,0.44,1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.4, 0.38, 0.34, 1]; TEXTURE="metal"
ANCHOR=(-101.07344355,36.75731835)
FOOTPRINTS=[
 {'gersId': '29e3d90f-4814-4b15-8e7a-1917f06a5e15', 'version': 4, 'outline': [[-101.0735449, 36.7573631], [-101.0735485, 36.7572794], [-101.0733422, 36.7572736], [-101.0733386, 36.7573573], [-101.0735449, 36.7573631]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006812abf5b44459c03dd92846f1604240df8ac404b54459c09e770888ee604240ab9a7ba3b14459c0e50f6157ee60424034226294b14459c085718115f16042406812abf5b44459c03dd92846f1604240",-101.07344355,36.75731835)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-1.7999999999999998,6.8,-4.3,4.3,0,14.5)
    s.roof_gable(-1.7999999999999998,6.8,-4.3,4.3,14.5,16.1,axis='u',over=0.3)
    s.box(-1.0999999999999999,6.1,-3.5,3.5,15.7,19.900000000000002,mat='wall')
    s.roof_gable(-1.0999999999999999,6.1,-3.5,3.5,19.900000000000002,21.3,axis='v',over=0.25)
    # Stage 2
    s.win(((6.8,-4.3),(6.8,4.3)),0.5,1.0,0.05,2.3,'door'); s.win(((6.8,-4.3),(6.8,4.3)),0.5,0.85,11.5,13.0); s.win(((6.8,-4.3),(6.8,4.3)),0.5,0.85,16.5,18.0)
    s.box(6.8,8.4,-0.25,0.25,8.5,9.0,mat='accent')
    s.win(((-1.8,4.3),(-1.8,-4.3)),0.5,2.0,0.05,2.6,'door'); s.win(((6.8,4.3),(-1.8,4.3)),0.5,2.2,0.05,2.8,'door')
    s.box(-9.2,-2.0,-4.6,-0.5,0,3.4,mat='wall'); s.roof_shed_v(-9.2,-2.0,-4.6,-0.5,3.0,3.9)
    s.win(((-9.2,-4.6),(-2.0,-4.6)),0.35,2.2,0.05,2.6,'door'); s.win(((-9.2,-4.6),(-2.0,-4.6)),0.75,1.8,0.05,2.4,'door')
    s.win(((-1.8,-4.3),(6.8,-4.3)),0.5,0.85,11.5,13.0); s.win(((6.8,4.3),(-1.8,4.3)),0.35,0.85,11.5,13.0); s.win(((6.8,4.3),(-1.8,4.3)),0.65,0.85,16.5,18.0)
    # Stage 3
    for h in (2.6,5.2,7.8,10.4): s.band(-1.7999999999999998,6.8,-4.3,4.3,h,h+0.18,mat='accent',off=0.06)
# Stage 5 fix: TEX-CO lettering absent, spout/beams simplified (identity_held unchanged)
    s.box(6.8,7.05,-3.4,3.4,12.2,13.9,mat='accent')
    for i in range(6): s.box(7.05,7.18,-2.9+i*1.05,-2.35+i*1.05,12.55,13.55,mat='trim')
    for i in range(4): s.box(6.8+i*0.55,7.5+i*0.55,-0.42,0.42,8.6-i*0.75,9.25-i*0.75,mat='accent')
    for i in range(5): s.box(6.8,7.15,-3.6+i*1.8,-3.35+i*1.8,0,14.5,mat='accent')
    s.win(((6.8,-4.3),(6.8,4.3)),0.5,1.5,0.05,3.1,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.5m/total 21.3m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
