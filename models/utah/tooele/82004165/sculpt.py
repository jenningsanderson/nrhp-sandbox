#!/usr/bin/env python3
"""Grantsville First Ward Meetinghouse (297 Clark St., Grantsville).
Evidence: 1866 Grantsville First Ward Meetinghouse: one-story gable rectangular Greek Revival temple form 60x38ft, adobe stuccoed, boxed cornice returns, quoins repeated around centered facade door, medallion 'LDS Chapel First Ward 1866' above door, double-hung sash transoms, vestry rear 22x18ft similar gable/cornice symmetrical. Photos viewed: white stucco long hall + vestry.
MATCH: Point-in named 'The Old Grantsville Church' score 90 but 772.9m2 merged later church complex east; original meetinghouse sculpted in west block, identity held. Dup-GERS vs Grantsville School candidate rejected there.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="82004165"; NAME='Grantsville First Ward Meetinghouse'; GERS="0fecf31f-2d43-4a0c-ba24-6b2abae327b3"
ANG=0; EAVE=5.0; TOTAL=8.4
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.473243325, 40.6019332375)
FOOTPRINTS=[
 {'gersId': '0fecf31f-2d43-4a0c-ba24-6b2abae327b3', 'version': 2, 'outline': [[-112.4732624, 40.6020531], [-112.473429, 40.6020531], [-112.4734375, 40.6018858], [-112.4733923, 40.6018794], [-112.473381, 40.60183], [-112.4728924, 40.6018386], [-112.4729037, 40.6019608], [-112.4732483, 40.6019651], [-112.4732624, 40.6020531]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004b9b60ee491e5cc04b7a7313104d444097fe25a94c1e5cc04b7a7313104d4440cdcccccc4c1e5cc0a17609980a4d444068ab370f4c1e5cc06c9159620a4d44400f63d2df4b1e5cc037e0f3c3084d4440ba217cde431e5cc0373c180c094d4440136ae10d441e5cc0acbc2e0d0d4d4440ced83cb3491e5cc0acea40310d4d44404b9b60ee491e5cc04b7a7313104d4440",-112.473243325,40.6019332375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-16.4,29.7,-11.4,13.2  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,a+18,c+3,d-3,0,5.0); s.roof_gable(a,a+18,c+3,d-3,5.0,8.4,axis='u',over=0.55)
    s.walls(a+18,a+24,c+6,d-6,0,4.4); s.roof_gable(a+18,a+24,c+6,d-6,4.4,6.8,axis='u',over=0.45)
    # identity: openings/features

    W(((a,c+3),(a,d-3)),[.5],1.4,0.3,3.5,'door'); W(((a,c+3),(a,d-3)),[.18,.82],1.1,1.5,4.2); W(((a,c+3),(a,d-3)),[.5],0.7,5.9,6.7,'disc')
    for seg in [((a,d-3),(a+18,d-3)),((a+18,c+3),(a,c+3))]: W(seg,[.2,.42,.64,.86],1.1,1.5,4.2)
    W(((a+24,c+6),(a+24,d-6)),[.5],1.2,0.3,3.2,'door'); W(((a+24,c+6),(a+24,d-6)),[.18,.82],1.0,1.4,3.8)
    # materials/refinement

    s.band(a,a+18,c+3,d-3,4.65,5.05,off=0.2)
    for u,v in [(a+0.3,c+3.3),(a+0.3,d-3.3)]: s.box(u-0.4,u+0.4,v-0.4,v+0.4,0,5.0,mat='trim')
    s.box(a-0.3,a+0.15,c+3,d-3,5.0,5.5,mat='trim')
    s.chimney(a+15,0,7.4,8.9,0.8,mat='accent')
    s.steps(((a,c+3),(a,d-3)),0.5,w=2.0,top=0.5,n=3)
    # Stage 5: white stucco, quoins around centred door, medallion, cornice returns, sash/transoms
    for v in (c+4.1,d-4.1):
        for h in (0.5,1.8,3.1,4.3): s.box(a-0.32,a+0.32,v-0.32,v+0.32,h,h+0.75,mat='trim')
    W(((a,c+3),(a,d-3)),[.5],0.85,5.75,6.85,'disc'); s.box(a-0.4,a+0.2,-1.15,1.15,4.95,5.5,mat='trim')
    s.box(a-0.45,a+0.25,c+2.75,d-2.75,4.95,5.55,mat='trim')
    for seg in [((a,d-3),(a+18,d-3)),((a+18,c+3),(a,c+3))]:
        W(seg,[.31,.53,.75],1.05,1.5,4.2); s.seg((seg[0][0],seg[0][1]),(seg[1][0],seg[1][1]),4.22,4.5,'trim',0.1)
    W(((a,c+3),(a,d-3)),[.5],1.5,0.3,3.6,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m, ridge 8.4 from photos; Overture ML 6.4 approx total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
