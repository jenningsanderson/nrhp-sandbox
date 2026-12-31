#!/usr/bin/env python3
"""Pottawatomie County Courthouse (84003424), 300 N. Broadway, Shawnee.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1934 Art Deco Pottawatomie County Courthouse, faced stone blocks, elaborate west front clerestory ornate metal framing, three double doors fluted stone panels, carved grey granite panels, intricate metal tracery, plain frieze raised lettering (band modelled), partial attic/jail story, broad granite stairs to raised doorways, three medallions (Indian head/scales/pioneer). Photo: west front tall central windows, stone piers.
MATCH: score27.8 dist12.2 area1012.4, 26.9x39.9m, Overture height8.29 not used; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26.9m at 0deg, v depth 39.9m, centre offset (6.45,-0.35) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003424"; NAME='Pottawatomie County Courthouse'; GERS="0e0f1bf4-6120-4829-ae93-232c542dc0bf"
ANG=0; EAVE=12.0; TOTAL=14.5; W=26.9; D=39.9; CU=6.45; CV=-0.35
WALL=[0.7,0.62,0.5,1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.33, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-96.92311288,35.33080824)
FOOTPRINTS=[
 {'gersId': '0e0f1bf4-6120-4829-ae93-232c542dc0bf', 'version': 3, 'outline': [[-96.9229054, 35.3309852], [-96.9231879, 35.3309852], [-96.9231894, 35.3308926], [-96.9231755, 35.330892], [-96.9231718, 35.3307286], [-96.9231886, 35.3307268], [-96.9231901, 35.3306246], [-96.9228943, 35.3306309], [-96.9229054, 35.3309852]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005193cfe1103b58c0e2ba18b95daa414007a4b382153b58c0e2ba18b95daa4140e340fe88153b58c084be4fb05aaa4140fb3db14e153b58c0074147ab5aaa4140ba652c3f153b58c00a6d945055aa41409042a385153b58c093f47a4155aa41406cdfed8b153b58c065202ae851aa41408c0a41b3103b58c00646031d52aa41405193cfe1103b58c0e2ba18b95daa4140",-96.92311288,35.33080824)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.45,mat='roof')
    s.walls(CU-6,CU+8,CV-10,CV+10,EAVE,TOTAL-0.3); s.box(CU-6.4,CU+8.4,CV-10.4,CV+10.4,TOTAL-0.3,TOTAL,mat='roof')
    # Stage 2
    for i in range(7):
     s.win(Lf,(i+0.5)/7,2.0,2.2,9.8); s.win(Rt,(i+0.5)/7,1.6,2.4,6.2); s.win(Rt,(i+0.5)/7,1.6,7.2,10.6)
    for seg in (F,Bk):
     for i in range(5): s.win(seg,(i+0.5)/5,1.6,2.4,6.2); s.win(seg,(i+0.5)/5,1.6,7.2,10.6)
    for t in (0.36,0.5,0.64): s.win(Lf,t,2.1,0.9,4.4,'door')
    # Stage 3
    s.band(U0,U1,V0,V1,10.9,11.9,mat='trim',off=0.1); s.band(U0,U1,V0,V1,0.2,1.2,mat='trim',off=0.09)
    for t in (0.36,0.5,0.64): s.win(Lf,t,1.5,8.2,9.7,'disc')
    s.box(U0-0.25,U0,CV-9,CV+9,10.95,11.75,mat='accent')
    s.steps(Lf,0.5,w=9.0,top=1.0,n=5)
    for i in range(8): s.box(U0-0.2,U0, V0+i*D/7-0.3,V0+i*D/7+0.3,1.2,10.9,mat='trim')
# Stage 5 fix: west clerestory tracery/granite panels/medallions/lettering/stairs not readable (identity_held unchanged)
    for i in range(15):
        vv=V0+1.2+i*(D-2.4)/14; s.box(U0-0.32,U0,vv-0.14,vv+0.14,2.0,10.7,mat='trim')
    for i in range(7):
        vv=V0+(i+0.5)*D/7; s.box(U0-0.24,U0,vv-1.15,vv+1.15,1.25,2.05,mat='accent')
        s.win(((U0-0.26,vv-1.3),(U0-0.26,vv+1.3)),0.5,1.25,8.05,9.85,'disc')
    s.box(U0-0.4,U0,CV-10,CV+10,10.85,11.9,mat='accent')
    for i in range(11): s.box(U0-0.55,U0-0.4,CV-8.8+i*1.75,CV-8.0+i*1.75,11.08,11.68,mat='trim')
    s.steps(Lf,0.5,w=12.0,top=1.15,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 14.5m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
