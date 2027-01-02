#!/usr/bin/env python3
"""Chase--Coletta House (04000605), 108 Town Sq., Burnsville.
Evidence: NPS Text/Photos PDFs are identical not-digitized placeholders (22151 bytes, cache-shared/cache-ncE); substitute nomination Section 7 text read via NC HPO/NARA/web extract, no photos viewed. 1914-15 1.5-story Craftsman bungalow, rectangular plan, front-gable roof with large gable dormers centered on either side, brick foundation, weatherboard + shingled gable ends, triangular purlin brackets, exposed rafter ends; porch on paired square posts on brick piers across recessed north front wrapping entire west side under attached hip roof, screened sleeping porch SW corner; 1/1 sash first floor, 3/1 tripled front/rear gables and paired side gables, polygonal one-story bays under dormers and east of entrance; red-brick corbelled chimneys east and south. Front = north (+v).
MATCH: score 115.0 point-in-footprint, dist 0.0m, area 375.8m2, named 'Chase-Coletta House', margin 79.9 over 1965 courthouse candidate; identity strong. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.6m at -5deg, v depth 22.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000605"; NAME='Chase--Coletta House'; GERS="67991af7-45a8-402a-b314-2afac9cdf9f3"
ANG=-5; EAVE=4.6; TOTAL=8.4; W=16.6; D=22.4
WALL=[0.84, 0.79, 0.68, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.2, 0.28, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-82.298864,35.916620675000004)
FOOTPRINTS=[
 {'gersId': '67991af7-45a8-402a-b314-2afac9cdf9f3', 'version': 2, 'outline': [[-82.2987613, 35.9167156], [-82.2989453, 35.9167283], [-82.2989667, 35.9165258], [-82.2987827, 35.916513], [-82.2987613, 35.9167156]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000de33b7e71e9354c0d4ddd0ef56f54140bfb277eb219354c0aae8595a57f54140f4c53945229354c05a78a8b750f54140144779411f9354c0efad484c50f54140de33b7e71e9354c0d4ddd0ef56f54140",-82.298864,35.916620675000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.55)  # front gable, ridge N-S
    s.dormer(W2-0.2,0,'E',3.4,w=5.2,h=2.0,depth=2.6)  # large east gable dormer
    s.dormer(-W2+0.2,0,'W',3.4,w=5.2,h=2.0,depth=2.6)  # large west gable dormer
    s.box(-W2-1.9,-W2+0.1,-D2,D2-2.2,2.9,3.25,mat='roof')  # west wraparound porch hip (simplified slab)
    s.box(-W2,W2,D2-0.1,D2+1.9,2.9,3.25,mat='roof')  # north front porch roof
    # --- openings/features ---
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    s.win(N,0.5,1.15,0.35,2.75,'door')
    for t in (0.18,0.82): s.win(N,t,1.15,1.0,2.8)
    for t in (0.38,0.5,0.62): s.win(N,t,0.95,4.9,6.7)  # tripled 3/1 front gable
    for seg in (E,Wd):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.1,1.0,2.8)
    for t in (0.38,0.5,0.62): s.win(S,t,0.95,4.9,6.7)
    s.win(S,0.5,1.1,0.35,2.7,'door')
    for u in (-6.5,-2.2,2.2,6.5): s.column(u,D2+1.65,0.45,2.9,0.17)  # paired square posts simplified
    for v in (-8,-4,0,4,8): s.column(-W2-1.65,v,0.45,2.9,0.17)
    # --- materials/refinement ---
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='accent',off=0.09)  # brick foundation
    s.chimney(W2+0.25,-3.5,0,7.6,0.85,mat='accent')  # east exterior brick chimney
    s.chimney(3.0,-D2-0.25,0,7.6,0.85,mat='accent')  # south chimney
    s.brackets(((-W2,D2+0.35),(W2,D2+0.35)),4.45,n=7)  # purlin brackets / rafter ends
    s.rail(((-W2,D2+1.85),(W2,D2+1.85)),0.45,1.35,n=13)
    s.rail(((-W2-1.85,-D2),(-W2-1.85,D2)),0.45,1.35,n=15)
    s.box(-W2-1.85,-W2-0.1,-D2,-D2+4.2,0.45,2.9,mat='accent')  # screened sleeping porch SW
    s.steps(((-2.5,D2+1.9),(2.5,D2+1.9)),0.5,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m, front-gable ridge 8.4m inferred from documented 1.5 stories; Overture height 5.92m not used as ridge.',photo_credit="NRHP nomination (NC HPO/NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
