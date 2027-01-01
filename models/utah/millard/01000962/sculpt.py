#!/usr/bin/env python3
"""Robins, Merien, and Rosabelle, House (110 West 200 North, Scipio).
Evidence: 1900 1.5-story beige brick central-block-with-projecting-bays, stone foundation, multiple gables, cross gable N-S, square SE bay with tall pointed hip 'witches hat', red rock-faced brick water table/stringcourse/hoods, NE porch (Tuscan columns) + SW porch, diamond/keyhole stained glass, two chimneys. NPS Text Sec.7 + Photos viewed.
MATCH: Point-in-footprint score 90, 174.4m2; strong match, margin over 17.8.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="01000962"; NAME='Robins, Merien, and Rosabelle, House'; GERS="dc2320aa-da60-4151-8db0-99ed90036141"
ANG=0; EAVE=5.2; TOTAL=8.6
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.58, 0.2, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.1064193, 39.248618525)
FOOTPRINTS=[
 {'gersId': 'dc2320aa-da60-4151-8db0-99ed90036141', 'version': 2, 'outline': [[-112.1063308, 39.2486714], [-112.1065129, 39.248666], [-112.1065078, 39.2485656], [-112.1063257, 39.2485711], [-112.1063308, 39.2486714]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ae23b31fce065cc0ab39e576d49f434089867b1bd1065cc046d09849d49f434036711706d1065cc08f7461ffd09f43405b0e4f0ace065cc0899d842dd19f4340ae23b31fce065cc0ab39e576d49f4340",-112.1064193,39.248618525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-8.1,8.1,-5.9,5.8  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a,b,c,d,0,0.6,mat='trim'); s.walls(a+1,b-2,c+1,d-1,0.6,5.2)
    s.roof_gable(a+1,b-2,c+1,d-1,5.2,7.8,axis='u',over=0.5)
    s.walls(-2,2.5,c,c+3,0.6,5.2); s.roof_gable(-2,2.5,c,c+3,5.2,7.6,axis='v',over=0.4)
    s.walls(b-3.2,b,c,c+3.4,0.6,5.4); s.cone(b-1.6,c+1.7,2.5,5.4,8.6,seg=4)
    # identity: openings/features

    for seg in [((a+1,c+1),(b-2,c+1)),((b-2,d-1),(a+1,d-1))]:
        W(seg,[.2,.5,.8],1.0,1.3,3.6); W(seg,[.2,.5,.8],1.0,4.0,5.9)
    W(((b-2,c+1),(b-2,d-1)),[.35,.7],1.0,1.3,3.6); W(((b-2,c+1),(b-2,d-1)),[.5],1.1,0.6,3.2,'door')
    W(((a+1,d-1),(a+1,c+1)),[.3,.7],1.0,1.3,3.6)
    W(((b,c),(b,c+3.4)),[.5],1.1,1.3,3.8); W(((b-3.2,c),(b,c)),[.5],1.1,1.3,3.8)
    W(((-2,c),(2.5,c)),[.5],0.65,4.6,5.6,'disc')
    # materials/refinement

    s.band(a+1,b-2,c+1,d-1,0.9,1.25,mat='accent',off=0.1); s.band(a+1,b-2,c+1,d-1,3.7,4.0,mat='accent',off=0.1)
    s.roof_hip(b-2.5,b+0.3,d-3.6,d-0.4,3.3,4.2,1.0,over=0.3)
    for u,v in [(b-0.2,d-3.3),(b-0.2,d-1.8),(b-0.2,d-0.7)]: s.column(u,v,0.6,3.3,0.15)
    s.roof_hip(a-0.2,a+3.6,c-0.2,c+2.2,3.1,3.9,0.9,over=0.3)
    for u in (a+0.3,a+1.8,a+3.3): s.column(u,c+0.2,0.6,3.1,0.11)
    s.chimney(-3,0,7.2,8.6,0.8,mat='accent'); s.chimney(3.5,0.5,7.2,8.6,0.8,mat='accent')
    s.steps(((b-2,c+1),(b-2,d-1)),0.5,w=1.7,top=0.6,n=3)
    # Stage 5: denser tall sash in gaps, red bands/hoods, bay glazing, porch rails
    for seg in [((a+1,c+1),(b-2,c+1)),((b-2,d-1),(a+1,d-1))]:
        W(seg,[.35,.65],0.95,1.3,3.6); W(seg,[.35,.65],0.95,4.0,5.7)
        s.seg((seg[0][0]+(seg[1][0]-seg[0][0])*.08,seg[0][1]),(seg[0][0]+(seg[1][0]-seg[0][0])*.92,seg[1][1]),3.62,3.85,'accent',0.12)
    W(((b,c),(b,c+3.4)),[.22,.78],0.85,1.3,3.9); W(((b-3.2,c),(b,c)),[.22,.78],0.85,1.3,3.9)
    W(((b-3.2,c+3.4),(b,c+3.4)),[.5],0.9,1.3,3.9)
    s.cone(b-1.6,c+1.7,2.15,5.35,8.75,seg=4)
    s.band(a+1,b-2,c+1,d-1,0.6,0.95,mat='accent',off=0.14)
    s.rail(((b-0.2,d-3.3),(b-0.2,d-0.7)),0.6,1.5,n=8); s.rail(((a+0.3,c+0.2),(a+3.3,c+0.2)),0.6,1.5,n=9)
    W(((-2,c),(2.5,c)),[.28,.72],0.55,2.0,3.4,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m 1.5 stories, ridge 7.8, bay spire 8.6 from photos; Overture ML 3.9 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
