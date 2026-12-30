#!/usr/bin/env python3
"""Cottage Schools, The (255 E. Stillwater Ave., Fallon).
Evidence: The Cottage Schools (1938-39), 255 E Stillwater Ave, Fallon. Evidence: NPS Text Section 7 read; Photos PDF NOT digitized (PNG placeholder), no Mapillary used - text describes identical plan in detail. Three identical one-story stucco Spanish Eclectic schools in semi-circle; THIS model is one cottage (nearest footprint): shortened-cross plan, entry hall + two classrooms, cross-hipped composite-shingle roof, chimney near rear, arched entry in porch, side ribbon windows of sixteen vertical casements with two rows square panes above, front two small casements framing arch, four-panel steel casements flanking projecting entry arm, large rectangular stucco insets on front, three concrete entry steps. Other two cottages NOT modelled.
MATCH: Assumptive flagged: chosen 029e0b8f (271 m2, 16.9 m, score 23.1) nearest of three near-identical cottage footprints (260/258 m2 at 21.5/27.1 m); cross-shaped outline converges with shortened-cross plan. Complex flag: one of three identical buildings modelled. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000509"; NAME="Cottage Schools, The"; GERS="029e0b8f-6920-4fd5-98a5-0ddcb617772c"
ANG=0; EAVE=4.2; TOTAL=6.4
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.44, 0.36, 0.3, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-118.77347484166667, 39.47185625833333)
FOOTPRINTS=[
 {'gersId': '029e0b8f-6920-4fd5-98a5-0ddcb617772c', 'version': 4, 'outline': [[-118.7735344, 39.4718104], [-118.7735344, 39.4717773], [-118.7734191, 39.4717772], [-118.773419, 39.4718082], [-118.7733574, 39.4718082], [-118.7733572, 39.4719034], [-118.7734296, 39.4719035], [-118.7734296, 39.4719325], [-118.7735181, 39.4719326], [-118.7735181, 39.4719056], [-118.7735905, 39.4719057], [-118.7735907, 39.4718105], [-118.7735344, 39.4718104]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000002f956d9681b15dc0d3f47e4864bc43402f956d9681b15dc0623fd53263bc43408326d3b27fb15dc0cd7ffe3163bc4340b9c667b27fb15dc0087e0a3664bc4340a74709b07eb15dc0087e0a3664bc4340138832af7eb15dc084efa25467bc43408970ddde7fb15dc019af795567bc43408970ddde7fb15dc0b3b5be4868bc43404d970f5281b15dc04875954968bc43404d970f5281b15dc04e66176767bc4340c37fba8182b15dc0e325ee6767bc4340583f918282b15dc067b4554964bc43402f956d9681b15dc0d3f47e4864bc4340",-118.77347484166667,39.47185625833333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-10,10,-5.3,5.3,0,0.45,mat='trim')
    s.walls(-10,10,-5.3,5.3,0.45,4.2)  # main bar E-W
    s.roof_hip(-10,10,-5.3,5.3,4.2,6.4,4.2,over=0.5)
    s.walls(-3.7,3.9,-8.7,-5.3,0.45,4.2)  # entry arm south (front)
    s.roof_hip(-3.7,3.9,-8.7,-5.3,4.2,5.9,2.6,over=0.45)
    s.walls(-3.7,3.9,5.3,8.4,0.45,4.0)  # rear arm north
    s.roof_hip(-3.7,3.9,5.3,8.4,4.0,5.6,2.4,over=0.45)
    W((-3.7,-8.7),(3.9,-8.7),[0.5],1.6,0.5,3.3,'arch')
    W((-3.7,-8.7),(3.9,-8.7),[0.16,0.84],0.8,1.5,3.3)
    # stage-5: front main walls carry stucco insets (below); casements are on entry-arm sides
    W((-10,4.0),(-10,-4.0),[(i+0.5)/16 for i in range(16)],0.4,1.15,2.95)  # 16 vertical casements W
    W((10,-4.0),(10,4.0),[(i+0.5)/16 for i in range(16)],0.4,1.15,2.95)  # 16 vertical casements E
    W((-3.7,8.4),(3.9,8.4),[0.3,0.7],1.1,1.3,3.4)
    W((-10,5.3),(10,5.3),[0.16,0.84],1.6,1.2,3.5)
    for u in (-6.85,6.95): s.box(u-1.7,u+1.7,-5.52,-5.3,0.95,3.75,mat='trim'); s.box(u-1.35,u+1.35,-5.6,-5.52,1.3,3.4,mat='wall')  # framed stucco insets
    s.chimney(0,6.8,5.2,6.7,0.7,mat='accent')
    s.steps(((-3.7,-8.7),(3.9,-8.7)),0.5,w=2.2,top=0.45,n=3)
    s.band(-10,10,-5.3,5.3,3.95,4.2,mat='trim',off=0.06)
    s.box(-2.2,2.2,-9.15,-8.7,3.35,3.55,mat='roof')  # entry porch cover
    # stage-5: two rows of square panes over ribbons; entry-arm 4-panel casements
    for h0,h1 in ((3.05,3.45),(3.55,3.95)):
        W((-10,4.0),(-10,-4.0),[(i+0.5)/16 for i in range(16)],0.36,h0,h1)
        W((10,-4.0),(10,4.0),[(i+0.5)/16 for i in range(16)],0.36,h0,h1)
    W((-3.7,-8.7),(-3.7,-5.3),[0.22,0.42,0.62,0.82],0.52,1.35,3.1); W((3.9,-5.3),(3.9,-8.7),[0.18,0.38,0.58,0.78],0.52,1.35,3.1)
    W((-3.7,-8.7),(-3.7,-5.3),[0.22,0.42,0.62,0.82],0.48,3.25,3.65); W((3.9,-5.3),(3.9,-8.7),[0.18,0.38,0.58,0.78],0.48,3.25,3.65)
    s.box(-1.15,1.35,-9.5,-8.7,0.12,0.32,mat='trim')  # entry step
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2/ridge 6.4 m from one-story classroom form + ribbon-window height in text; Overture height 5.1 m noted.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
