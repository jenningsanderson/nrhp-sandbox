#!/usr/bin/env python3
"""Clegg, Peter, House (8 South 100 East, Tooele).
Evidence: 1903 two-story brick Victorian Eclectic/Queen Anne central-block-with-projecting-bays, two projecting bays incl octagonal bellcast roof, formal porches east (100 East) + north (Vine), two-story frame ell SW vinyl siding, belt course water table, original wood windows. NPS Text Sec.7 + embedded photos viewed.
MATCH: Point-in-footprint score 90, 202.9m2; strong match. Carnegie candidate f8949ba0 in list rejected (separate record).
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="100004483"; NAME='Clegg, Peter, House'; GERS="9cb97030-e4e7-4a96-a3d5-4a5ee0c43f07"
ANG=0; EAVE=6.6; TOTAL=9.4
WALL=[0.6, 0.27, 0.19, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.72, 0.64, 0.52, 1]; TEXTURE="brick"
ANCHOR=(-112.29602146666667, 40.53031181666667)
FOOTPRINTS=[
 {'gersId': '9cb97030-e4e7-4a96-a3d5-4a5ee0c43f07', 'version': 5, 'outline': [[-112.2960228, 40.5302889], [-112.2959508, 40.530289], [-112.2959498, 40.530415], [-112.2960898, 40.530416], [-112.2960918, 40.530231], [-112.2960238, 40.530231], [-112.2960228, 40.5302889]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b4379d09f2125cc04677b581e043444067ce9fdbf0125cc0db368c82e04344407f106ed7f0125cc0672783a3e443444078eba122f3125cc038a3e6abe44344404867052bf3125cc0a629029cde4344409cf5ce0df2125cc0a629029cde434440b4379d09f2125cc04677b581e0434440",-112.29602146666667,40.53031181666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.0,6.1,-8.9,11.5  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+2,b-2,c+2,d-2,0,6.6); s.pyramid(0,0,5.4,7.5,6.6,9.4)
    s.walls(a+2,b-1,d-4.5,d,0,6.2); s.roof_gable(a+2,b-1,d-4.5,d,6.2,8.6,axis='u',over=0.45)
    s.cyl(b-1.6,c+4,1.9,0,6.2,seg=8); s.cone(b-1.6,c+4,2.3,6.2,8.8,seg=8)
    s.walls(a,a+3.5,c,c+5,0,5.8); s.roof_gable(a,a+3.5,c,c+5,5.8,7.8,axis='v',over=0.4)
    # identity: openings/features

    W(((b-2,c+2),(b-2,d-2)),[.55],1.2,0.3,3.5,'door')
    for seg in [((b-2,c+2),(b-2,d-2)),((a+2,d-2),(a+2,c+2))]:
        W(seg,[.2,.8],1.0,1.4,4.0); W(seg,[.2,.5,.8],1.0,4.5,6.3)
    for seg in [((a+2,d),(b-1,d)),((b-2,c+2),(a+2,c+2))]:
        W(seg,[.3,.7],1.0,1.4,4.0); W(seg,[.3,.7],1.0,4.5,6.3)
    W(((b,c+2.5),(b,c+5.5)),[.5],1.1,1.4,4.0); W(((b,c+2.5),(b,c+5.5)),[.5],1.1,4.5,6.3)
    # materials/refinement

    s.band(a+2,b-2,c+2,d-2,6.25,6.6,off=0.16); s.band(a+2,b-2,c+2,d-2,0.55,0.9,mat='trim',off=0.1)
    s.roof_hip(b-2.4,b+1.2,c+7,d-4,3.6,4.6,1.2,over=0.3)
    for v in (c+7.6,0,d-4.6): s.column(b+0.7,v,0.3,3.6,0.13)
    s.roof_hip(a+1.6,b-0.4,d-0.4,d+2.2,3.5,4.4,1.0,over=0.3)
    for u in (a+2.4,0,b-1.4): s.column(u,d+1.7,0.3,3.5,0.13)
    s.chimney(a+3,0,6.4,9.6,0.8,mat='accent')
    s.steps(((b-2,c+2),(b-2,d-2)),0.55,w=1.9,top=0.5,n=3)
    # Stage 5: bellcast octagonal bay, formal porches, belt/water table, frame ell contrast
    s.cyl(b-1.55,c+4,2.2,0,6.35,seg=8); s.cone(b-1.55,c+4,2.65,6.35,9.05,seg=8)
    W(((b+0.35,c+2.6),(b+0.35,c+5.4)),[.28,.72],0.9,1.4,4.0); W(((b+0.35,c+2.6),(b+0.35,c+5.4)),[.28,.72],0.9,4.5,6.3)
    for seg in [((b-2,c+2),(b-2,d-2)),((a+2,d-2),(a+2,c+2))]: W(seg,[.5],0.98,1.4,4.0)
    s.band(a+2,b-2,c+2,d-2,3.95,4.3,mat='accent',off=0.14); s.band(a+2,b-2,c+2,d-2,0.35,0.75,mat='trim',off=0.14)
    s.walls(a-0.15,a+3.65,c-0.15,c+5.15,0,5.9,mat='trim')  # vinyl-sided SW ell contrast shell
    W(((a-0.15,c-0.15),(a+3.65,c-0.15)),[.3,.7],0.95,1.4,3.9)
    s.rail(((b+0.85,c+7.4),(b+0.85,d-4.4)),0.3,1.2,n=9); s.rail(((a+2.2,d+1.85),(b-1.2,d+1.85)),0.3,1.2,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m, ridge 9.4 from photos; Overture height 6.3 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
