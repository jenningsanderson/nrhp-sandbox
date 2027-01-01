#!/usr/bin/env python3
"""Scipio Cooperative Mercantile Institution Building (130 North State St., Scipio).
Evidence: 1883 1.5-story vernacular Victorian cooperative mercantile store, recently retail/museum. NPS Text/Photos NOT digitized (placeholder PNG returned); evidence from secondary summary + footprint only: material/openings inferred, labelled. Storefront west to State St inferred from address/footprint axis.
MATCH: Point-in-footprint score 90, 197.7m2 23x9m E-W; strong footprint match, identity of form held for lack of digitized nomination.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="100005544"; NAME='Scipio Cooperative Mercantile Institution Building'; GERS="e8459c1b-7962-4162-9db1-93d470d72457"
ANG=0; EAVE=4.8; TOTAL=7.6
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.103626625, 39.2468639)
FOOTPRINTS=[
 {'gersId': 'e8459c1b-7962-4162-9db1-93d470d72457', 'version': 1, 'outline': [[-112.1034957, 39.2469028], [-112.1037567, 39.2469045], [-112.1037575, 39.246825], [-112.1034966, 39.2468233], [-112.1034957, 39.2469028]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b4b16dac9f065cc03aa5cd829a9f43406b4f24f3a3065cc01c5e10919a9f4340be4d7ff6a3065cc0e86a2bf6979f4340d20f34b09f065cc006b2e8e7979f4340b4b16dac9f065cc03aa5cd829a9f4340",-112.103626625,39.2468639)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-11.3,11.3,-4.5,4.5  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,b,c,d,0,4.8); s.roof_gable(a,b,c,d,4.8,7.6,axis='u',over=0.45)
    # identity: openings/features

    W(((a,c),(a,d)),[.5],1.6,0,3.1,'door'); W(((a,c),(a,d)),[.18,.82],1.7,0.8,3.2); W(((a,c),(a,d)),[.5],1.0,4.9,6.5)
    for seg in [((a,d),(b,d)),((b,c),(a,c))]:
        W(seg,[.18,.42,.66,.88],1.05,1.3,3.6); W(seg,[.3,.7],0.95,4.4,6.0)
    W(((b,c),(b,d)),[.5],1.2,0,2.9,'door'); W(((b,c),(b,d)),[.5],0.95,4.9,6.5)
    # materials/refinement

    s.band(a,b,c,d,4.45,4.8,off=0.16); s.band(a,b,c,d,3.35,3.6,off=0.1)
    s.box(a-0.25,a+0.25,c,d,4.8,5.5,mat='trim')
    s.chimney(b-2.5,0,7.0,8.4,0.8,mat='accent')
    s.steps(((a,c),(a,d)),0.5,w=2.0,top=0.45,n=3)
    # Stage 5: storefront hierarchy only; nomination still not digitized in cache
    W(((a,c),(a,d)),[.18,.82],1.85,0.55,3.35); s.band(a,a+0.2,c,d,3.4,3.75,mat='accent',off=0.16)
    for v in (c+0.5,d-0.5): s.column(a-0.35,v,0,3.45,0.13)
    s.roof_hip(a-0.9,a+0.4,c+0.3,d-0.3,3.45,4.15,0.7,over=0.2)
    for seg in [((a,d),(b,d)),((b,c),(a,c))]: W(seg,[.3,.54,.78],1.0,1.3,3.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m 1.5 stories, ridge 7.6 inferred; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
