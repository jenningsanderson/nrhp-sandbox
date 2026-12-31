#!/usr/bin/env python3
"""White Cafe (87002212), 100 W. Sixth-sixth Ave., Gallup.
Evidence: c.1928 two-story corner Decorative Brick, flat roof, blond brick with dark-red glazed brick parapet cap/dentil row/arches/soldier sills, geometric designs between floors, corner entrance, painted CAFE signs north/east. Photo viewed.
MATCH: nearest 6.5m (score 33.5) but footprint is merged downtown block (3492m2); cafe portion modelled at NRHP point end of block, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 28m at 20deg, v depth 20m, front facade at +v, centre offset (30,-2).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002212"; NAME='White Cafe'; GERS="95ea333f-9dfd-4c30-b091-635ff2261286"
ANG=20; EAVE=8.2; TOTAL=9.2; W=13; D=16; CU=37.5; CV=-2
WALL=[0.84, 0.69, 0.47, 1]; ROOF=[0.4, 0.17, 0.14, 1]; ACCENT=[0.16, 0.13, 0.11, 1]; TEXTURE='brick'
ANCHOR=(-108.7421255,35.52796922)
FOOTPRINTS=[
 {'gersId': '95ea333f-9dfd-4c30-b091-635ff2261286', 'version': 2, 'outline': [[-108.7416789, 35.5282729], [-108.7427072, 35.5279565], [-108.7425721, 35.5276656], [-108.7415438, 35.5279819], [-108.7416789, 35.5282729]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000087e8c6aa772f5bc0796e46729ec341403da0c783882f5bc0f69a1e1494c34140031b214d862f5bc0b39cdf8b8ac341404d632074752f5bc0a2b030e994c3414087e8c6aa772f5bc0796e46729ec34140',-108.7421255,35.52796922)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): narrowed to corner cafe with chamfered corner entrance, dark windows (solid-red fixed), glazed-brick cap/dentils/geometric tiles in roof-red, CAFE painted panel + bracketed blade sign, party/rear rows removed
    s=UVSculptor(PTS,T,_th)
    # narrow corner cafe (not 28m/7-bay block); chamfered corner entrance
    s.prism([(U0,V0),(U1,V0),(U1,V1-3.2),(U1-3.2,V1),(U0,V1)],0,EAVE,mat='wall',cap='trim')
    s.band(U0,U1,V0,V1,EAVE-0.15,EAVE+0.75,mat='roof',off=0.1)  # dark-red glazed parapet cap
    for i in range(9):  # dentil row under cap, front
        u=U0+0.6+i*(W-1.2)/8; s.box(u-0.16,u+0.16,V1-0.02,V1+0.3,EAVE-0.62,EAVE-0.2,mat='roof')
    for t in (0.2,0.48,0.74): s.win(F,t,1.2,5.0,7.2,'arch')  # upper front
    for t in (0.2,0.45,0.7): s.win(Rt,t,1.1,5.0,7.2,'arch')  # corner side
    # geometric between-floor designs: glazed diamond/square tiles
    for i in range(6):
        u=U0+1.1+i*1.95; s.box(u-0.34,u+0.34,V1,V1+0.12,4.25,4.93,mat='roof')
        s.box(u-0.15,u+0.15,V1+0.12,V1+0.2,4.44,4.74,mat='trim')
    s.band(U0,U1,V0,V1,4.05,4.22,mat='roof',off=0.07)
    # storefronts front+side, corner door on chamfer
    for t in (0.28,0.62): s.win(F,t,2.7,0.5,3.2,'rect')
    s.win(Rt,0.4,2.7,0.5,3.2,'rect')
    s.win(((U1,V1-3.2),(U1-3.2,V1)),0.5,1.6,0.12,3.0,'door')
    # CAFE signs: painted panel front + perpendicular blade with bracket/letter bars
    s.box(U0+0.7,U0+5.2,V1,V1+0.12,3.32,3.98,mat='trim')  # CAFE fascia above storefront, clear of upper windows
    for i in range(4): s.box(U0+1.15+i*1.05,U0+1.75+i*1.05,V1+0.12,V1+0.2,3.44,3.86,mat='roof')
    s.box(U1-0.14,U1+0.14,V1-1.2,V1+1.7,4.6,7.3,mat='trim')
    s.box(U1-0.2,U1+0.2,V1-1.2,V1+1.7,7.3,7.55,mat='roof')
    for i in range(4): s.box(U1+0.14,U1+0.22,V1+0.15,V1+1.25,4.95+i*0.58,5.3+i*0.58,mat='roof')
    s.box(U1-0.07,U1+0.07,V1-1.6,V1+0.2,7.05,7.2,mat='accent')  # bracket
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.2m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
