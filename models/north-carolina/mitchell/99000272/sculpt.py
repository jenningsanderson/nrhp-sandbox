#!/usr/bin/env python3
"""Church of the Resurrection (99000272), 302 High Ridge Rd., Little Switzerland.
Evidence: NPS Text/Photos PDFs are identical not-digitized placeholders (22151 bytes, cache-shared/cache-ncE); substitute nomination Section 7 text read via NC HPO/NARA/web extract, no photos viewed. 1912-13 one-story cruciform/T-plan Episcopal summer chapel, native hemlock/chestnut board-and-batten all elevations, stone foundation; nave + NE/SW transepts with front gables either side of nave, chancel/sanctuary, vestry NE rear + kitchen SW rear; main front-gabled roof, overhanging eaves, exposed rafter ends, fiberglass shingles (originally wood), no steeple; centered front steps/porch/double doors, white Latin cross above, bright-red cross-panel double doors; 1/1 windows symmetric: one either side entrance, three each nave side, transept fronts, triple group NE transept gable. Bell tower is separate site feature, not modeled. Front taken as NW long side (+v rotated) per nomination 'faced northwest' originally - flagged inference. Wall color: board-and-batten native wood, reported 'little red church' - muted red-brown used, inference flagged.
MATCH: score 31.6 (<34), dist 8.4m nearest, area 234.2m2, unnamed, margin 7.2 over 15.6m candidate; assumptive nearest <=25m, identity_held. Area larger than small chapel alone suggests footprint may include Geneva Hall/additions - footprint fit flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.9m at -38deg, v depth 14.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000272"; NAME='Church of the Resurrection'; GERS="d43daa96-d61e-4b50-9b80-e1ed703f0525"
ANG=-38; EAVE=3.9; TOTAL=7.4; W=20.9; D=14.4
WALL=[0.55, 0.38, 0.3, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.72, 0.16, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-82.0904329625,35.8506626375)
FOOTPRINTS=[
 {'gersId': 'd43daa96-d61e-4b50-9b80-e1ed703f0525', 'version': 2, 'outline': [[-82.0904489, 35.8507698], [-82.0905167, 35.8506964], [-82.090484, 35.8506765], [-82.0905092, 35.8506492], [-82.0904644, 35.850622], [-82.0904412, 35.8506471], [-82.0903346, 35.8505823], [-82.0902647, 35.8506578], [-82.0904489, 35.8507698]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000063dd2eeac98554c055b65906e6ec41407a8f8e06cb8554c09769a09ee3ec4140ec33677dca8554c0e57cb1f7e2ec41402d7f19e7ca8554c02d2faf12e2ec4140f2dc312bca8554c00aa1832ee1ec4140810de3c9c98554c0f8771101e2ec4140a02cc60ac88554c03a877ce1dfec4140ee9e97e5c68554c02d8bd35ae2ec414063dd2eeac98554c055b65906e6ec4140",-82.0904329625,35.8506626375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.5,8.5,-3.6,3.6,0,EAVE)  # nave
    s.roof_gable(-8.5,8.5,-3.6,3.6,EAVE,TOTAL,axis='u',over=0.5)
    s.walls(-3.4,3.4,-7.2,7.2,0,3.7)  # transepts / chancel crossing (T/cruciform)
    s.roof_gable(-3.4,3.4,-7.2,7.2,3.7,6.7,axis='v',over=0.48)
    s.box(-2.2,2.2,3.6,5.3,2.85,3.1,mat='roof')  # centered front porch roof
    # --- openings/features ---
    N=((-8.5,3.6),(8.5,3.6)); S=((8.5,-3.6),(-8.5,-3.6))
    s.win(N,0.5,1.7,0.25,2.75,'door')  # bright-red double doors (accent)
    for t in (0.16,0.33,0.67,0.84): s.win(N,t,0.95,1.15,2.95)
    for t in (0.16,0.38,0.62,0.84): s.win(S,t,0.95,1.15,2.95)
    for seg in (((-3.4,7.2),(3.4,7.2)),((3.4,-7.2),(-3.4,-7.2))):
        for t in (0.32,0.5,0.68): s.win(seg,t,0.85,1.15,3.05)
    for u in (-1.9,1.9): s.column(u,5.05,0.3,2.85,0.13)
    # --- materials/refinement ---
    s.band(-8.5,8.5,-3.6,3.6,0.0,0.55,mat='trim',off=0.09)  # stone foundation
    s.band(-3.4,3.4,-7.2,7.2,0.0,0.55,mat='trim',off=0.09)
    s.box(-0.14,0.14,3.62,3.82,3.15,4.55,mat='trim')  # white Latin cross above doors (vertical)
    s.box(-0.55,0.55,3.62,3.82,3.95,4.2,mat='trim')  # cross bar
    s.brackets(((-8.5,4.05),(8.5,4.05)),3.8,n=13)  # exposed rafter ends
    s.steps(((-1.8,5.35),(1.8,5.35)),0.5,w=2.6,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m, nave ridge 7.4m inferred from documented one-story cruciform with steep front gables; Overture height 4.69m near eave, not ridge.',photo_credit="NRHP nomination (NC HPO/NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
