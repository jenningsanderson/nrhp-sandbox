#!/usr/bin/env python3
"""Partridge, Edward and Elizabeth, House (10 S. 200 West, Fillmore).
Evidence: 1871-72 reddish sandstone house 20x34ft 1.5 stories full basement, central passage, thick stone walls, paired diagonal brick chimney stacks both ridge ends, hip-roofed entry porch, multi-light casement windows 33x69in, Gothic Revival brackets. NPS Text Sec.7 + Photos viewed.
MATCH: Point-in-footprint score 90, 236.8m2 trace larger than 63m2 house (includes yard/additions); house sculpted within, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="93000414"; NAME='Partridge, Edward and Elizabeth, House'; GERS="3b128b80-038b-4243-999b-4d1b4a535305"
ANG=0; EAVE=5.6; TOTAL=8.6
WALL=[0.62, 0.36, 0.26, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-112.329633625, 38.968394)
FOOTPRINTS=[
 {'gersId': '3b128b80-038b-4243-999b-4d1b4a535305', 'version': 2, 'outline': [[-112.329539, 38.968279], [-112.329536, 38.968484], [-112.329637, 38.968485], [-112.329638, 38.968429], [-112.329717, 38.96843], [-112.329717, 38.968383], [-112.329642, 38.968382], [-112.329643, 38.96828], [-112.329539, 38.968279]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006bf0be2a17155cc0a933f790f07b4340b3b6291e17155cc08159a148f77b43404da3c9c518155cc052d50451f77b43403561fbc918155cc0bebf417bf57b4340dbfb54151a155cc08e3ba583f57b4340dbfb54151a155cc04e8061f9f37b4340d658c2da18155cc07d04fef0f37b4340be16f4de18155cc079af5a99f07b43406bf0be2a17155cc0a933f790f07b4340",-112.329633625,38.968394)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-7.2,8.4,-12.7,10.1  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a+3,b-3,c+5,d-5,0,1.2,mat='trim'); s.walls(a+3,b-3,c+5,d-5,1.2,5.6)
    s.roof_gable(a+3,b-3,c+5,d-5,5.6,8.6,axis='v',over=0.5)
    # identity: openings/features

    W(((b-3,c+5),(b-3,d-5)),[.5],1.2,1.2,3.8,'door')
    for seg in [((b-3,c+5),(b-3,d-5)),((a+3,d-5),(a+3,c+5))]:
        W(seg,[.22,.78],0.95,1.7,4.1); W(seg,[.22,.78],0.9,4.5,6.3)
    for seg in [((a+3,d-5),(b-3,d-5)),((b-3,c+5),(a+3,c+5))]:
        W(seg,[.3,.7],0.95,1.7,4.1); W(seg,[.5],0.9,5.9,7.3)
    # materials/refinement

    s.roof_hip(b-3.2,b+0.2,c+7,d-7,3.9,4.9,1.1,over=0.3)
    for v in (c+7.6,0,d-7.6): s.column(b-0.3,v,1.2,3.9,0.13)
    s.band(a+3,b-3,c+5,d-5,5.25,5.6,off=0.15)
    for v in (c+5.8,d-5.8):
        s.chimney(-0.9,v,7.6,9.3,0.7,mat='accent'); s.chimney(0.9,v,7.6,9.3,0.7,mat='accent')
    s.steps(((b-3,c+5),(b-3,d-5)),0.5,w=1.8,top=1.2,n=5)
    # Stage 5: hip entry porch + balcony (not awning), casements, Gothic brackets, red stone
    s.box(b-3.1,b+0.35,c+6.8,d-6.8,3.75,4.0,mat='trim'); s.roof_hip(b-3.3,b+0.55,c+6.6,d-6.6,5.55,6.55,1.15,over=0.3)
    for v in (c+7.4,0,d-7.4): s.column(b+0.15,v,4.0,5.55,0.12)
    s.rail(((b+0.15,c+7.4),(b+0.15,d-7.4)),4.0,4.9,n=10)
    for seg in [((b-3,c+5),(b-3,d-5)),((a+3,d-5),(a+3,c+5))]: W(seg,[.5],0.92,1.7,4.1)
    for seg in [((a+3,d-5),(b-3,d-5)),((b-3,c+5),(a+3,c+5))]: W(seg,[.5],0.92,1.7,4.1)
    s.brackets(((b-2.75,c+5.3),(b-2.75,d-5.3)),5.3,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m incl basement, ridge 8.6 from photos; Overture ML 3.0 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
