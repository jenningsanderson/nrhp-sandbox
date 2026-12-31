#!/usr/bin/env python3
"""Butler, Dr. John L., House (86002848), 313 Oak St., Sheridan, Grant County, Arkansas.
Evidence: NPS nomination Text PDF Section 7 read + exterior photo(s) viewed in Text PDF
(Photos PDF is a 1924-byte placeholder, not digitized separately). One-story Colonial Revival frame cottage, narrow weatherboard, high brick foundation, composition-shingled hipped roof with transverse gables, eight-pane casements in pediments, SE front gable projection with oval leaded-glass window flanked by keystones, L-shaped porch on Doric columns with brick pier bases and square brick corner columns, three brick chimneys, six-over-six double-hung windows, walnut entry door with leaded transom/sidelights, rear sleeping porch. Photo viewed from northeast (Text PDF p.9): oval gable window, focal triple window, flat porch roof on columns, hip roof, chimneys.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 192.3m2, margin 65.5 over next candidate; L-shaped footprint fits main block + SE projection + porch wrap. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, v north-ish; explicit hand dimensions, no generator."""
import math, sys
from pathlib import Path
REF="86002848"; NAME="Butler, Dr. John L., House"; GERS="51c3976d-c94c-4f60-8a4d-6bb85ff864d9"
ANG=0.0; EAVE=3.6; TOTAL=5.8
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.25, 0.28, 0.32, 1]; TEXTURE="weatherboard"
ANCHOR=(-92.40178119,34.30985885)
FOOTPRINTS=[{'gersId': '51c3976d-c94c-4f60-8a4d-6bb85ff864d9', 'version': 4, 'outline': [[-92.4017019, 34.3099108], [-92.401903, 34.3099084], [-92.4019019, 34.3098442], [-92.401851, 34.3098448], [-92.4018505, 34.3098148], [-92.4016696, 34.3098169], [-92.4016705, 34.3098656], [-92.4017011, 34.3098653], [-92.4017019, 34.3099108]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006ecfe27bb51957c0ae563728ab274140844a5cc7b81957c0ba601514ab274140d12cbfc2b81957c07aed88f9a82741405ab741edb71957c0f76a91fea827414066d828ebb71957c08ce8e802a827414009f368f4b41957c0c29f8614a827414026512ff8b41957c0e5130dada92741401ad18778b51957c026d588aaa92741406ecfe27bb51957c0ae563728ab274140",-92.40178119,34.30985885)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (main north block + SE gable projection)
    s.walls(-11.2,7.3,-1.6,5.7,0,EAVE); s.walls(-6.4,10.3,-4.9,0.7,0,EAVE)
    s.roof_hip(-11.2,7.3,-1.6,5.7,EAVE,TOTAL,2.6)
    s.roof_gable(1.5,10.3,-4.9,0.7,EAVE,5.5,axis='u',over=0.35)
    s.band(-11.2,10.3,-4.9,5.7,0,0.7,mat='accent',off=0.05)
    # Stage 2: openings/features (east front at +u, porch wrap east+north of projection)
    E=((10.3,-4.9),(10.3,0.7)); N=(( -11.2,5.7),(7.3,5.7)); S=((10.3,-4.9),(-6.4,-4.9)); W=((-11.2,5.7),(-11.2,-1.6))
    s.win(E,0.5,1.7,1.0,2.9); s.win(E,0.5,0.85,4.15,5.0,'disc')
    for t in (0.18,0.42,0.66,0.88): s.win(N,t,0.95,1.05,2.85)
    for t in (0.25,0.5,0.75): s.win(S,t,0.95,1.05,2.85); s.win(W,t,0.95,1.05,2.85)
    s.win(((7.3,0.7),(7.3,5.7)),0.45,1.05,0.35,2.75,'door')
    s.win(((7.3,0.7),(7.3,5.7)),0.45,1.5,2.85,3.3)
    # Stage 3: materials/refinement - L porch, Doric columns on brick piers, chimneys
    s.box(7.3,10.45,-4.9,1.15,3.25,3.45,mat='roof')
    for v in (-4.55,-2.1,0.35,1.0): s.column(10.15,v,0.7,3.25,0.13); s.box(9.9,10.4,v-0.25,v+0.25,0,0.7,mat='accent')
    for u in (8.2,9.3): s.column(u,0.95,0.7,3.25,0.13)
    s.box(7.0,10.45,-4.9,1.15,0,0.32,mat='trim')
    for u,v in ((5.8,4.6),(-9.5,4.8),(5.8,-3.6)): s.chimney(u,v,4.2,6.1,0.7,mat='accent')
    s.steps(((10.45,-1.0),(10.45,1.15)),0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.8m from nomination form/photo proportion; Overture height 5.19m noted.",photo_credit="NRHP nomination Text PDF photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
