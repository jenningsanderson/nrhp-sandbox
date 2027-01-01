#!/usr/bin/env python3
"""Santa Fe Depot (74001667), Main St. and Minnesota Ave., Shawnee.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1902-03 Santa Fe depot, cut red sandstone Romanesque Revival, overall N-S length110 ft, steep hip tile roof, corbie-stepped gables, Romanesque colonnade of rounded arches, dome over circular ticket office (south bay 20x28 ft), waiting room28x48 ft, watch/clock tower medieval crenellation. Photos: interior waiting room; exterior from text.
MATCH: score32.2 dist7.8 area460.1, 37.6x15.6m rotated footprint vs 33.5m length; assumptive identity_held, modelled 16.0x37.6m within bounds. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.0m at 0deg, v depth 37.6m, centre offset (1.5,-0.4) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74001667"; NAME='Santa Fe Depot'; GERS="2f23da30-0c04-4092-a804-2d68e7c20a94"
ANG=0; EAVE=7.0; TOTAL=14.0; W=16.0; D=37.6; CU=1.5; CV=-0.4
WALL=[0.5,0.23,0.16,1]; ROOF=[0.42, 0.3, 0.24, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="stone"
ANCHOR=(-96.91620540,35.32836282)
FOOTPRINTS=[
 {'gersId': '2f23da30-0c04-4092-a804-2d68e7c20a94', 'version': 4, 'outline': [[-96.9161954, 35.3281833], [-96.9160662, 35.328213], [-96.9161292, 35.3283955], [-96.9161679, 35.3283866], [-96.9161976, 35.3284727], [-96.9161802, 35.3284767], [-96.9162002, 35.3285345], [-96.9163106, 35.3285092], [-96.9162595, 35.3283612], [-96.9162932, 35.3283534], [-96.9162505, 35.3282297], [-96.9162143, 35.3282381], [-96.9161954, 35.3281833]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b9ef07f2a23a58c0f34b0ee901aa4140257e20d4a03a58c09f8f32e202aa4140483a5edca13a58c0a8531edd08aa41404809b07ea23a58c0eab8759208aa41401e2b42fba23a58c07d10b8640baa4140890f47b2a23a58c0bfff45860baa4140ade52906a33a58c0ca8d226b0daa41409afe36d5a43a58c0b237e7960caa41408ec9e2fea33a58c03ea363bd07aa414005e33b8ca43a58c0e443f57b07aa4140651c23d9a33a58c0b789496e03aa414029a84d41a33a58c08d66c0b403aa4140b9ef07f2a23a58c0f34b0ee901aa4140",-96.91620540,35.32836282)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,10.5,7.0,over=0.6)
    s.cyl(U1-0.5,CV-11,3.4,0,6.2,mat='wall',seg=14); s.cone(U1-0.5,CV-11,3.7,6.2,8.6,mat='roof',seg=14)
    s.box(CU-2.6,CU+2.6,CV+4,CV+9.2,0,12.2,mat='wall'); s.box(CU-3.0,CU+3.0,CV+3.6,CV+9.6,12.2,12.9,mat='trim')
    # Stage 2
    for i in range(9):
     s.win(Lf,(i+0.5)/9,1.7,0.6,4.6,'arch'); s.win(Rt,(i+0.5)/9,1.7,0.6,4.6,'arch')
    for seg in (F,Bk): s.win(seg,0.5,1.8,0.4,4.2,'arch'); s.win(seg,0.25,1.0,2.0,4.4,'arch'); s.win(seg,0.75,1.0,2.0,4.4,'arch')
    s.win(((CU-2.6,CV+4),(CU+2.6,CV+4)),0.5,1.4,8.6,11.4,'arch'); s.win(((CU+2.6,CV+9.2),(CU-2.6,CV+9.2)),0.5,1.4,8.6,11.4,'arch')
    s.win(((CU-2.6,CV+9.2),(CU-2.6,CV+4)),0.5,1.6,8.4,11.2,'disc'); s.win(((CU+2.6,CV+4),(CU+2.6,CV+9.2)),0.5,1.6,8.4,11.2,'disc')
    # Stage 3
    s.band(U0,U1,V0,V1,5.2,5.65,mat='trim',off=0.09)
    for i in range(5): s.box(CU-2.9+i*1.45,CU-2.2+i*1.45,CV+3.6,CV+4.1,12.9,13.7,mat='wall'); s.box(CU-2.9+i*1.45,CU-2.2+i*1.45,CV+9.1,CV+9.6,12.9,13.7,mat='wall')
    s.pyramid(CU,CV-16,3.2,2.2,EAVE,9.8,mat='wall'); s.pyramid(CU,CV+16,3.2,2.2,EAVE,9.8,mat='wall')
# Stage 5 fix: Romanesque colonnade/corbie gables/clock tower barely read (identity_held unchanged)
    for seg in (Lf,Rt):
        for i in range(9): s.win(seg,(i+0.5)/9,2.15,0.45,4.95,'arch')
    for i in range(6):
        s.box(CU-3.2+i*0.55,CU-2.65+i*0.55,CV+3.5,CV+4.15,12.75,13.35+i*0.14,mat='wall')
        s.box(CU+2.65-i*0.55,CU+3.2-i*0.55,CV+9.05,CV+9.7,12.75,13.35+i*0.14,mat='wall')
    for seg in (((CU-2.6,CV+3.95),(CU+2.6,CV+3.95)),((CU+2.6,CV+9.25),(CU-2.6,CV+9.25))):
        s.win(seg,0.5,2.0,8.35,11.65,'disc')
    s.band(U0,U1,V0,V1,5.05,5.8,mat='trim',off=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 14.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
