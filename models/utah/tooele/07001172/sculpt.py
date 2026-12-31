#!/usr/bin/env python3
"""Davis, David E. House (400 E. UT 199, Rush Valley).
Evidence: 1883-85 brick crosswing/central-passage house, stone foundation, gable roof asphalt (orig cedar), 6/6 sash, full-width front porch ~10ft deep six wood posts on nailer board, rear wing chimney retained (gable chimneys removed), frame outbuildings not modelled. NPS Text Sec.7 amendment + Photos viewed.
MATCH: REASSIGNED: top b768310d 102m2 rejected; chosen 18f6debb (42.9m north of NRHP road point, 163.9m2 diagonal rectangle) crosswing size/orientation convergence north of UT-199. Identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="07001172"; NAME='Davis, David E. House'; GERS="18f6debb-fc5c-4d03-8df5-f07236d97e54"
ANG=0; EAVE=5.4; TOTAL=8.4
WALL=[0.6, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.440032275, 40.33712145)
FOOTPRINTS=[
 {'gersId': '18f6debb-fc5c-4d03-8df5-f07236d97e54', 'version': 5, 'outline': [[-112.4401048, 40.337198], [-112.4400598, 40.33703], [-112.4399598, 40.3370449], [-112.4400047, 40.3372129], [-112.4401048, 40.337198]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000002b452ad2a1c5cc06823d74d292b4440325294f0291c5cc0ace28dcc232b44408023264d281c5cc04d648b49242b444086257909291c5cc008a5d4ca292b444002b452ad2a1c5cc06823d74d292b4440",-112.440032275,40.33712145)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.2,6.1,-10.1,10.1  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+1,b-1,c+4,d-1,0,5.4); s.roof_gable(a+1,b-1,c+4,d-1,5.4,8.4,axis='u',over=0.5)
    s.walls(a+2.5,b-2.5,c,c+5,0,4.6); s.roof_gable(a+2.5,b-2.5,c,c+5,4.6,7.2,axis='v',over=0.45)
    # identity: openings/features

    W(((a+1,c+4),(b-1,c+4)),[.5],1.2,0.3,3.3,'door'); W(((a+1,c+4),(b-1,c+4)),[.18,.82],1.05,1.3,3.8); W(((a+1,c+4),(b-1,c+4)),[.18,.5,.82],1.0,4.2,6.0)
    for seg in [((b-1,c+4),(b-1,d-1)),((a+1,d-1),(a+1,c+4)),((a+1,d-1),(b-1,d-1))]:
        W(seg,[.3,.7],1.0,1.3,3.8); W(seg,[.3,.7],1.0,4.2,6.0)
    W(((a+2.5,c),(b-2.5,c)),[.35,.7],1.0,1.3,3.6)
    # materials/refinement

    s.roof_shed_v(a+0.6,b-0.6,c+1.2,c+4.2,3.1,3.9,over=0.3)
    for u in (a+1.2,a+3.4,0,b-3.4,b-1.2): s.column(u,c+1.7,0.3,3.25,0.13)
    s.band(a+1,b-1,c+4,d-1,5.05,5.4,off=0.15)
    s.chimney(0,c+2,4.8,8.0,0.85,mat='accent')
    s.steps(((a+1,c+4),(b-1,c+4)),0.5,w=1.9,top=0.5,n=3)
    # Stage 5: full-width 10ft porch, six posts, regular 6/6, stone foundation
    s.box(a+0.55,b-0.55,c+0.9,c+4.25,0,0.42,mat='trim')
    s.roof_shed_v(a+0.35,b-0.35,c+0.75,c+4.45,3.35,4.25,over=0.35)
    for u in (a+1.0,a+3.1,a+5.2,1.1,3.2,b-1.0): s.column(u,c+1.25,0.42,3.5,0.15)
    s.rail(((a+1.0,c+1.25),(b-1.0,c+1.25)),0.42,1.3,n=14)
    W(((a+1,c+4),(b-1,c+4)),[.36,.64],1.0,1.3,3.8)
    for seg in [((b-1,c+4),(b-1,d-1)),((a+1,d-1),(a+1,c+4)),((a+1,d-1),(b-1,d-1))]: W(seg,[.5],0.98,1.3,3.8)
    s.band(a+1,b-1,c+4,d-1,0,0.65,mat='trim',off=0.14)
    s.steps(((a+1,c+4),(b-1,c+4)),0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m, ridge 8.4 from photos; Overture ML 2.0 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
