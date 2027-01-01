#!/usr/bin/env python3
"""Gibbon Village Hall (82003036), 1st Ave. and 12th St., Gibbon.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1895 two-story brick Romanesque Revival/Medieval village hall on high Morton-granite basement, massive corner tower with battered/buttressed base as principal entrance via large semicircular arch + steep stair, open belfry with octagonal spire, carved name/date stone, crenellated main roofline (photo: stone/brick, arched side windows, tower at front corner).
MATCH: Point-in GERS ea50bd49 score90 area267m2 chosen; overlapping afeb22ec 627m2 (score39.3, 0.7m) rejected as including later south/fire-hall addition visible in photo. Margin on identity by historic core size.
Chosen GERS ea50bd49-1c98-487e-afde-08260d1f1bd8 v1 score 90.0 dist 0.0m area 266.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 24.6m at 180deg, v depth 14.0m, front facade at +v, centre offset (-2.24,0.62).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003036"; NAME='Gibbon Village Hall'; GERS="ea50bd49-1c98-487e-afde-08260d1f1bd8"
ANG=180; EAVE=8.6; TOTAL=13.6; W=24.6; D=14.0; CU=-2.24; CV=0.62
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.18, 0.18, 0.2, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-94.52633160,44.53445792)
FOOTPRINTS=[
 {'gersId': 'ea50bd49-1c98-487e-afde-08260d1f1bd8', 'version': 1, 'outline': [[-94.5261481, 44.5343948], [-94.5261528, 44.5344981], [-94.5263777, 44.5344929], [-94.5263787, 44.5345158], [-94.5264586, 44.5345139], [-94.5264562, 44.5344611], [-94.5264135, 44.534462], [-94.5264102, 44.5343888], [-94.5261886, 44.5343939], [-94.5261481, 44.5343948]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000090961469aca157c084937e0c67444640ba2ccb7caca157c017a3096f6a444640ffb5172cb0a157c0dbb86a436a444640e7734930b0a157c0ff1884036b444640ab6c697fb1a157c0f3e093f36a444640b1715875b1a157c0fabda8386944464011ab3fc2b0a157c0357a354069444640f95168b4b0a157c0a2ac29da66444640cb21f312ada157c048d7f1046744464090961469aca157c084937e0c67444640",-94.52633160,44.53445792)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')
    for u in [U0+0.6+i*1.9 for i in range(int((U1-U0-1)//1.9))]:
        s.box(u,u+0.9,V1-0.25,V1,EAVE,EAVE+0.85,mat='wall'); s.box(u,u+0.9,V0,V0+0.25,EAVE,EAVE+0.85,mat='wall')
    # corner tower front-left
    tx,ty=U0+2.6,V1-2.4
    s.box(tx-2.7,tx+2.7,ty-2.5,ty+2.7,0,10.4,mat='wall')
    s.box(tx-3.0,tx+3.0,ty-2.8,ty+3.0,10.4,10.75,mat='trim')
    for dx,dy in ((-2.2,2.2),(2.2,2.2),(-2.2,-2.2),(2.2,-2.2)): s.column(tx+dx,ty+dy,10.75,12.0,0.16)
    s.cone(tx,ty,3.4,12.0,14.6,seg=8)
    s.win(F,0.14,2.2,1.0,5.2,'arch')
    s.win(F,0.14,1.2,6.2,8.6); s.box(tx-1.1,tx+1.1,V1+0.28,V1+0.4,8.8,9.5,mat='trim')
    for t in (0.42,0.62,0.82):
        s.win(F,t,1.1,2.2,4.6,'arch'); s.win(F,t,1.1,5.8,8.0,'arch')
    for seg in (Lf,Rt,Bk):
        for t in (0.3,0.6,0.88):
            s.win(seg,t,1.05,2.2,4.6,'arch'); s.win(seg,t,1.05,5.8,8.0,'arch')
    s.band(U0,U1,V0,V1,0,1.5,mat='trim',off=0.1)
    s.steps(F,0.14,w=2.8,top=1.0,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 13.6m from nomination storeys/form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
