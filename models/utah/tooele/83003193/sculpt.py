#!/usr/bin/env python3
"""Ophir Town Hall (43 S. Main St., Ophir).
Evidence: Ophir Town Hall two-story rectangular 26ft5x24ft6 false-front frame clapboard, belfry on gable ridge near front, concrete basement jail cells windows, wood shingle roof later corrugated steel, unadorned false-front facade. Photos viewed: dark wood false front, belfry tower front, hillside.
MATCH: REASSIGNED: top b3c54524 314.3m2 merged hillside complex rejected; chosen cbc57654 (23.2m, 118.9m2 rotated rectangle) still ~2x 59m2 hall, sculpted within, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="83003193"; NAME='Ophir Town Hall'; GERS="cbc57654-13cb-4502-a3e1-8ee815900961"
ANG=0; EAVE=6.4; TOTAL=10.2
WALL=[0.36, 0.27, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-112.2537542, 40.370293225)
FOOTPRINTS=[
 {'gersId': 'cbc57654-13cb-4502-a3e1-8ee815900961', 'version': 5, 'outline': [[-112.2538117, 40.3702359], [-112.2536637, 40.370273], [-112.2536967, 40.37035], [-112.2538447, 40.370314], [-112.2538117, 40.3702359]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e6b56d733e105cc00e27d5e3632f4440acebab063c105cc0c0cb0c1b652f44409a6615913c105cc06c09f9a0672f4440d430d7fd3e105cc01fa0fb72662f4440e6b56d733e105cc00e27d5e3632f4440",-112.2537542,40.370293225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-7.7,7.7,-6.3,6.3  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a+2,b-2,c+2,d-2,0,1.6,mat='trim'); s.walls(a+2,b-2,c+2,d-2,1.6,6.4)
    s.roof_gable(a+2,b-2,c+2,d-2,6.4,8.6,axis='v',over=0.4)
    # identity: openings/features

    W(((a+2,d-2),(b-2,d-2)),[.35],1.25,1.6,4.3,'door'); W(((a+2,d-2),(b-2,d-2)),[.72],1.05,2.2,4.6); W(((a+2,d-2),(b-2,d-2)),[.35,.72],1.0,4.9,6.2)
    for seg in [((b-2,c+2),(b-2,d-2)),((a+2,d-2),(a+2,c+2)),((a+2,c+2),(b-2,c+2))]:
        W(seg,[.3,.7],0.95,2.2,4.6); W(seg,[.3,.7],0.7,0.45,1.25)
    # materials/refinement

    s.box(a+1.7,b-1.7,d-2.3,d-1.7,6.4,8.0,mat='wall')
    s.box(-1.35,1.35,d-4.35,d-1.65,7.95,8.25,mat='trim'); s.pyramid(0,d-3,1.7,1.7,9.35,10.85)
    for du in (-0.85,0.85):
        for dv in (-0.85,0.85): s.column(du,d-3+dv,8.2,9.2,0.11)
    s.band(a+2,b-2,c+2,d-2,6.05,6.4,off=0.14)
    s.steps(((a+2,d-2),(b-2,d-2)),0.35,w=1.8,top=1.6,n=5)
    # Stage 5: dark clapboard false front, solid open belfry on ridge, basement jail windows
    s.walls(a+1.65,b-1.65,d-2.45,d-1.55,6.35,8.15)
    for du in (-1.05,1.05):
        for dv in (-1.05,1.05): s.column(du,d-3+dv,8.25,9.35,0.14)
    s.rail(((-1.05,d-4.05),(1.05,d-4.05)),8.25,8.95,n=6); s.rail(((-1.05,d-1.95),(1.05,d-1.95)),8.25,8.95,n=6)
    W(((a+2,d-2),(b-2,d-2)),[.35],1.35,1.6,4.4,'door'); W(((a+2,d-2),(b-2,d-2)),[.35,.72],1.0,4.85,6.25)
    for seg in [((b-2,c+2),(b-2,d-2)),((a+2,d-2),(a+2,c+2)),((a+2,c+2),(b-2,c+2))]:
        W(seg,[.3,.7],0.75,0.4,1.3)
    s.band(a+2,b-2,c+2,d-2,0,1.62,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m two stories+basement, ridge 8.6, belfry 10.2 from photos; Overture ML 4.5 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
