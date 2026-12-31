#!/usr/bin/env python3
"""Nation, Carry A., House (71000303), 211 W. Fowler Ave., Medicine Lodge.
Evidence read/viewed: NPS nomination Section 7 + photos (see README). Ca.1882 one-story L-shaped red-brick dwelling, painted yellow, main block + ell, small rear wings added later. Main section three bays wide/one deep, ell one bay wide/two deep. Porch across front from middle bay of main block to ell: four white turned posts, single-pitch roof, turned balusters, three steps, grey wood floor. Two white front doors (parlor + central hall, transoms), white wood frames, low arched openings with radiating brick voussoirs, 1/1 sash, stone sills. Gable roof E-W ridge on main block, N-S ridge on ell, plain white cornices/gable overhangs, reshingled roof, one central red brick chimney on main section, metal flue on ell, chimney on rear additions, brick foundation/full basement. B/W Photos PDF viewed: front (south) elevation, main block left with porch centre, gable-front ell right, central chimney.
MATCH: REASSIGNED by name/plan convergence, identity_held: chosen named 'Carrie Nation House' GERS score 15.4, dist 82.9 m, area 156.2 m2. Rejected nearest 928.9 m2 at 9.6 m (far too large for one-story house, likely museum/commercial complex) and 284.8/359.2 m2 neighbours at 23.6 m (oversize, unnamed). Named L-shaped 14.8x13.8 m footprint (north main bar + SE ell) matches nomination L-plan and photo; NRHP point appears offset NE toward Fowler Ave. Identity held for judge/coordinator. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.8m at -0.6deg, v depth 13.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000303"; NAME="Nation, Carry A., House"; GERS="5033d8ba-c848-4139-8253-279d2ee1e716"
ANG=-0.6; EAVE=3.6; TOTAL=5.9; W=14.8; D=13.8
WALL=[0.88, 0.72, 0.38, 1]; ROOF=[0.45, 0.38, 0.33, 1]; ACCENT=[0.24, 0.2, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-98.582035375,37.2755902875)
FOOTPRINTS=[
 {'gersId': '5033d8ba-c848-4139-8253-279d2ee1e716', 'version': 1, 'outline': [[-98.5819474, 37.2756588], [-98.5821123, 37.2756619], [-98.5821143, 37.2755943], [-98.5820553, 37.2755932], [-98.5820559, 37.2755695], [-98.582023, 37.2755689], [-98.5820239, 37.2755385], [-98.5819509, 37.2755372], [-98.5819474, 37.2756588]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000081bf4ea03ea558c0646d9dc948a342405cc6f25341a558c06aa09ee348a342402c42565c41a558c065bb8cac46a34240a97ddf6440a558c0008052a346a3424068bc636740a558c0362383dc45a3424045a165dd3fa558c0b9a57ad745a3424062ff2be13fa558c0fb2477d844a342402dd8fcae3ea558c06c6a8fcd44a3424081bf4ea03ea558c0646d9dc948a34240",-98.582035375,37.2755902875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (main bar + SE ell, cross gables)
    s.walls(-7,7.8,0.3,7.9,0,3.6)
    s.roof_gable(-7,7.8,0.3,7.9,3.6,5.9,axis='u',over=0.35)
    s.walls(1,7.5,-5.9,0.3,0,3.6)
    s.roof_gable(1,7.5,-5.9,0.3,3.6,5.7,axis='v',over=0.35)
    # Stage 2: openings/features (front south)
    S=((-7,0.3),(1,0.3)); SE=((1,-5.9),(7.5,-5.9)); Wd=((-7,7.9),(-7,0.3)); E=((7.5,-5.9),(7.5,7.9)); N=((7.8,7.9),(-7,7.9))
    s.win(S,0.18,0.95,0.9,2.9,'arch')
    s.win(S,0.48,1.18,0.35,3.05,'door'); s.win(S,0.78,1.18,0.35,3.05,'door')  # two front doors
    s.win(SE,0.5,0.95,0.9,2.9,'arch')
    s.win(((1,0.3),(1,-5.9)),0.45,0.9,0.9,2.9,'arch')
    for t in (0.3,0.7): s.win(Wd,t,0.9,0.9,2.9,'arch')
    for t in (0.2,0.5,0.82): s.win(E,t,0.9,0.9,2.9,'arch')
    for t in (0.2,0.5,0.8): s.win(N,t,0.9,0.9,2.9,'arch')
    # Stage 3: materials/refinement
    # stage-5: porch across front middle bay to ell, wrapping ell west face
    s.box(-4.9,1.0,-2.25,0.3,0.4,0.62,mat='trim')
    s.box(-0.7,1.0,-5.1,-2.25,0.4,0.62,mat='trim')
    s.roof_shed_v(-5.0,1.05,-2.4,0.35,3.0,3.6,over=0.15)
    s.roof_shed_u(-0.85,1.05,-5.2,-2.25,3.0,3.6,over=0.15)
    for u in (-4.65,-2.9,-1.15,0.8): s.column(u,-2.1,0.62,3.05,r=0.13)  # four turned posts
    for v in (-3.4,-4.9): s.column(-0.55,v,0.62,3.05,r=0.13)
    s.rail(((-4.8,-2.15),(0.9,-2.15)),0.62,1.4,n=15)
    s.rail(((-0.6,-2.2),(-0.6,-5.0)),0.62,1.4,n=7)
    s.steps(((-4.9,-2.25),(1.0,-2.25)),0.5,w=2.2,top=0.5,n=3)
    s.band(-7,7.8,0.3,7.9,3.25,3.65,mat='trim',off=0.1)  # white cornice
    s.band(1,7.5,-5.9,0.3,3.35,3.6,mat='trim',off=0.07)
    s.band(-7,7.8,0.3,7.9,0,0.45,mat='accent',off=0.04)
    s.band(1,7.5,-5.9,0.3,0,0.45,mat='accent',off=0.04)
    s.chimney(0.4,4.1,5.2,6.7,0.75,mat='roof')  # central red-brick chimney
    s.cyl(4.2,-2.8,0.14,5.2,6.2,mat='accent',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m one-story + basement; total 5.9m main gable ridge from photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
