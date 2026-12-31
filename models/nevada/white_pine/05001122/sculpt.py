#!/usr/bin/env python3
"""US Post Office, Ely, Nevada (415 Fifth St., Ely).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1937 Classical Revival 1-story (2-story rear wing) brick/stucco post office, flat roof coping+cornice, central pavilion pilasters/entablature inscribed UNITED STATES POST OFFICE, large tripartite wood windows pilaster-flanked, loading dock rear wing, brick chimney (Photo 1).
MATCH: score 39.2 at 0.8m, margin 13.4. Chosen GERS eaeda9db-5118-4043-9566-471742ae54b6 v2, 485.0 m2,
dist 0.8 m, score 39.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.8m'].
Anchor = footprint ring vertex-mean (-114.8930538875, 39.2473531125), never NRHP point.
Frame u at 101 deg (footprint long axis), front -v. Heights eave 5.2 /
total 5.7 m from text/photos/Overture height 4.790604114532471.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="05001122"; NAME="US Post Office, Ely, Nevada"; GERS="eaeda9db-5118-4043-9566-471742ae54b6"
ANG=101; EAVE=5.2; TOTAL=5.7
WALL=[0.52, 0.28, 0.20, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.22, 0.28, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-114.8930538875, 39.2473531125)
FOOTPRINTS=[
 {'gersId': 'eaeda9db-5118-4043-9566-471742ae54b6', 'version': 2, 'outline': [[-114.8929183, 39.2474858], [-114.8931087, 39.2474578], [-114.8930966, 39.2473975], [-114.893165, 39.2473871], [-114.8931436, 39.2472874], [-114.8930752, 39.2472968], [-114.8930604, 39.2472417], [-114.8928633, 39.2472708], [-114.8929183, 39.2474858]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ff1fcc9225b95cc0b99c5c9dad9f43407a9164b128b95cc0ef117bb2ac9f4340ce4aa47e28b95cc05bcea5b8aa9f4340a33b889d29b95cc0e4f96761aa9f43406e28c64329b95cc03fdb0f1da79f43409837e22428b95cc0e633ea6ba79f434092d6cee627b95cc08ddab39da59f43401d531cac24b95cc0bda0cf91a69f4340ff1fcc9225b95cc0b99c5c9dad9f4340",-114.8930538875,39.2473531125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: massing re-rooted inside footprint; rear wing is the footprint's
    # central rear projection (33x18 ft), roofline even with main (sub-grade dock).
    s.box(-12.05,12.15,-14.35,2.85,0,1.14,mat='trim')  # raised concrete base 3'9"
    s.walls(-11.9,12.0,-14.2,2.7,1.14,5.20)  # main 1-story block
    s.walls(-5.5,5.3,2.7,8.8,0.35,5.20)  # rear wing, even roofline
    s.box(-11.9,12.0,-14.2,2.7,5.20,5.45,mat='roof'); s.box(-5.5,5.3,2.7,8.8,5.20,5.45,mat='roof')
    s.band(-11.9,12.0,-14.2,2.7,4.82,5.20,mat='trim',off=0.10)  # cast-stone cornice/coping
    s.band(-5.5,5.3,2.7,8.8,4.82,5.20,mat='trim',off=0.08)
    s.box(-4.3,4.3,-14.48,-14.18,1.14,5.20,mat='wall')  # central pavilion projects 6in+
    s.box(-4.55,4.55,-14.58,-14.30,4.28,4.95,mat='trim')  # entablature/sign band
    for u in (-11.7,-6.2,-4.3,4.3,6.2,11.7): s.box(u-0.24,u+0.24,-14.52,-14.24,1.14,4.82,mat='trim')  # pilasters
    for c in (-9.0,-2.55,2.55,9.0):  # tripartite large windows, blank panel below
        for d in (-0.95,0,0.95): fr(-14.50 if abs(c)<4 else -14.22,c+d,0.78,1.95,4.05)
        s.box(c-1.45,c+1.45,-14.50,-14.40,1.20,1.85,mat='trim')
    fr(-14.50,0,1.8,1.14,3.55,'door'); s.steps(((12,-14.5),(-12,-14.5)),0.5,w=3.4,top=1.14,n=5)
    for v in (-9.5,-3.5):  # side tripartite units N/S facades
        for d in (-0.95,0,0.95): lf(-11.92,v+d,0.78,1.95,4.05); rt(12.02,v+d,0.78,1.95,4.05)
    for u in (-3.2,0,3.2): bk(8.82,u,1.05,3.15,4.45)  # wing 6/6 upper
    bk(8.82,-1.6,1.5,0.95,2.75,'door'); bk(8.82,1.6,1.5,0.95,2.75,'door')
    s.box(-4.4,4.4,7.5,8.95,0,0.92,mat='trim')  # loading dock platform (inside footprint)
    s.box(-4.6,4.6,8.75,9.75,3.18,3.34,mat='roof')  # dock canopy on rods (documented)
    for u in (-4.3,4.3): s.column(u,9.6,0.92,3.18,0.05)
    s.chimney(-5.75,2.75,5.20,6.85,0.8,mat='wall')  # brick chimney at wing junction, south
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2/total 5.7 m from Section 7/photos; Overture height 4.790604114532471. Match: score 39.2 at 0.8m, margin 13.4",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
