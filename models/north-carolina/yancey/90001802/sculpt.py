#!/usr/bin/env python3
"""McElroy, John Wesley, House (90001802), 11 Academy St., Burnsville.
Evidence: NPS Text/Photos PDFs are identical not-digitized placeholders (22151 bytes, cache-shared/cache-ncE); substitute nomination Section 7 text read via NC HPO/NARA/web extract, no photos viewed. c.1845 two-story gable-roofed vernacular Federal/Greek Revival, single-pile main block three-bay facing south, central wide 4-panel door with transom/sidelights, small two-story flat-roofed one-bay entry porch on plain box posts (mid-20c reconstruction), 2/2 windows flanking with shutters; white lapped weatherboard, brick step-shouldered chimneys on each gable end (painted white; brick in photos), 6/6 gable windows; two-story three-bay rear ell north forming T, one-story gable kitchen wing beyond ell gable, metal roof (galvanized 5-V / standing seam), brick/stone foundation. Front = south (-v).
MATCH: score 43.5, dist 13.6m, area 193.2m2, named 'McElroy House', margin 17.5 over Chamber of Commerce candidate at similar distance (14.0m) - name convergence decides; identity good, close-2nd flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.9m at 0deg, v depth 24.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001802"; NAME='McElroy, John Wesley, House'; GERS="983db2d8-dcef-4d0c-92ad-43640ce5da51"
ANG=0; EAVE=6.3; TOTAL=9.1; W=14.9; D=24.0
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.48, 0.5, 0.52, 1]; ACCENT=[0.52, 0.34, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-82.30137993846155,35.91778798461539)
FOOTPRINTS=[
 {'gersId': '983db2d8-dcef-4d0c-92ad-43640ce5da51', 'version': 1, 'outline': [[-82.3013033, 35.917739], [-82.3012975, 35.917802], [-82.3013481, 35.9178051], [-82.3013359, 35.9179366], [-82.3013968, 35.9179403], [-82.3014093, 35.9178054], [-82.3014579, 35.9178084], [-82.3014633, 35.9177501], [-82.3014157, 35.9177472], [-82.3014178, 35.9177245], [-82.3013839, 35.9177224], [-82.3013558, 35.9177207], [-82.3013539, 35.9177421], [-82.3013033, 35.917739]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e00000052eba28d489354c0c2a1b77878f5414076374f75489354c0091a33897af541408d8d8a49499354c00f4d34a37af5414016e75e16499354c095664ef27ef541409fc7cd154a9354c0181758117ff54140758d3b4a4a9354c0cd8bb8a57af54140bc6713164b9354c03effe2be7af541406e9cb92c4b9354c04bb3d4d578f54140108013654a9354c06fff80bd78f54140aa5be26d4a9354c0751e15ff77f541409f82b2df499354c0406777ed77f541406f5dd669499354c05dae34df77f541406941de61499354c0c8d4b89278f5414052eba28d489354c0c2a1b77878f54140",-82.30137993846155,35.91778798461539)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # single-pile main block: 14.8m wide x 6.7m deep (footprint south bar
    # v-4.6..2.1); plan main+ell+kitchen ~190m2 vs 193.2m2 T footprint
    s.walls(-7.4,7.4,-4.6,2.1,0,EAVE)  # main block, three-bay south front
    s.roof_gable(-7.4,7.4,-4.6,2.1,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-2.6,4.0,2.1,13.5,0,6.0)  # two-story rear ell north (T plan)
    s.roof_gable(-2.6,4.0,2.1,13.5,6.0,8.5,axis='v',over=0.38)
    s.walls(-1.8,3.2,13.5,16.8,0,3.4)  # one-story kitchen wing beyond ell
    s.roof_gable(-1.8,3.2,13.5,16.8,3.4,5.2,axis='v',over=0.32)
    # --- openings/features ---
    Sf=((7.4,-4.6),(-7.4,-4.6)); E=((7.4,-4.6),(7.4,2.1)); Wd=((-7.4,2.1),(-7.4,-4.6))
    s.win(Sf,0.5,1.35,0.35,2.85,'door')
    for t in (0.17,0.83): s.win(Sf,t,1.15,1.05,2.85); s.win(Sf,t,1.15,3.85,5.65)
    s.win(Sf,0.5,1.1,3.85,5.65)
    for seg in (E,Wd):
        for t in (0.32,0.68): s.win(seg,t,1.0,1.05,2.8); s.win(seg,t,1.0,3.85,5.6)
    Ee=((4.0,2.1),(4.0,13.5)); We=((-2.6,13.5),(-2.6,2.1))
    for seg in (Ee,We):
        for i in range(3):
            t=(i+0.5)/3; s.win(seg,t,1.05,1.0,2.8); s.win(seg,t,1.05,3.8,5.55)
    # small two-story flat-roofed one-bay entry porch, inside the footprint's
    # south protrusion (v-7.4..-4.6), plain box posts
    s.box(-1.7,1.7,-7.3,-4.6,3.05,3.3,mat='roof')  # upper porch floor
    s.box(-1.7,1.7,-7.3,-4.6,6.05,6.3,mat='roof')  # flat porch roof
    for u in (-1.5,1.5): s.box(u-0.14,u+0.14,-7.25,-6.97,0,6.05,mat='trim')  # box posts
    # --- materials/refinement ---
    s.band(-7.4,7.4,-4.6,2.1,0.0,0.55,mat='accent',off=0.08)  # brick/stone foundation
    s.chimney(-7.7,-1.25,0,9.5,0.95,mat='accent')  # west step-shouldered gable chimney
    s.chimney(7.7,-1.25,0,9.5,0.95,mat='accent')  # east gable chimney
    # no ell chimney: none documented (judge stage-5 fix)
    s.rail(((-1.7,-7.25),(1.7,-7.25)),3.3,4.15,n=7)
    s.steps(((-1.6,-7.35),(1.6,-7.35)),0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.3m, ridge 9.1m inferred from documented two stories + gable; Overture height 14.0 implausible, not used.',photo_credit="NRHP nomination (NC HPO/NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
