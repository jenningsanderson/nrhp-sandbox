#!/usr/bin/env python3
"""Lone Star School, District 64 (08001352), RR, 1 1/4 m. W. of Bison ave. M., Bison.
Evidence: 1879 one-room limestone school/church facing east, rectangular 32'3x22'1, sidewalls 11ft +7ft to peak, limestone blocks, wood-shingle gable roof, red-brick chimney at west gable peak; post-1903 wood-frame gable vestibule 12'2x12'1 on east front, pressed-tin cladding, concrete foundation, wood-shingle roof, double-hung window east, entry through south side with limestone slab step, carved star/inscription inside above original door (not modelled); west rear blank; N/S identical, 3 windows each, 4/4 double-hung, limestone lintels/sills, screens. Photos PDF not digitized (placeholder page) - text-only; photo list in Text PDF. Coal shed/outhouse contributing, not modelled (matched building only).
MATCH: ASSUMPTIVE identity_held: only candidate, score 25.4, dist 14.6m, area 83.3m2 vs documented main+vestibule ~80m2; footprint 10.3x8.1m is a merged approximation of 13.5m total length x 6.7m width, so plan compressed/widened - flag footprint fit. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.3m at 0deg, v depth 8.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08001352"; NAME="Lone Star School, District 64"; GERS="f14226eb-dc80-412a-9660-75796fa0351e"
ANG=0; EAVE=3.35; TOTAL=5.5; W=10.3; D=8.1
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.55, 0.3, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-99.22178395, 38.52347975)
FOOTPRINTS=[{'gersId': 'f14226eb-dc80-412a-9660-75796fa0351e', 'version': 2, 'outline': [[-99.221843, 38.5235162], [-99.221843, 38.5234433], [-99.2217249, 38.5234433], [-99.2217249, 38.5235162], [-99.221843, 38.5235162]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002e76fbac32ce58c08ef62e94024343402e76fbac32ce58c0b867a730004343405e8da2bd30ce58c0b867a730004343405e8da2bd30ce58c08ef62e94024343402e76fbac32ce58c08ef62e9402434340",-99.22178395,38.52347975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    # Stage5 within-footprint rebalance (footprintProblem merged flag REMAINS): documented
    # main:vestibule length ratio restored inside the 10.3 m footprint - schoolroom
    # 6.7->7.47 m long, vestibule 3.6->2.83 m; documented 6.7 m schoolroom width kept.
    s.walls(-5.15,2.32,-3.35,3.35,0,EAVE)  # limestone schoolroom (west)
    s.roof_gable(-5.15,2.32,-3.35,3.35,EAVE,TOTAL,axis='u',over=0.3)
    s.box(2.32,5.15,-1.85,1.85,0,2.75,mat='trim')  # pressed-tin vestibule (east)
    s.roof_gable(2.32,5.15,-1.85,1.85,2.75,4.15,axis='u',over=0.25)
    # Stage 2
    N=((-5.15,3.35),(2.32,3.35)); S=((2.32,-3.35),(-5.15,-3.35)); E=((5.15,-1.85),(5.15,1.85)); VS=((5.15,-1.85),(2.32,-1.85))
    for t in (0.22,0.5,0.78): s.win(N,t,1.0,1.0,2.9); s.win(S,t,1.0,1.0,2.9)  # 3 windows N and S, 4/4
    s.win(E,0.5,0.95,1.0,2.4)  # vestibule east double-hung window
    s.win(VS,0.55,1.05,0.15,2.35,'door')  # vestibule entry, south side
    # Stage 3
    s.chimney(-4.75,0,4.6,6.1,0.62,mat='accent')  # red-brick chimney, west gable peak
    s.band(-5.15,2.32,-3.35,3.35,0,0.45,mat='trim',off=0.06)  # limestone foundation course
    for h in (0.7,1.4,2.1): s.band(2.32,5.15,-1.85,1.85,h,h+0.07,mat='wall',off=0.03)  # pressed-tin cladding seams (stage5)
    s.band(2.32,5.15,-1.85,1.85,0,0.35,mat='wall',off=0.05)  # vestibule concrete foundation
    s.box(3.3,5.0,-2.5,-1.85,0,0.18,mat='trim')  # limestone slab step at vestibule door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.35m (11ft) + 2.15m (7ft) to peak = 5.5m total, documented; vestibule heights inferred lower from form. Overture height 2.93m rejected vs documented dimensions.",photo_credit="NRHP nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
