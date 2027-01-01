#!/usr/bin/env python3
"""Wendover Air Force Base (S of Wendover off U.S. 40, Wendover).
Evidence: Wendover Air Force Base record: matched building is Enola Gay Hangar only, rest of base complex NOT modelled. Photo viewed: large arched hangar with sliding doors, adjoining low frame buildings taxiway. Hangar form from photo/footprint; nomination text history-focused.
MATCH: Score 120 point-in named 'Enola Gay Hangar', 3821.8m2 65x59m; complex record, identity held, other base buildings flagged not modelled.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="75001827"; NAME='Wendover Air Force Base'; GERS="003b2f42-a278-4770-a24e-8d28f0046fee"
ANG=0; EAVE=9.0; TOTAL=14.5
WALL=[0.7, 0.68, 0.62, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-114.02933433999999, 40.728229039999995)
FOOTPRINTS=[
 {'gersId': '003b2f42-a278-4770-a24e-8d28f0046fee', 'version': 1, 'outline': [[-114.0288705, 40.7284547], [-114.0296413, 40.7284571], [-114.0296417, 40.7283854], [-114.0296442, 40.7279249], [-114.028874, 40.7279231], [-114.0288705, 40.7284547]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000006d54a703d9815cc00a8fec003e5d444019879fa4e5815cc0fe840e153e5d444043064da6e5815cc023f197bb3b5d44400861c9b0e5815cc0d7b8a3a42c5d44401a6d5512d9815cc060408a952c5d44406d54a703d9815cc00a8fec003e5d4440",-114.02933433999999,40.728229039999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-26.1,39.1,-33.8,25.2  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+4,b-4,c+4,d-4,0,6.2)  # arch springing; segmented arch below in Stage 5
    s.walls(a,a+6,c+10,c+24,0,4.2); s.roof_gable(a,a+6,c+10,c+24,4.2,6.0,axis='v',over=0.35)
    # identity: openings/features

    W(((a+4,c+4),(b-4,c+4)),[.5],18.0,0,8.2,'door')
    W(((a+4,d-4),(b-4,d-4)),[.5],18.0,0,8.2,'door')
    for seg in [((b-4,c+4),(b-4,d-4)),((a+4,d-4),(a+4,c+4))]:
        W(seg,[.16,.36,.56,.76,.92],1.6,5.5,8.0)
    W(((a,c+10),(a,c+24)),[.3,.7],1.1,1.2,3.4)
    # materials/refinement

    s.band(a+4,b-4,c+4,d-4,5.85,6.25,off=0.25)
    for t in [.08,.24,.4,.56,.72,.88]:
        v=c+4+(d-c-8)*t; s.box(b-4.3,b-3.7,v-0.5,v+0.5,0,6.2,mat='accent'); s.box(a+3.7,a+4.3,v-0.5,v+0.5,0,6.2,mat='accent')
    for u in (-18,-9,0,9,18): s.box(u-0.35,u+0.35,c+3.7,c+4.3,0,8.2,mat='accent')
    # Stage 5: true segmented arched profile to 14.5m, full-height sliding doors, low annex
    _u0,_u1=a+4,b-4; _seg=[(0.0,6.2),(0.14,10.6),(0.3,13.1),(0.5,14.5),(0.7,13.1),(0.86,10.6),(1.0,6.2)]
    for (_t0,_h0),(_t1,_h1) in zip(_seg,_seg[1:]):
        s.roof_shed_u(_u0+(_u1-_u0)*_t0,_u0+(_u1-_u0)*_t1,c+4,d-4,_h0,_h1,over=0.35)
    for _v in (c+3.85,d-4.15):
        for _t,_h in _seg[1:-1]:
            _u=_u0+(_u1-_u0)*_t; s.box(_u-0.55,_u+0.55,_v,_v+0.35,6.0,_h,mat='wall')
    for _v in (c+3.8,d-4.2):
        for (_t0,_h0),(_t1,_h1) in zip(_seg,_seg[1:]):
            s.box(_u0+(_u1-_u0)*_t0,_u0+(_u1-_u0)*_t1,_v,_v+0.4,5.9,min(_h0,_h1),mat='wall')
    for _v,_sgn in ((c+4,-1),(d-4,1)):
        s.box(-11,11,_v+_sgn*0.05,_v+_sgn*0.45,0,9.6,mat='accent')
        for _u in (-8.25,-4.4,0,4.4,8.25): s.box(_u-0.32,_u+0.32,_v+_sgn*0.4,_v+_sgn*0.72,0,9.6,mat='trim')
    for seg in [((b-4,c+4),(b-4,d-4)),((a+4,d-4),(a+4,c+4))]: W(seg,[.26,.46,.66,.84],1.5,4.2,6.0)
    s.walls(a-0.4,a+6.4,c+9.6,c+24.4,0,4.35); s.box(a-0.7,a+6.7,c+9.3,c+24.7,4.35,4.7,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m hangar walls, arch top 14.5 from photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
