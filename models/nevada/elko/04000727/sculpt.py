#!/usr/bin/env python3
"""Midas Schoolhouse (1927-28), Second St, Midas.
Evidence: NPS Text Section 7 + Photos pp.1-2 viewed (snow). Small
~1,400 sq ft north-facing rectangular building, small central vestibule
projecting ~5 ft beyond facade, rear storeroom/restroom/furnace in former
coal/wood bins, cross-gabled roof (wood shakes, now composition shingles),
horizontal shiplap, raised concrete foundation, bank of five tall 6/6
double-hung windows in north elevation of each classroom, double glass door
(10 lights each) into vestibule, two small 1/4 fixed windows W and E
elevations, small square belfry with gable roof atop roof at west end.
Two outhouses at rear corners + playground equipment are separate resources,
not modelled.
MATCH FLAG (reassigned, identity concern): no candidate <=25 m or score>=34;
chosen 896f2838 (97.8 m2, 32.8 m W of NRHP point, score 7.2) by size/shape
convergence (11.6 m long main block + north vestibule protrusion in outline,
closest to ~130 m2 stated); rejected bd4e7baa (65.4 m2, 30.6 m) and
28bcc620 (58.5 m2) as too small/house-like. Anchor unverified.
Frame u=east, v=north (front +v).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000727"; NAME="Midas Schoolhouse"; GERS="896f2838-b1f6-4556-85b2-83bec74840fb"
ANG=4; EAVE=3.7; TOTAL=7.0
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-116.7956405375, 41.242286225)
FOOTPRINTS=[
 {'gersId': '896f2838-b1f6-4556-85b2-83bec74840fb', 'version': 4, 'outline': [[-116.795586, 41.242222], [-116.7955723, 41.2422924], [-116.7956151, 41.2422971], [-116.7956114, 41.2423159], [-116.7956513, 41.2423203], [-116.7956553, 41.2422995], [-116.7957098, 41.2423055], [-116.7957231, 41.2422371], [-116.795586, 41.242222]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f3c98ae1ea325dc0942f6821019f4440a08614a8ea325dc0e008f76f039f44400bad985beb325dc034356497039f4440c9d4134ceb325dc081e61835049f444046216ef3eb325dc016d4015a049f4440e7183504ec325dc0282b86ab039f4440d406cce8ec325dc00a12dbdd039f4440feca9420ed325dc05e3013a0019f4440f3c98ae1ea325dc0942f6821019f4440",-116.7956405375,41.242286225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5: main 11.4x8.2 m + vestibule 3.0x1.5 m = ~98 m2, rooted on the
    # 97.8 m2 trace (u -7.3..5.8, v -7.4..3.8; vestibule on its north bump),
    # not the former 12x9 m block spilling past it. Identity still unverified.
    s.box(-6.6,5.2,-6.4,2.2,0,0.55,mat='trim')  # raised concrete foundation
    s.walls(-6.4,5.0,-6.2,2.0,0.55,3.7)
    s.roof_gable(-6.4,5.0,-6.2,2.0,3.7,5.7,axis='u',over=0.35)  # cross-gable main, overhang trimmed to photo
    s.walls(-2.2,0.8,2.0,3.5,0.55,3.3)  # central vestibule
    s.roof_gable(-2.2,0.8,2.0,3.5,3.3,4.6,axis='v',over=0.3)
    W((-6.4,2.0),(-2.2,2.0),[0.12,0.31,0.5,0.69,0.88],0.66,1.15,3.35)  # W classroom bank of five 6/6
    W((0.8,2.0),(5.0,2.0),[0.12,0.31,0.5,0.69,0.88],0.66,1.15,3.35)  # E classroom bank of five
    W((-2.2,3.5),(0.8,3.5),[0.5],1.7,0.6,2.9,'door')  # double glass door
    W((-6.4,-6.2),(-6.4,2.0),[0.5],0.7,1.7,2.9); W((5.0,2.0),(5.0,-6.2),[0.5],0.7,1.7,2.9)  # small 1/4 side windows
    # Rear storeroom/restroom/furnace: no tall classroom windows (stage-3 invented
    # three); only two small high service windows, labelled inference.
    W((5.0,-6.2),(-6.4,-6.2),[0.3,0.7],0.7,2.2,3.1)
    s.box(-6.1,-4.7,-2.8,-1.4,5.3,6.5,mat='trim')  # square belfry raised clear of ridge, west end
    s.roof_gable(-6.1,-4.7,-2.8,-1.4,6.5,7.0,axis='u',over=0.18)
    W((-6.1,-1.4),(-4.7,-1.4),[0.5],0.7,5.6,6.3); W((-4.7,-2.8),(-6.1,-2.8),[0.5],0.7,5.6,6.3)  # belfry openings
    W((-6.1,-2.8),(-6.1,-1.4),[0.5],0.7,5.6,6.3); W((-4.7,-1.4),(-4.7,-2.8),[0.5],0.7,5.6,6.3)
    s.box(-2.0,0.6,3.52,3.64,3.05,3.45,mat='accent')  # 1928 date/sign plaque over door (lettering not modelled)
    s.steps(((-2.2,3.5),(0.8,3.5)),0.5,w=2.2,top=0.55,n=3)
    s.band(-6.4,5.0,-6.2,2.0,3.45,3.7,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7/ridge 5.7 m, belfry top 7.0 m (stage 5, raised clear of ridge) from Photo 1 proportion (tall classroom windows, door); no Overture height used (3.29 m ML rejected).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
