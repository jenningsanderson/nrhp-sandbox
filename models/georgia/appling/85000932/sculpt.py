#!/usr/bin/env python3
"""Citizens Banking Company (85000932), 112-116 N. Main St., Baxley.
Evidence: 1911/12 two-story ochre-brick (Flemish bond) trapezoidal bank, 60ft Main St facade, oblique clipped-corner banking entrance with pedimented parapet tablet 'Citizens Banking Company 1911', large display windows and two arched cast-concrete entrances on Main, segmental-arched 2/1 sash with keystones/sills giving rhythm to south/east facades, bracketed cornice. Photo 1 corner/Main+south viewed.
MATCH: Chosen score 39.5, dist 0.5m, area 484.2m2, margin 2.4 over 779.5m2 neighbour; trapezoidal outline with clipped corner converges with nomination plan, so chosen despite thin margin. Identity flagged for margin. Anchor = footprint ring vertex-mean, never NRHP point [-82.34858158499998, 31.77734821200005].
Frame: u at 76.5deg (front-facade direction), v depth; main rect u -10.7..11.9, v -13.5..9.7 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000932"; NAME='Citizens Banking Company'; GERS="c15a6801-0880-47c3-89c4-6c96e6826b0c"
ANG=76.5; EAVE=8.4; TOTAL=9.55
WALL=[0.72, 0.52, 0.3, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-82.34871648,31.77741178)
FOOTPRINTS=[{'gersId': 'c15a6801-0880-47c3-89c4-6c96e6826b0c', 'version': 1, 'outline': [[-82.3485482, 31.7774879], [-82.3487867, 31.7775347], [-82.3488284, 31.7773895], [-82.3488151, 31.7773573], [-82.348604, 31.7772895], [-82.3485482, 31.7774879]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000019051c9d4e9654c025896f7209c73f40e8717385529654c053019c830cc73f40a07a5a34539654c0f9c08eff02c73f4076b691fc529654c08ece54e300c73f404ed026874f9654c03106d671fcc63f4019051c9d4e9654c025896f7209c73f40",-82.34871648,31.77741178)
T,_th=uv_transform(ANG)
F=((-10.7, 9.7), (11.9, 9.7)); Bk=((11.9, -13.5), (-10.7, -13.5)); Lf=((-10.7, -13.5), (-8.0, 7.7)); Rt=((11.9, -13.5), (11.7, 9.6))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.prism([(-10.7,-13.5),(11.9,-13.5),(11.7,9.6),(-4.9,9.7),(-8.0,7.7)],0,EAVE,mat='wall',cap='trim')  # flat roof cap, not hip (stage-5)
    # Stage 2: openings/features
    for t in (0.14,0.30,0.46,0.62,0.78,0.92): s.win(F,t,1.25,4.7,7.4,'arch')
    for t in (0.18,0.42,0.82): s.win(F,t,2.9,0.55,3.75)  # large display windows
    s.win(F,0.63,1.7,0.35,3.7,'arch')
    for t in (0.14,0.30,0.46,0.62,0.78,0.92): s.win(Lf,t,1.25,4.7,7.4,'arch'); s.win(Lf,t,1.5,0.9,3.7,'arch')
    for t in (0.2,0.45,0.7,0.9): s.win(Rt,t,1.2,4.7,7.4,'arch'); s.win(Rt,t,1.4,0.9,3.7,'arch')
    # Stage 3: materials/refinement
    s.band(-10.7,11.9,-13.5,9.7,7.85,8.35,mat='trim',off=0.14); s.band(-10.7,11.9,-13.5,9.7,4.05,4.35,mat='trim',off=0.08)
    pts=[(-10.7,-13.5),(11.9,-13.5),(11.7,9.6),(-4.9,9.7),(-8.0,7.7)]
    for i in range(len(pts)):  # parapet + coping following trapezoidal/clipped plan
        s.seg(pts[i],pts[(i+1)%len(pts)],8.4,8.95,mat='wall',off=0.03); s.seg(pts[i],pts[(i+1)%len(pts)],8.95,9.10,mat='trim',off=0.09)
    s.seg((-8.25,7.55),(-4.65,9.85),8.35,9.55,mat='wall',off=0.14)  # clipped-corner pedimented tablet (lettering not modelled)
    s.seg((-8.25,7.55),(-4.65,9.85),9.55,9.72,mat='trim',off=0.20)
    s.win(((-8.0,7.7),(-4.9,9.7)),0.5,2.15,0.30,3.95,'arch')  # oblique corner entrance
    s.brackets(F,7.85,n=16); s.brackets(Lf,7.85,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 9.55m from nomination form, photo proportion and footprint height None; see README.",photo_credit="NRHP nomination Photos PDF" if "85000932" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
