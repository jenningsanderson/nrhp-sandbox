#!/usr/bin/env python3
"""Foreman--Roberts, House (1217 N. Carson St., Carson City).
Evidence: Foreman-Roberts (James D. Roberts) House, 1217 N Carson, moved 10/3 (date truncated in OCR). NPS Text Section 7 + Photos viewed. T-plan, aligns E-W with wing facing S, approx 20x30 ft, 1.5 stories, Carpenter Gothic, rubble sandstone foundation, clapboard 5in exposure, grey with white trim, 2/2 double-hung, label trim S windows + W entry door (etched lite, transom), S facade ornate neo-Gothic double door with Gothic-arch sidelites, six first-level windows (2 S, 2 N, 2 W). Rear shed kitchen/garage removed.
MATCH: Assumptive flagged: top score 30.5, dist 9.5 m (<=25 m), margin 7.9 over efc278c0 (215 m2, N, rejected larger/rear). Footprint 103 m2 larger than 20x30 ft house; model scaled to footprint, flag.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78003213"; NAME="Foreman--Roberts, House"; GERS="ad24ca95-9664-4d5d-88d8-905bb933118d"
ANG=0; EAVE=3.6; TOTAL=6.3
WALL=[0.72, 0.72, 0.7, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.92, 0.92, 0.9, 1]; TEXTURE="clapboard"
ANCHOR=(-119.7666636,39.171839375)
FOOTPRINTS=[
 {'gersId': 'ad24ca95-9664-4d5d-88d8-905bb933118d', 'version': 1, 'outline': [[-119.7665487, 39.1718216], [-119.7665478, 39.1718827], [-119.7667039, 39.1718841], [-119.766704, 39.1718758], [-119.7667188, 39.1718759], [-119.7667196, 39.1718267], [-119.7667036, 39.1718265], [-119.7667037, 39.1718202], [-119.766667, 39.1718198], [-119.7666671, 39.1718085], [-119.7666396, 39.1718083], [-119.7666394, 39.1718224], [-119.7665487, 39.1718216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a55247220ff15dc08a5f0c40fe95434087f4801e0ff15dc0c49f974000964340cd0d3cad11f15dc0e819564c00964340986da7ad11f15dc0a7fcb506009643409ecebaeb11f15dc03cbc8c0700964340f1cc15ef11f15dc0308ad46afe9543406eeef9ab11f15dc0070b2769fe954340384e65ac11f15dc066e54d34fe95434009fb761211f15dc013e7f230fe954340d45ae21211f15dc0605628d2fd95434063748a9f10f15dc037d77ad0fd954340ceb4b39e10f15dc0315cc246fe954340a55247220ff15dc08a5f0c40fe954340",-119.7666636,39.171839375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5 rescale to documented 20x30 ft (6.1x9.1 m) within footprint;
    # undocumented chimney removed. T-plan: E-W bar + S wing.
    s.box(-4.85,4.85,-3.35,3.15,0,0.5,mat='trim')  # rubble sandstone foundation
    s.walls(-4.6,4.6,-1.2,2.9,0.5,3.6)  # E-W bar of T
    s.walls(-1.7,1.7,-3.1,-1.2,0.5,3.6)  # S wing
    s.roof_gable(-4.6,4.6,-1.2,2.9,3.6,6.0,axis='u',over=0.4)
    s.roof_gable(-1.7,1.7,-3.1,0.8,3.6,6.3,axis='v',over=0.4)  # steep S gable
    # Openings: six first-level windows (2 S, 2 N, 2 W) + Gothic S door
    W((-1.7,-3.1),(1.7,-3.1),[0.5],1.35,0.55,3.05,'door')  # neo-Gothic double door S
    W((-1.7,-3.1),(1.7,-3.1),[0.16,0.84],0.48,0.75,3.05,'gothic')  # Gothic-arch sidelites
    W((-1.7,-3.1),(1.7,-3.1),[0.5],1.35,3.1,3.5,'gothic')  # transom lite
    W((-4.6,-1.2),(4.6,-1.2),[0.14,0.86],0.95,1.1,3.15)  # 2 S windows
    W((4.6,2.9),(-4.6,2.9),[0.28,0.72],0.95,1.1,3.15)  # 2 N windows
    W((-4.6,-1.2),(-4.6,2.9),[0.3,0.7],0.95,1.1,3.15)  # 2 W windows (entry door W, label trim)
    W((4.6,-1.2),(4.6,2.9),[0.5],0.9,1.1,3.15)
    s.win(((-1.7,-3.1),(1.7,-3.1)),0.5,0.75,4.25,5.5,'gothic')  # S gable window
    s.steps(((-1.7,-3.1),(1.7,-3.1)),0.5,w=2.0,top=0.5,n=2)
    # Materials/refinement + label trim (stage 5 detail)
    s.band(-4.6,4.6,-1.2,2.9,3.25,3.6,mat='trim',off=0.1)
    s.brackets(((-1.95,-3.1),(1.95,-3.1)),3.85,n=7)  # bargeboard approx
    for u in (-3.31,3.31): s.box(u-0.62,u+0.62,-1.36,-1.14,3.18,3.42,mat='trim')  # S label trim
    s.box(-0.85,0.85,-3.28,-3.04,3.52,3.74,mat='trim')  # door label trim
    for v in (0.03,1.67): s.box(-4.78,-4.54,v-0.6,v+0.6,3.18,3.42,mat='trim')  # W label trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m / ridge 6.3 m (stage 5 rescaled 20x30 ft) steep Carpenter Gothic gables photo proportion; Overture 8.19 m ML rejected as ridge+.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
