#!/usr/bin/env python3
"""Barnard Elementary School (00000624), 315 E. Locust St., Tecumseh.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1909 two-story red-brick Romanesque Revival school, raised basement, symmetrical identical N/S and E/W facades, combination hipped/cross-gabled asphalt roof (steep hip, four centred lower cross-gables, small E-W ridge), centred pavilion gables each facade, buff-brick corbelled belt courses, segmental-arched windows buff lintels/stone sills, N/S 9 second-level windows (3/bay), round-arched recessed entries N/S, E/W 8 windows/floor, round-arched louvered gable vents N/S, '19 BARNARD 09' buff brick lettering (band modelled, lettering not), single offset chimney. Photo viewed.
MATCH: named 'Barnard Elementary School' score41.4 dist23.6 area3417 MERGED multipolygon campus; modelled second part 22.8x21.5m area481 (original school), main 94x60m part is later additions; identity_held merged/complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.8m at 0deg, v depth 21.5m, centre offset (0,0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000624"; NAME='Barnard Elementary School'; GERS="17491754-3939-4468-94a0-5ee2316b86a0"
ANG=0; EAVE=9.5; TOTAL=13.5; W=22.8; D=21.5; CU=0; CV=0
WALL=[0.42,0.16,0.11,1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.85, 0.76, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-96.93360698,35.25503862)
FOOTPRINTS=[
 {'gersId': '17491754-3939-4468-94a0-5ee2316b86a0', 'version': 3, 'outline': [[-96.9337287, 35.2549409], [-96.9334819, 35.2549431], [-96.9334846, 35.2551358], [-96.9337327, 35.2551347], [-96.9337287, 35.2549409]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010600000002000000010300000001000000120000008af6c2aeb73b58c0688297cfa8a0414029f922ebba3b58c01b892bc2a8a0414071bf8ddeba3b58c0e3bca4d6a0a0414000636cd7ba3b58c04a044fc69da041403024cc59c43b58c0a90c88b59da041407e1d3867c43b58c05915e126a3a04140295888b3c73b58c05915e126a3a04140ffd8dab1c73b58c0a45588a29ba04140763aebaec73b58c07da0cb8a97a041409c8136dec23b58c04d1c2f9397a041403d62f4dcc23b58c0fbc7e7ba95a04140142e9a84c13b58c0b9066cbd95a04140734ddc85c13b58c04dee1c6f97a0414017a53ad3ba3b58c07168db7a97a0414017a53ad3ba3b58c0b3fb445497a04140553f259db73b58c09bb9765897a04140d2bc2da2b73b58c031b610e4a0a041408af6c2aeb73b58c0688297cfa8a04140010300000001000000050000008b750536c23b58c0d7f445e7a1a041401cfadd2abe3b58c0a16bbaf9a1a0414075143136be3b58c0f784364aa8a041402b6dcc46c23b58c09249fc40a8a041408b750536c23b58c0d7f445e7a1a04140",-96.93360698,35.25503862)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,6.5,over=0.5)
    s.box(CU-3.4,CU+3.4,V0-0.7,V0+0.4,0,10.6,mat='wall'); s.box(CU-3.4,CU+3.4,V1-0.4,V1+0.7,0,10.6,mat='wall')
    s.roof_gable(CU-3.4,CU+3.4,V0-0.7,V0+2.6,10.6,12.6,axis='v',over=0.3); s.roof_gable(CU-3.4,CU+3.4,V1-2.6,V1+0.7,10.6,12.6,axis='v',over=0.3)
    s.box(U0-0.7,U0+0.4,CV-3.2,CV+3.2,0,10.4,mat='wall'); s.box(U1-0.4,U1+0.7,CV-3.2,CV+3.2,0,10.4,mat='wall')
    s.roof_gable(U0-0.7,U0+2.6,CV-3.2,CV+3.2,10.4,12.3,axis='u',over=0.3); s.roof_gable(U1-2.6,U1+0.7,CV-3.2,CV+3.2,10.4,12.3,axis='u',over=0.3)
    # Stage 2
    for seg in (F,Bk):
     for i in range(9): s.win(seg,(i+0.5)/9,0.95,6.2,8.7,'arch')
     for t in (0.12,0.28,0.72,0.88): s.win(seg,t,0.95,2.6,5.2,'arch')
     s.win(seg,0.5,2.0,0.7,3.8,'arch')
    for seg in (Lf,Rt):
     for i in range(8): s.win(seg,(i+0.5)/8,0.95,6.2,8.7,'arch'); s.win(seg,(i+0.5)/8,0.95,2.6,5.2,'arch')
    for seg in (F,Bk):
     for i in range(8): s.win(seg,(i+0.5)/8,0.8,0.35,1.7)
    # Stage 3
    for h in (2.25,5.65,9.15): s.band(U0,U1,V0,V1,h,h+0.35,mat='trim',off=0.08)
    s.win(((CU-3.4,V0-0.7),(CU+3.4,V0-0.7)),0.5,0.9,10.9,12.0,'arch'); s.win(((CU+3.4,V1+0.7),(CU-3.4,V1+0.7)),0.5,0.9,10.9,12.0,'arch')
    s.box(CU-3.0,CU+3.0,V0-0.78,V0-0.68,9.7,10.35,mat='trim'); s.box(CU-3.0,CU+3.0,V1+0.68,V1+0.78,9.7,10.35,mat='trim')
    s.chimney(CU-5.5,CV,11.0,14.2,0.9)
    s.steps(F,0.5,w=3.0,top=0.8,n=4); s.steps(Bk,0.5,w=3.0,top=0.8,n=4)
# Stage 5 fix: brick pale, BARNARD band blank, belt courses/vents simplified (merged identity_held unchanged)
    for vv,sgn in ((V0-0.85,-1),(V1+0.85,1)):
        s.box(CU-3.2,CU+3.2,vv-0.1,vv+0.1,9.55,10.55,mat='accent')
        for i in range(7): s.box(CU-2.7+i*0.9,CU-2.25+i*0.9,vv+sgn*0.1,vv+sgn*0.22,9.78,10.32,mat='trim')
    for h in (2.15,5.55,9.05): s.band(U0,U1,V0,V1,h,h+0.5,mat='trim',off=0.18)
    for seg in (((CU-3.4,V0-0.72),(CU+3.4,V0-0.72)),((CU+3.4,V1+0.72),(CU-3.4,V1+0.72))):
        s.win(seg,0.5,1.25,10.75,12.25,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 13.5m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
