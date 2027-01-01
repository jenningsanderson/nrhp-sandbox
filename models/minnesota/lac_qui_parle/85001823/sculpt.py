#!/usr/bin/env python3
"""Madison Carnegie Library (85001823), 401 6th Ave., Madison, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1905-06 one-story basically square Classical Revival Carnegie library, tan/dark-brown brick, Kasota limestone trim, flat roof with low polygonal iron-covered dome, projecting entrance bay with full pediment on paired Ionic columns on tall brick stoop, rounded-arch entrance with leaded transom, rectangular double-hung windows, brick pilasters, dentilled cornice, ball finials, limestone watertable. Front east.
MATCH: score 90.0 point-in-footprint BUT footprint 31.8x13.3m is merged westward; documented square library is east ~13.6x12.7m portion containing NRHP point, modelled only that portion. identity_held merged footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 13.6m, v north depth 13.3m, rooted in Overture footprint bbox 13.6x13.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001823"; NAME='Madison Carnegie Library'; GERS="fbaeae23-b774-402d-a34c-596af03f541a"
ANG=0.0; EAVE=5.2; TOTAL=7.4; W=13.60; D=13.25
U0=1.65; U1=15.25; V0=-5.35; V1=7.90
WALL=[0.58, 0.42, 0.3, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.19359413,45.01244930)
FOOTPRINTS=[
 {'gersId': 'fbaeae23-b774-402d-a34c-596af03f541a', 'version': 4, 'outline': [[-96.1934027, 45.0124262], [-96.1934003, 45.0125153], [-96.1938035, 45.0125208], [-96.1938067, 45.0124041], [-96.1935762, 45.0124009], [-96.1935754, 45.0124285], [-96.1934027, 45.0124262]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000051ddb7b5600c58c0894e852e9781464057e2a6ab600c58c08d19f2199a8146406c96cb46670c58c0874215489a814640b98f3754670c58c00ceb2175968146402c126e8d630c58c072f8495a96814640d913138a630c58c0e884d0419781464051ddb7b5600c58c0894e852e97814640",-96.19359413,45.01244930)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.35,mat='roof')
    s.cyl((U0+U1)/2,(V0+V1)/2,3.4,EAVE+0.3,EAVE+1.1,mat='wall',seg=8); s.cone((U0+U1)/2,(V0+V1)/2,3.7,EAVE+1.1,TOTAL,seg=8)
    # STAGE2 openings/features
    Ef=((U1,V0),(U1,V1)); Wf=((U0,V1),(U0,V0)); Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0))
    s.win(Ef,0.5,2.0,1.0,4.3,'arch')
    for t in (0.16,0.84): s.win(Ef,t,1.25,1.7,4.4)
    for f in (Nf,Sf,Wf):
     for t in (0.25,0.5,0.75): s.win(f,t,1.2,1.7,4.4)
    # STAGE3 materials/refinement
    for v in ((V0+V1)/2-2.5,(V0+V1)/2-1.55,(V0+V1)/2+1.55,(V0+V1)/2+2.5): s.column(U1+0.95,v,1.0,5.15,0.23,mat='trim')
    s.prism([(U1+1.25,(V0+V1)/2-3.4),(U1+1.25,(V0+V1)/2+3.4),(U1+1.25,(V0+V1)/2)],5.15,6.55,mat='wall',cap='trim')
    s.box(U1,U1+1.3,(V0+V1)/2-3.5,(V0+V1)/2+3.5,4.9,5.2,mat='trim')
    s.band(U0,U1,V0,V1,4.8,5.15,mat='trim',off=0.09)
    for u,v in ((U0,V0),(U0,V1),(U1,V0),(U1,V1)): s.cyl(u,v,0.32,EAVE+0.3,EAVE+0.95,mat='trim',seg=8)
    s.steps(((U1,V0),(U1,V1)),0.5,w=3.0,top=1.0,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
