#!/usr/bin/env python3
"""Paine, H. A., House (86000481), 609 W. Fountain St., Albert Lea.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
H.A. Paine House, three-story Queen Anne, irregular massing, complicated multi-level gabled roof, 8-sided NE tower from top of 1st story above roof with plaster/half-timber 2nd + wood-panelled 3rd + pointed 8-sided cone, rusticated sandstone foundation/piers/sills, red face brick 1st story, half-timber 2nd/gables, wide jigsaw bargeboards, east open porch with Eastlake turned columns on brick piers + spool-work transom, front gabled portico, 12/12 3rd + 12/1 2nd windows (photo confirms tower, half-timber gable, porches). Text address 216 Fountain conflicts with NRHP record 609 W Fountain - flagged.
MATCH: Nearest GERS 88ba3b8e score33.8 dist6.2m area215m2 irregular outline with octagonal NE tower bump matching text; assumptive <=25m, margin 1.9 over plainer 130m2 neighbour but tower-bump convergence decisive. Identity held.
Chosen GERS 88ba3b8e-6eae-4802-a013-dc63c8c571d6 v2 score 33.8 dist 6.2m area 215.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 14.6m at 0deg, v depth 17.3m, front facade at +v, centre offset (-1.37,-3.58).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000481"; NAME='Paine, H. A., House'; GERS="88ba3b8e-6eae-4802-a013-dc63c8c571d6"
ANG=0; EAVE=7.4; TOTAL=11.6; W=14.6; D=17.3; CU=-1.37; CV=-3.58
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.18, 0.18, 0.2, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-93.37577287,43.65132281)
FOOTPRINTS=[
 {'gersId': '88ba3b8e-6eae-4802-a013-dc63c8c571d6', 'version': 2, 'outline': [[-93.3757686, 43.6513592], [-93.3758636, 43.6513592], [-93.3758636, 43.6513337], [-93.3758808, 43.6513337], [-93.3758808, 43.6512556], [-93.3758673, 43.6512556], [-93.3758674, 43.6512122], [-93.3757164, 43.6512122], [-93.3757164, 43.6512902], [-93.3756991, 43.6512901], [-93.375699, 43.6513389], [-93.3757382, 43.6513389], [-93.3757294, 43.6513433], [-93.3757258, 43.6513485], [-93.3757243, 43.6513544], [-93.3757271, 43.6513612], [-93.3757348, 43.6513663], [-93.375743, 43.6513684], [-93.3757517, 43.6513687], [-93.3757601, 43.6513659], [-93.3757686, 43.6513592]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000047f7bd970c5857c070f9febc5fd34540707033260e5857c070f9febc5fd34540707033260e5857c02f2416e75ed3454070cc576e0e5857c02f2416e75ed3454070cc576e0e5857c01eabef575cd34540b148b8350e5857c01eabef575cd345407ca823360e5857c0cce0deeb5ad3454089a4ccbc0b5857c0cce0deeb5ad3454089a4ccbc0b5857c0479a2e7a5dd34540bfe83c740b5857c0b2da57795dd34540f488d1730b5857c06a0eb5125fd34540e8363c180c5857c06a0eb5125fd34540534953f30b5857c0fffb9d375fd34540dcd039e40b5857c03ae63c635fd345400034efdd0b5857c0880dbb945fd3454024aeade90b5857c010f1c5cd5fd34540067ef9090c5857c0b71b8ef85fd34540dc2c5e2c0c5857c0edd22b0a60d34540a6badb500c5857c0ab11b00c60d34540112917740c5857c0641d33f55fd3454047f7bd970c5857c070f9febc5fd34540",-93.37577287,43.65132281)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL-1.0,axis='v',over=0.45)
    s.roof_gable(U0+1,U1-3,V0,V1,EAVE-0.5,TOTAL-1.8,axis='u',over=0.4)
    # NE octagonal tower (u+ = east, front north +v)
    tx,ty=U1-1.6,V1-1.4
    s.cyl(tx,ty,1.85,3.2,9.3,mat='wall',seg=8); s.cone(tx,ty,2.25,9.3,12.6,seg=8)
    s.win(F,0.82,1.0,5.0,7.0); s.win(F,0.82,1.0,7.8,9.1)
    for t in (0.18,0.42,0.62):
        s.win(F,t,1.15,1.1,3.4); s.win(F,t,1.15,4.5,6.9)
    s.win(F,0.42,1.0,8.2,9.9)
    s.win(F,0.62,1.45,0.2,3.2,'door')
    for seg in (Lf,Rt,Bk):
        for t in (0.28,0.55,0.82):
            s.win(seg,t,1.05,1.1,3.4); s.win(seg,t,1.05,4.5,6.9)
    s.band(U0,U1,V0,V1,3.55,3.85,mat='trim',off=0.08)
    # front portico + east porch
    s.box(0.2,3.4,V1,V1+2.0,0.45,0.7,mat='trim'); s.roof_gable(0.2,3.4,V1,V1+2.1,3.55,4.7,axis='v',over=0.18)
    for u in (0.5,3.1): s.column(u,V1+1.8,0.7,3.55,0.13)
    s.box(U1,U1+2.4,V0+3,V1-2,0.45,0.7,mat='trim'); s.roof_shed_u(U1,U1+2.5,V0+3,V1-2,3.7,3.15,over=0.15)
    for v in (V0+3.4,V0+6,V1-2.4): s.column(U1+2.2,v,0.7,3.2,0.13)
    s.chimney(-3.5,-2,8.6,11.4,0.85)
    s.steps(F,0.62,w=2.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.6m from nomination storeys/form + photo proportion; Overture height 6.670142650604248 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
