#!/usr/bin/env python3
"""Evangelical United Brethren Church (13000678), 501 Broadway St., Fullerton.
Evidence: Gothic Revival one-story steepled-ell frame church, roughly 43x40ft, white wood clapboard, brick foundation, cross-gabled asphalt-shingle roof; bell tower in NW ell with steeply pitched pyramidal spire, gold-painted wooden shingles, open pointed-arch louvered belfry with pediment each side; entrance in tower, 3 concrete steps, double doors, pointed-arch stained-glass transom and north tower window; lancet stained/frosted double-hung windows: pair north, two singles east (rear, plus door, chimney below roofline, ramp), three singles south, pair west. Photos PDF not digitized; text only.
MATCH: Chosen candidate ab8d851c score 22.3 dist 17.7m area 173.8m2 (12.1x14.8m) by size convergence with documented 43x40ft (13.1x12.2m, ~160m2). Explicitly rejected tied nearer candidates: 550.3m2 block and 1743.2m2 merged footprint (far too large) and 138.7m2 19.2x7.6m strip (wrong proportions). Score<34 so identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.0deg; model rect u -6.0..6.0, v -7.3..7.3 metres in that frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000678"; NAME="Evangelical United Brethren Church"; GERS="ab8d851c-ca2d-45a7-b5b6-fe7cfe0c406d"
ANG=1.0; EAVE=4.6; TOTAL=10.6
U0,U1,V0,V1=-6.0,6.0,-7.3,7.3
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.78, 0.58, 0.18, 1]; TEXTURE="clapboard"  # accent=gold-painted spire shingles (fix round)
ANCHOR=(-97.96850125,41.36296732)
FOOTPRINTS=[{'gersId': 'ab8d851c-ca2d-45a7-b5b6-fe7cfe0c406d', 'version': 1, 'outline': [[-97.9685739, 41.3630322], [-97.9685707, 41.3629005], [-97.9684286, 41.3629025], [-97.9684318, 41.3630341], [-97.9685739, 41.3630322]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000009610621dfd7d58c08d32d1d677ae44404917f60ffd7d58c0dd99098673ae4440b560f3bbfa7d58c07d91d09673ae4440035a5fc9fa7d58c0996ac1e677ae44409610621dfd7d58c08d32d1d677ae4440",-97.96850125,41.36296732)
T,_th=uv_transform(ANG)
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Fix round (stage 5): steepled-ELL plan, not a filled rectangle. South nave
    # block + north-west arm (tower in NW ell); NE notch u1.5..6,v2..7.3 left open.
    # Notch orientation inferred (text-only, no photos); flagged in README.
    s.walls(U0,U1,V0,2.0,0,EAVE)                 # nave block
    s.walls(U0,1.5,2.0,V1,0,EAVE)                # north arm east of tower
    s.roof_gable(U0,U1,V0,2.0,EAVE,7.4,axis='u',over=0.35)   # cross-gabled:
    s.roof_gable(U0,1.5,2.0,V1,EAVE,6.9,axis='v',over=0.3)   # nave + arm gables
    s.walls(-6.0,-2.8,4.1,7.3,0,5.0)             # tower shaft to belfry sill
    # Open louvered belfry: dark recessed core, corner posts, louver slats,
    # pointed-arch opening + pediment on each side, gold shingle spire above.
    s.box(-5.75,-3.05,4.35,7.05,5.0,6.85,mat='roof')
    for cu,cv in ((-5.9,4.2),(-2.9,4.2),(-5.9,7.2),(-2.9,7.2)):
     s.box(cu-0.14,cu+0.14,cv-0.14,cv+0.14,5.0,6.95,mat='trim')
    for seg in (((-6.0,7.3),(-2.8,7.3)),((-2.8,7.3),(-2.8,4.1)),
                ((-2.8,4.1),(-6.0,4.1)),((-6.0,4.1),(-6.0,7.3))):
     s.win(seg,0.5,1.3,5.15,6.75,'gothic',mat='roof')
     for h in (5.45,5.85,6.25):  # louver slats across the arch
      a=(seg[0][0]+(seg[1][0]-seg[0][0])*0.28,seg[0][1]+(seg[1][1]-seg[0][1])*0.28)
      b=(seg[0][0]+(seg[1][0]-seg[0][0])*0.72,seg[0][1]+(seg[1][1]-seg[0][1])*0.72)
      s.seg(a,b,h,h+0.09,mat='trim',off=0.06)
     mid=((seg[0][0]+seg[1][0])/2,(seg[0][1]+seg[1][1])/2)  # pediment triangle
     s.B.g.triangle('trim',P(s.T(*seg[0]),6.85),P(s.T(*seg[1]),6.85),P(s.T(*mid),7.45))
    s.band(-6.0,-2.8,4.1,7.3,4.85,5.05,mat='trim',off=0.08)
    s.pyramid(-4.4,5.7,1.85,1.85,7.05,10.6,mat='accent')  # gold-painted shingles
    # Openings: counts per nomination text
    s.win(((-6.0,7.3),(-2.8,7.3)),0.5,1.5,0.3,2.7,'door')
    s.win(((-6.0,7.3),(-2.8,7.3)),0.5,1.1,2.8,4.1,'gothic')
    for t in (0.62,0.87): s.win(((-6.0,7.3),(1.5,7.3)),t,0.9,1.5,3.9,'gothic')  # north pair, east of tower
    for t in (0.25,0.5,0.75): s.win(S,t,0.9,1.5,3.9,'gothic')                    # south three
    for t in (0.3,0.62): s.win(((1.5,2.0),(1.5,7.3)),t,0.9,1.5,3.9,'gothic')     # east two, notch face
    for t in (0.25,0.45): s.win(W,t,0.9,1.5,3.9,'gothic')                        # west pair
    s.win(((6.0,-7.3),(6.0,2.0)),0.82,1.0,0.25,2.5,'door')                      # rear door
    # Brick foundation (dark roof mat, not gold/blue-grey) + steps + low chimney
    s.band(U0,U1,V0,2.0,0.0,0.55,mat='roof',off=0.06)
    s.band(U0,1.5,2.0,V1,0.0,0.55,mat='roof',off=0.06)
    s.steps(((-6.0,7.3),(-2.8,7.3)),0.5,w=2.0,top=0.45,n=3)
    s.chimney(5.4,0.5,0.0,4.5,0.65,mat='roof')  # text: does not rise above roofline/eave

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/main ridge 7.4m, tower spire to 10.6m, from one-story form+steep spire description; no Overture height. Total in spec is spire.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
