#!/usr/bin/env python3
"""Wilbur, Walter, House (02000752), 904 E. Eighth St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Walter Wilbur House: 1939 Pueblo Revival wood-frame stucco, flat parapet roofs with canales, wings at different parapet heights suggesting terraced levels, complex additive plan with seven front divisions, recessed red-tile entry porch with corbelled wood posts, low stucco wall and tiled floor, corbelled posts at carport, steel casement/fixed divided-light windows with concrete sills. Photo: low white terraced wings, tile porch centre. Carport not separately legible in footprint - posts only at porch, flagged.
MATCH: score 90.0 point-in-footprint, area 316.5m2; margin 85.3. Complex polygon decomposed into three terraced wings at stepped parapet heights. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.5deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000752"; NAME="Wilbur, Walter, House"; GERS="bbf40977-c797-4a6b-a3e7-8f3f17c3334e"
ANG=89.5; EAVE=3.8; TOTAL=4.6
WALL=[0.93, 0.9, 0.84]; ROOF=[0.62, 0.28, 0.18]; ACCENT=[0.15, 0.18, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.74290292,32.8807323)
FOOTPRINTS=[{'gersId': 'bbf40977-c797-4a6b-a3e7-8f3f17c3334e', 'version': 1, 'outline': [[-111.7430138, 32.8807856], [-111.7430441, 32.8807858], [-111.7430454, 32.8806542], [-111.7429608, 32.8806537], [-111.7429606, 32.8806736], [-111.7428344, 32.8806728], [-111.7428341, 32.8806957], [-111.7427695, 32.8806953], [-111.7427691, 32.880739], [-111.7428039, 32.8807393], [-111.7428035, 32.8807785], [-111.7428941, 32.8807791], [-111.7428939, 32.8807994], [-111.7430137, 32.8808002], [-111.7430138, 32.8807856]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000082dec0898def5bc0d5642195bd704040173fd7088eef5bc0fee3ce96bd7040405e1c4b0e8eef5bc0e30ade46b9704040718d74ab8cef5bc0fb4cac42b9704040dccd9daa8cef5bc0ad399be9b970404001964b998aef5bc0063de5e2b9704040a17609988aef5bc0299dfea2ba704040d7bd158989ef5bc0d69ea39fba704040ae3e688789ef5bc0e7a7380ebc704040d7755e198aef5bc0a6e6bc10bc704040adf6b0178aef5bc08d429259bd7040400cf9b1938bef5bc00ac09a5ebd7040407739db928bef5bc010abe408be704040b87e55898def5bc0b7a79a0fbe70404082dec0898def5bc0d5642195bd704040",-111.74290292,32.8807323)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-8.7,5.8,5.3,13.2,3.8)
    rect(-6.5,7.4,-6.5,5.3,3.4)
    rect(-4.0,5.2,-12.5,-6.5,3.1)
#STAGE2
    FA=((-8.7,13.2),(5.8,13.2)); FB=((-6.5,5.3),(7.4,5.3)); FC=((5.2,-12.5),(5.2,-6.5)); Sf=((7.4,-6.5),(-6.5,-6.5))
    for t in (0.18,0.45,0.78): s.win(FA,t,1.5,1.0,2.6)
    s.win(FB,0.54,1.1,0.2,2.5,'door')
    for t in (0.16,0.82): s.win(FB,t,1.5,1.0,2.6)
    s.win(FC,0.5,1.3,1.0,2.5)
    for t in (0.3,0.7): s.win(Sf,t,1.3,1.0,2.5)
#STAGE3
    s.band(-8.7,5.8,5.3,13.2,3.65,3.95,mat='wall',off=0.09)
    s.band(-6.5,7.4,-6.5,5.3,3.25,3.55,mat='wall',off=0.09)
    s.band(-4.0,5.2,-12.5,-6.5,2.95,3.25,mat='wall',off=0.09)
    s.roof_shed_v(-2.2,3.2,5.3,7.2,3.15,2.6,mat='roof')  # recessed tile entry porch, attached
    s.box(-2.2,3.2,7.05,7.25,0,0.85,mat='wall')
    for u in (-2.0,0.5,3.0):
        s.column(u,7.15,0.85,2.6,0.12)
        s.box(u-0.3,u+0.3,6.95,7.35,2.3,2.6,mat='trim')  # corbelled bracket
    for u in (-6,-2,3): s.box(u-0.15,u+0.15,13.2,13.8,3.35,3.55,mat='accent')  # canales
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 4.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
