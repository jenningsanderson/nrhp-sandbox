#!/usr/bin/env python3
"""Hinckley High School Gymnasium (Off US 5/50, Hinckley).
Evidence: 1930s Art Deco brick high school gymnasium, 2-story central block low-pitched gable roof, small 1-story flat entrance portico front, 2-story flat rear extension, low concrete-capped parapet, stepped pilasters breaking parapet, narrow window strips between low-relief piers. NPS Text Sec.7 + Photos viewed.
MATCH: Nearest 10.0m score 30.0, 653.1m2; convergence: Academy candidate 5e743fec rejected here (separate record north), this trace south is gymnasium. Identity held (score<34, <=25m convergence). Dup-GERS flagged vs Millard Academy.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="85000809"; NAME='Hinckley High School Gymnasium'; GERS="54611610-f85e-411b-8778-f2a9d89f15da"
ANG=0; EAVE=7.8; TOTAL=9.6
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.52, 0.28, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-112.66939771666667, 39.3261368)
FOOTPRINTS=[
 {'gersId': '54611610-f85e-411b-8778-f2a9d89f15da', 'version': 5, 'outline': [[-112.6691377, 39.3260338], [-112.6691387, 39.3262058], [-112.6695117, 39.3262048], [-112.6695117, 39.3261718], [-112.6695437, 39.3261718], [-112.6695428, 39.3260328], [-112.6691377, 39.3260338]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005281ee26d32a5cc0ff31be79bba943403b3f202bd32a5cc0fc61951cc1a9434085f29947d92a5cc02ce63114c1a9434085f29947d92a5cc050f05effbfa943408bafd1cdd92a5cc050f05effbfa943406d510bcad92a5cc02fb65a71bba943405281ee26d32a5cc0ff31be79bba94340",-112.66939771666667,39.3261368)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-12.6,22.4,-11.5,7.6  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+4,b-4,c,d,0,7.8); s.roof_gable(a+4,b-4,c,d,7.8,9.6,axis='u',over=0.35)
    s.walls(b-4,b,c+4,d-4,0,6.8); s.box(b-4.3,b+0.3,c+3.7,d-3.7,6.8,7.15,mat='roof')
    s.walls(a,a+4,c+5,d-5,0,3.6); s.box(a-0.3,a+4.3,c+4.7,d-4.7,3.6,3.95,mat='roof')
    # identity: openings/features

    W(((a,c+5),(a,d-5)),[.5],2.0,0,3.2,'door'); W(((a,c+5),(a,d-5)),[.18,.82],1.0,1.2,3.2)
    for seg in [((a+4,d),(b-4,d)),((b-4,c),(a+4,c))]:
        W(seg,[.14,.3,.46,.62,.78,.92],0.85,2.0,6.8)
    W(((b,c+4),(b,d-4)),[.3,.7],1.1,1.6,5.6)
    # materials/refinement

    s.band(a+4,b-4,c,d,7.35,7.85,mat='trim',off=0.18)
    for t in [.06,.22,.38,.54,.7,.86,.97]:
        u=a+4+(b-a-8)*t; s.box(u-0.34,u+0.34,d-0.18,d+0.22,0,8.3,mat='accent'); s.box(u-0.34,u+0.34,c-0.22,c+0.18,0,8.3,mat='accent'); s.box(u-0.24,u+0.24,d-0.12,d+0.3,8.3,8.65,mat='accent'); s.box(u-0.24,u+0.24,c-0.3,c+0.12,8.3,8.65,mat='accent')
    s.steps(((a,c+5),(a,d-5)),0.5,w=2.4,top=0.55,n=4)
    # Stage 5: stepped pilasters in brick tone breaking parapet (above), portico, window strips
    for seg in [((a+4,d),(b-4,d)),((b-4,c),(a+4,c))]: W(seg,[.22,.38,.54,.7,.85],0.8,2.0,6.8)
    s.walls(a-0.6,a+4.2,c+4.6,d-4.6,0,3.85); s.box(a-0.95,a+4.5,c+4.3,d-4.3,3.85,4.25,mat='trim')
    W(((a-0.6,c+4.6),(a-0.6,d-4.6)),[.5],2.1,0,3.3,'door'); W(((a-0.6,c+4.6),(a-0.6,d-4.6)),[.16,.84],0.95,1.2,3.3)
    s.band(a+4,b-4,c,d,7.8,8.15,mat='trim',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, ridge 9.6 from photos; Overture height 8.7 approx total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
