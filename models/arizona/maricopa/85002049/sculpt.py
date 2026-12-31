#!/usr/bin/env python3
"""Brown's Pharmacy (85002049), 1000 E. Pierce, Phoenix.
Evidence: 1929 1-story L-shaped 60x50ft brick/stucco Spanish Colonial Revival grocery/pharmacy, flat roof clay-tile trim, diagonal corner entry iron gate, metal canopies, large display windows, green/black glazed tile below windows, pilasters. Text not digitized; form in Photos PDF.
MATCH: GERS 6edd2e0c-fc01-487a-95f1-b05eaaf0a828 v1 score 90.0 dist 0.0m area 309.5m2. footprint 9.9x32m vs form L 18x15m dims mismatch flagged; point-in-footprint identity held for judge. Anchor=footprint ring vertex-mean, never NRHP point. Frame u=east v=north (Phoenix grid), rects explicit below within footprint bbox.
No procedural generator; explicit dimensions/features from evidence."""
import sys
from pathlib import Path
REF="85002049"; NAME="Brown's Pharmacy"; GERS="6edd2e0c-fc01-487a-95f1-b05eaaf0a828"
EAVE=4.6; TOTAL=4.7
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.14,0.18,0.22,1]; TEXTURE="stucco"
ANCHOR=(-112.06034880,33.45609195)
FOOTPRINTS=[{'gersId': '6edd2e0c-fc01-487a-95f1-b05eaaf0a828', 'version': 1, 'outline': [[-112.0602954, 33.455948], [-112.0602977, 33.4562365], [-112.0604022, 33.4562359], [-112.0603999, 33.4559474], [-112.0602954, 33.455948]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005ac63ce1db035cc09b560a815cba40408a61e2eadb035cc0ea5e27f565ba4040d06630a1dd035cc06de11ef065ba4040a0cb8a97dd035cc01ed9017c5cba40405ac63ce1db035cc09b560a815cba4040",-112.06034880,33.45609195)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    # L-plan within footprint bbox: south bar full width + west north wing, NE notch
    s.B.c=[0, -7.4]
    for i in range(6): s.seg((-4.8+9.6*i/6,0),(-4.8+9.6*(i+1)/6,0),0,4.6,mat='wall')
    for i in range(6): s.seg((4.8-9.6*i/6,-14.8),(4.8-9.6*(i+1)/6,-14.8),0,4.6,mat='wall')
    for i in range(9): s.seg((4.8,-14.8+14.8*i/9),(4.8,-14.8+14.8*(i+1)/9),0,4.6,mat='wall')
    for i in range(9): s.seg((-4.8,0-14.8*i/9),(-4.8,0-14.8*(i+1)/9),0,4.6,mat='wall')
    s.B.c=[-2, 7.9]
    for i in range(3): s.seg((-4.8+5.6*i/3,15.8),(-4.8+5.6*(i+1)/3,15.8),0,4.6,mat='wall')
    for i in range(3): s.seg((0.8-5.6*i/3,0),(0.8-5.6*(i+1)/3,0),0,4.6,mat='wall')
    for i in range(9): s.seg((0.8,0+15.8*i/9),(0.8,0+15.8*(i+1)/9),0,4.6,mat='wall')
    for i in range(9): s.seg((-4.8,15.8-15.8*i/9),(-4.8,15.8-15.8*(i+1)/9),0,4.6,mat='wall')
    s.box(-4.35,4.35,-14.35,-0.45,4.54,4.68,mat='trim')  # flat roof, south bar
    s.box(-4.35,0.35,0.45,15.35,4.54,4.68,mat='trim')  # flat roof, north wing
    s.band(-4.8,4.8,-14.8,0,4.18,4.6,mat='wall',off=0.07)  # parapet south bar
    s.band(-4.8,0.8,0,15.8,4.18,4.6,mat='wall',off=0.07)  # parapet north wing / notch
    s.band(-4.8,4.8,-14.8,0,4.42,4.62,mat='roof',off=0.1)  # clay-tile parapet trim
    s.band(-4.8,0.8,0,15.8,4.42,4.62,mat='roof',off=0.1)
    s.B.c=[0,-7.4]
    s.seg((2.0,-14.8),(4.8,-12.0),0,4.6,mat='wall')  # diagonal corner entry wall SE
    for t in (0.5,): s.win(((2.0, -14.8), (4.8, -12.0)),t,1.05,0.25,3.3,'door')  # diagonal corner entry
    for t in (0.6001, 0.68, 0.7599, 0.8201, 0.9, 0.9799): s.win(((4.8, -14.8), (-4.8, -14.8)),t,0.697,0.95,3.25,'rect')  # S display windows west of diagonal entry, sub-panelled
    for t in (0.2282, 0.28, 0.3318, 0.4982, 0.55, 0.6018, 0.7682, 0.82, 0.8718): s.win(((4.8, -14.8), (4.8, 0)),t,0.697,0.95,3.25,'rect')  # E display windows, south bar only
    for t in (0.35, 0.7): s.win(((-4.8, 0), (-4.8, -14.8)),t,0.95,1.6,3.2,'rect')  # W sparse windows south bar
    s.B.c=[-2,7.9]
    for t in (0.3, 0.65): s.win(((0.8, 0), (0.8, 15.8)),t,0.95,1.6,3.2,'rect')  # notch-facing windows north wing
    for t in (0.35, 0.7): s.win(((-4.8, 15.8), (-4.8, 0)),t,0.95,1.6,3.2,'rect')
    for t in (0.5,): s.win(((-4.8, 15.8), (0.8, 15.8)),t,0.95,1.6,3.2,'rect')
    s.B.c=[0,-7.4]
    s.rail(((1.85,-15.15),(5.05,-11.95)),0.25,1.15,n=9)  # iron gate at diagonal entry
    s.box(-4.8,3.4,-15.95,-14.8,3.32,3.5,mat='trim')  # metal canopy S
    s.box(4.8,5.95,-13.5,-1.0,3.32,3.5,mat='trim')  # metal canopy E south bar
    s.box(-4.8,2.0,-14.98,-14.86,0.22,0.9,mat='accent')  # green/black glazed tile below S windows
    s.box(4.86,4.98,-14.0,-1.0,0.22,0.9,mat='accent')  # glazed tile below E windows
    for u in (-4.55,-1.85,0.85): s.box(u-0.3,u+0.3,-15.08,-14.72,0,4.35,mat='trim')  # pilasters S
    for v in (-11.5,-7.4,-3.3): s.box(4.72,5.08,v-0.3,v+0.3,0,4.35,mat='trim')  # pilasters E
    for u in (-4.55,-1.85,0.85): s.cyl(u,-14.95,0.17,4.35,4.62,mat='trim',seg=10)  # light globes on pilaster tops
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 4.7m from stories/form dimensions + photo proportion; Overture height 5.3 noted not sole source.")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
