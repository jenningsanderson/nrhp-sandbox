#!/usr/bin/env python3
"""Benson Mill (SW of Mills Junction on UT 138, Mills Junction).
Evidence: Benson Grist Mill: weathered wood-frame 2.5-story gable mill, gable facade paired windows + large central door, shed-roof additions flanking front, exposed framing/vertical boards, stream foreground. Photo viewed (1970, deteriorated); nomination text OCR poor, description from photo + named footprint.
MATCH: Score 109.6 point-in named 'Benson Grist Mill', 137.3m2; strong match. Twin Springs Mill candidate separate, not used.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="72001260"; NAME='Benson Mill'; GERS="20be2d9b-cd55-4eb2-bd43-6e00a50ec40f"
ANG=0; EAVE=6.8; TOTAL=9.6
WALL=[0.5, 0.4, 0.3, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-112.29724482000002, 40.65077402)
FOOTPRINTS=[
 {'gersId': '20be2d9b-cd55-4eb2-bd43-6e00a50ec40f', 'version': 4, 'outline': [[-112.2972631, 40.6506872], [-112.2971528, 40.6507727], [-112.2972165, 40.6508199], [-112.2972407, 40.6508379], [-112.297351, 40.6507524], [-112.2972631, 40.6506872]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000af33cf5b06135cc081f6d9b7495344408d7a2d8d04135cc097d013854c53444039d55a9805135cc0020b05114e5344409262dbfd05135cc0a8bf03a84e534440b51b7dcc07135cc092e5c9da4b534440af33cf5b06135cc081f6d9b749534440",-112.29724482000002,40.65077402)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-9.0,7.8,-9.6,7.1  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+3,b-3,c+3,d-1,0,6.8); s.roof_gable(a+3,b-3,c+3,d-1,6.8,9.6,axis='v',over=0.55)
    s.walls(a,a+4,c,c+5,0,3.4); s.roof_shed_u(a,a+4,c,c+5,2.9,3.9,over=0.35)
    s.walls(b-4,b,c,c+5,0,3.2); s.roof_shed_u(b-4,b,c,c+5,3.7,2.7,over=0.35)
    # identity: openings/features

    W(((a+3,c+3),(b-3,c+3)),[.5],1.9,0,3.4,'door')
    W(((a+3,c+3),(b-3,c+3)),[.24,.76],1.05,1.6,4.2); W(((a+3,c+3),(b-3,c+3)),[.24,.5,.76],1.0,4.8,6.6); W(((a+3,c+3),(b-3,c+3)),[.5],0.9,7.4,8.8)
    for seg in [((b-3,c+3),(b-3,d-1)),((a+3,d-1),(a+3,c+3)),((a+3,d-1),(b-3,d-1))]:
        W(seg,[.3,.7],1.0,1.8,4.4); W(seg,[.3,.7],1.0,4.9,6.6)
    W(((a,c),(a+4,c)),[.5],1.2,0,2.7,'door'); W(((b-4,c),(b,c)),[.5],1.4,0.8,2.8)
    # materials/refinement

    s.band(a+3,b-3,c+3,d-1,6.45,6.8,off=0.14)
    for u in (a+3.4,b-3.4): s.box(u-0.25,u+0.25,c+2.8,c+3.25,0,6.8,mat='accent')
    s.chimney(0,d-3,7.2,10.0,0.78,mat='accent')
    s.steps(((a+3,c+3),(b-3,c+3)),0.5,w=2.2,top=0.5,n=3)
    # Stage 5: weathered vertical boards/exposed framing, gable paired windows/door, shed roofs
    for u in (a+3.6,a+5.2,a+6.8,0,1.8,3.4,b-3.6):
        s.box(u-0.14,u+0.14,c+2.78,c+3.22,0,6.8,mat='accent')
    for h in (2.2,4.4): s.band(a+3,b-3,c+3,d-1,h,h+0.18,mat='accent',off=0.1)
    W(((a+3,c+3),(b-3,c+3)),[.5],2.15,0,3.6,'door')
    W(((a+3,c+3),(b-3,c+3)),[.24,.76],1.15,4.75,6.7); W(((a+3,c+3),(b-3,c+3)),[.5],1.0,7.3,8.9)
    for seg in [((b-3,c+3),(b-3,d-1)),((a+3,d-1),(a+3,c+3))]: W(seg,[.5],0.98,1.8,4.4)
    s.roof_shed_u(a-0.25,a+4.25,c-0.25,c+5.25,2.85,4.0,over=0.3); s.roof_shed_u(b-4.25,b+0.25,c-0.25,c+5.25,3.85,2.65,over=0.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m, ridge 9.6 from photo; Overture ML 4.2 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
