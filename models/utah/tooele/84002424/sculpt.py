#!/usr/bin/env python3
"""Sharp, John C., House (Off UT 36, Vernon).
Evidence: 1888 two-story brick Italianate side-passage, truncated hip overhang brackets, raised sandstone foundation quoins, long rectangular three projecting bays facade/north/south, facade bay + porch truncated hips cast-iron balustrades, tent-roof three-part south bay chimney, long narrow hood-header windows, one-story rear extension + north addition. Photos viewed: west facade bay/porch, south tent bay.
MATCH: Score 36.6 margin, 3.4m, 194.5m2; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="84002424"; NAME='Sharp, John C., House'; GERS="6bc9de25-7a4e-47ba-a30b-6b294ebb9d20"
ANG=0; EAVE=6.6; TOTAL=8.8
WALL=[0.6, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.72, 0.64, 0.52, 1]; TEXTURE="brick"
ANCHOR=(-112.4349858, 40.0878426125)
FOOTPRINTS=[
 {'gersId': '6bc9de25-7a4e-47ba-a30b-6b294ebb9d20', 'version': 2, 'outline': [[-112.4348846, 40.0877607], [-112.4348836, 40.0878949], [-112.4349659, 40.0878953], [-112.4349661, 40.0878697], [-112.4350304, 40.0878699], [-112.4350306, 40.0878444], [-112.4350623, 40.0878445], [-112.4350629, 40.0877615], [-112.4348846, 40.0877607]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002ea23726d51b5cc0e12f1cbe3b0b444046e40522d51b5cc01b7edc23400b444003d8367bd61b5cc06e7c3727400b444098970d7cd61b5cc098e777503f0b44400331bf89d71b5cc0c26625523f0b444098f0958ad71b5cc081913c7c3e0b44403e8e8b0fd81b5cc01651137d3e0b4440fdcc0f12d81b5cc0882cd2c43b0b44402ea23726d51b5cc0e12f1cbe3b0b4440",-112.4349858,40.0878426125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.6,8.7,-9.1,5.8  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a+2,b-2,c+2,d-2,0,0.9,mat='trim'); s.walls(a+2,b-2,c+2,d-2,0.9,6.6)
    s.roof_hip(a+2,b-2,c+2,d-2,6.6,8.8,2.8,over=0.65); s.box(a+4.5,b-4.5,c+4.5,d-4.5,8.55,8.85,mat='roof')
    s.walls(a,a+2.6,c+4,d-4,0.9,3.8); s.roof_hip(a,a+2.6,c+4,d-4,3.8,5.2,1.2,over=0.4)
    s.walls(a+4,b-4,c,c+2.4,0.9,3.8); s.cone(0,c+1.2,2.6,3.8,5.8,seg=6)
    s.walls(b-2,b,c+3,d-3,0.9,3.6); s.roof_hip(b-2,b,c+3,d-3,3.6,5.0,1.2,over=0.35)
    # identity: openings/features

    W(((a+2,c+2),(a+2,d-2)),[.68],1.25,0.9,3.9,'door')
    W(((a,c+4),(a,d-4)),[.5],1.6,1.5,3.7)
    for seg in [((a+2,c+2),(a+2,d-2)),((b-2,d-2),(b-2,c+2))]:
        W(seg,[.24,.76],0.95,1.6,4.3); W(seg,[.24,.5,.76],0.95,4.7,6.4)
    for seg in [((a+2,d-2),(b-2,d-2)),((b-2,c+2),(a+2,c+2))]:
        W(seg,[.3,.7],0.95,1.6,4.3); W(seg,[.3,.7],0.95,4.7,6.4)
    W(((a+4,c),(b-4,c)),[.5],1.4,1.5,3.7)
    # materials/refinement

    s.band(a+2,b-2,c+2,d-2,6.2,6.65,off=0.24); s.brackets(((a+1.7,c+2),(a+1.7,d-2)),6.25,n=9)
    s.rail(((a,c+4),(a,d-4)),5.15,5.95,n=7)
    s.roof_hip(a-0.2,a+2.8,d-5,d-2,3.7,4.6,0.9,over=0.3)
    for v in (d-4.6,d-2.4): s.column(a+0.3,v,0.9,3.7,0.12)
    s.chimney(0,c+1.2,5.2,7.2,0.75,mat='accent'); s.chimney(b-3.5,0,8.0,9.5,0.85,mat='accent')
    s.steps(((a+2,c+2),(a+2,d-2)),0.68,w=1.9,top=0.9,n=4)
    # Stage 5: projecting bays with tent/hip roofs, balustrades, brackets, quoins, hood windows
    s.walls(a-0.35,a+2.75,c+3.8,d-3.8,0.9,6.35); s.roof_hip(a-0.35,a+2.75,c+3.8,d-3.8,6.35,7.85,1.35,over=0.4)
    W(((a-0.35,c+3.8),(a-0.35,d-3.8)),[.3,.7],0.95,1.6,4.3); W(((a-0.35,c+3.8),(a-0.35,d-3.8)),[.3,.7],0.95,4.7,6.2)
    s.walls(a+3.8,b-3.8,c-0.35,c+2.55,0.9,6.1); s.cone(0,c+1.1,2.85,6.1,8.0,seg=6)
    W(((a+3.8,c-0.35),(b-3.8,c-0.35)),[.28,.72],0.95,1.6,4.3); W(((a+3.8,c-0.35),(b-3.8,c-0.35)),[.28,.72],0.95,4.7,6.0)
    s.walls(b-2.2,b+0.3,c+2.8,d-2.8,0.9,6.1); s.roof_hip(b-2.2,b+0.3,c+2.8,d-2.8,6.1,7.5,1.25,over=0.35)
    W(((b+0.3,c+2.8),(b+0.3,d-2.8)),[.3,.7],0.95,1.6,4.3)
    s.rail(((a-0.5,c+4.1),(a-0.5,d-4.1)),3.85,4.7,n=8)
    s.brackets(((a+1.65,c+2.2),(a+1.65,d-2.2)),6.3,n=10)
    for u,v in [(a+2.25,c+2.25),(a+2.25,d-2.25),(b-2.25,c+2.25),(b-2.25,d-2.25)]:
        for h in (1.2,2.8,4.4,5.8): s.box(u-0.34,u+0.34,v-0.34,v+0.34,h,h+0.7,mat='trim')
    for seg in [((a+2,c+2),(a+2,d-2)),((b-2,d-2),(b-2,c+2))]: W(seg,[.5],0.92,1.6,4.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m, truncated hip 8.8 from photos; Overture ML 5.1 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
