#!/usr/bin/env python3
"""Oatman Drug Company Building (05001064), 1 Main St., Oatman.
Evidence: 120x30ft two-story Western vernacular wood/tin building, boomtown false front (clapboard, corbels/moulding) beyond front gable, corrugated-tin front-gable roof, board-and-batten/clapboard walls, storefront bay windows 3/3 with single-light side bays + transoms, swinging entrance doors, 1/1 wood windows, wrap-around first-story porch on 4x4 posts with corbels, second-story balcony on Main St facade with corrugated-tin roof and wood railing, 2/2 balcony door beside 4/4 window. Photos 1-3 viewed.
MATCH: Chosen 289.9m2 (30.8x11.1m) score36.3 dist3.7m: 120x30ft plan convergence. Point-in 122.5m2 segment (23.2x6.6m) explicitly rejected as partial/adjacent strip, too narrow for 30ft width. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30.8m at 64.5deg, v depth 11.1m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05001064"; NAME="Oatman Drug Company Building"; GERS="9537df2e-1c6a-46ba-b2fa-1d547f11d71c"
ANG=64.5; EAVE=6.8; TOTAL=8.6; W=30.8; D=11.1
WALL=[0.52, 0.44, 0.36, 1]; ROOF=[0.55, 0.56, 0.58, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.38261997,35.02589485)
FOOTPRINTS=[
 {'gersId': '9537df2e-1c6a-46ba-b2fa-1d547f11d71c', 'version': 1, 'outline': [[-114.3827283, 35.0258019], [-114.3826183, 35.0257593], [-114.3824733, 35.02601], [-114.3825593, 35.0260433], [-114.3826583, 35.0258726], [-114.3826823, 35.025882], [-114.3827283, 35.0258019]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003cf0d69e7e985cc05b56067a4d834140795677d17c985cc0af88ab144c834140f7c54a717a985cc03aafb14b54834140f69100da7b985cc0d4e3086355834140c0023d797d985cc0666e19cb4f83414084d0e6dd7d985cc00dc7f319508341403cf0d69e7e985cc05b56067a4d834140",-114.38261997,35.02589485)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.25,1.0,3.9,5.9,'rect')
    s.win(F,0.75,1.0,3.9,5.9,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.14,1.0,3.9,5.9,'rect')
    s.win(Lf,0.29,1.0,3.9,5.9,'rect')
    s.win(Lf,0.43,1.0,3.9,5.9,'rect')
    s.win(Lf,0.57,1.0,3.9,5.9,'rect')
    s.win(Lf,0.71,1.0,3.9,5.9,'rect')
    s.win(Lf,0.86,1.0,3.9,5.9,'rect')
    s.win(Rt,0.14,1.0,3.9,5.9,'rect')
    s.win(Rt,0.29,1.0,3.9,5.9,'rect')
    s.win(Rt,0.43,1.0,3.9,5.9,'rect')
    s.win(Rt,0.57,1.0,3.9,5.9,'rect')
    s.win(Rt,0.71,1.0,3.9,5.9,'rect')
    s.win(Rt,0.86,1.0,3.9,5.9,'rect')
    s.win(Bk,0.33,1.0,3.9,5.9,'rect')
    s.win(Bk,0.67,1.0,3.9,5.9,'rect')
    # Stage 3: materials/refinement + documented features
    # false front at -u end (Main St), balcony + porch along +v long side
    s.box(-W2-0.35,-W2+0.15,-D2,D2,0,8.2,mat='wall')
    s.box(-W2-0.45,-W2+0.25,-D2-0.1,D2+0.1,8.2,8.6,mat='trim')
    s.win(Lf,0.28,2.2,0.5,3.0); s.win(Lf,0.72,2.2,0.5,3.0); s.win(Lf,0.5,1.6,0.3,3.1,'door')
    s.win(Lf,0.5,2.4,3.3,3.8)  # transom band
    s.box(-W2,W2,D2,D2+1.7,3.25,3.45,mat='trim')  # balcony deck
    s.rail(((-W2,D2+1.65),(W2,D2+1.65)),3.45,4.35,n=16)
    s.roof_shed_v(-W2,W2,D2,D2+1.8,6.1,5.55,over=0.1)  # balcony tin roof
    for i in range(9): s.column(-W2+1+i*(W-2)/8,D2+1.55,0,3.25,0.09,mat='accent')  # porch posts
    s.box(-W2,W2,D2,D2+1.8,0,0.22,mat='trim')
    # Stage 5 fix: wrap porch + balcony + storefront legible on long elevation
    s.box(-W2-1.8,-W2,D2-0.2,D2+1.8,0,0.24,mat='trim')  # porch wraps false-front end
    s.roof_shed_u(-W2-1.9,-W2+0.1,-D2,D2+1.8,2.95,3.35,over=0.1)
    for v in (-D2+0.6,-1.5,2.0,D2+1.4): s.column(-W2-1.55,v,0.24,3.1,0.11,mat='accent')
    s.rail(((-W2-1.7,-D2+0.3),(-W2-1.7,D2+1.65)),0.24,1.1,n=10)
    for i in range(9):
        u=-W2+1+i*(W-2)/8; s.column(u,D2+1.55,3.45,5.65,0.09,mat='accent')  # balcony posts to tin roof
        s.box(u-0.3,u+0.3,D2+1.25,D2+1.7,3.0,3.3,mat='trim')  # corbels under balcony
    for i in range(6):  # storefront bay windows + upper 1/1 rhythm on long wall
        u=-W2+3.2+i*4.9
        s.box(u-1.15,u+1.15,D2,D2+0.5,0.45,3.05,mat='wall'); s.win(F,(u+W2)/W,1.9,0.7,2.85)
        s.win(F,(u+W2)/W,1.0,4.15,6.05)
    for i in range(7): s.box(-W2-0.55,-W2+0.05,-D2+0.7+i*1.55,-D2+1.15+i*1.55,7.55,8.2,mat='trim')  # false-front corbels
    s.box(-W2-0.5,-W2+0.1,-D2,D2,6.55,7.35,mat='accent')  # sign band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.6m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
