#!/usr/bin/env python3
"""Gunter Building (02000112), 288 Oak Ave., Spruce Pine.
Evidence: NPS Text/Photos PDFs are identical not-digitized placeholders (22151 bytes, cache-shared/cache-ncE); substitute nomination Section 7 text read via NC HPO/NARA/web extract, no photos viewed. ca.1941 two-story-plus-basement stone commercial (Belk-Broome), three-bay facade facing north on Oak Ave at SW corner Oak/Topaz, four bays deep; river-tumbled micaceous biotite stone all walls, deeply recessed mortar, vertical stone courses as lintels/sills, floor division, cornice and parapet coping; storefront/display windows nearly intact, off-center front entrance, transoms covered; stone pilasters wrap corners and divide front/east elevations; 1/1 windows single/double/triple, NE corner window wraps; east elevation basement delineated, rear south three bays. Front taken as NE short end (+v in rotated frame) - flagged inference from footprint long axis NW-SE.
MATCH: score 37.1, dist 2.9m, area 257.3m2, unnamed, margin 15.5; nearest by far in contiguous row, identity good but unnamed - identity_held mild. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.5m at 30deg, v depth 24.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000112"; NAME='Gunter Building'; GERS="37630a99-3469-427d-98e3-4e2307fe7aa6"
ANG=30; EAVE=8.6; TOTAL=9.3; W=13.5; D=24.5
WALL=[0.42, 0.4, 0.38, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-82.06830755,35.9157624)
FOOTPRINTS=[
 {'gersId': '37630a99-3469-427d-98e3-4e2307fe7aa6', 'version': 1, 'outline': [[-82.0683043, 35.9158734], [-82.068425, 35.9157051], [-82.0683108, 35.9156514], [-82.0681901, 35.9158197], [-82.0683043, 35.9158734]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000046abff185f8454c05f23ee563bf54140a54e4013618454c0e4a320d335f54140acfd42345f8454c0b0c4a81034f541404d5a023a5d8454c02a44769439f5414046abff185f8454c05f23ee563bf54140",-82.06830755,35.9157624)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2+0.45,W2-0.45,-D2+0.45,D2-0.45,EAVE,TOTAL,3.0,over=0.06)  # low roof behind parapet coping
    # --- openings/features ---
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    for t in (0.2,0.5,0.8):
        s.win(N,t,2.5,0.85,3.7)  # storefront display windows
        s.win(N,t,1.5,5.15,7.55)  # 1/1 upper, grouped simplified
    s.win(N,0.63,1.35,0.3,3.3,'door')  # off-center entrance
    for seg in (E,Wd):
        for i in range(4):
            t=(i+0.5)/4; s.win(seg,t,1.35,1.15,3.35); s.win(seg,t,1.35,5.15,7.55)
    for t in (0.2,0.5,0.8):
        s.win(S,t,1.4,1.15,3.35); s.win(S,t,1.4,5.15,7.55)
    s.win(S,0.16,1.25,0.3,3.1,'door')
    # --- materials/refinement ---
    s.band(-W2,W2,-D2,D2,4.35,4.75,mat='trim',off=0.12)  # vertical-course floor division
    s.band(-W2,W2,-D2,D2,8.15,8.6,mat='trim',off=0.14)  # cornice / parapet coping
    s.band(-W2,W2,-D2,D2,0.0,0.85,mat='trim',off=0.1)  # basement / fieldstone foundation zone
    for u in (-W2,-2.25,2.25,W2): s.box(u-0.32,u+0.32,D2-0.04,D2+0.3,0.6,8.2,mat='trim')  # stone pilasters front
    for v in (-6.1,0,6.1): s.box(W2-0.04,W2+0.3,v-0.32,v+0.32,0.6,8.2,mat='trim')  # east pilasters
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 8.6m, low roof 9.3m inferred from documented two stories plus basement on sloping lot; no Overture height.',photo_credit="NRHP nomination (NC HPO/NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
