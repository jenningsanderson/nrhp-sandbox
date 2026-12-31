#!/usr/bin/env python3
"""Oak Grove School (91000693), US 270, 6 mi. E of Sheridan, Oak Grove Community, Grant County, Arkansas.
Evidence: NPS nomination Text PDF Section 7 read + exterior photo(s) viewed in Text PDF
(Photos PDF is a 1924-byte placeholder, not digitized separately). Single-story four-room WPA schoolhouse 1938, rectangular plan, continuous concrete foundation, novelty-sided wood-frame walls, composition-shingled gable-on-hipped roof, exposed rafters (Craftsman), two central interior chimneys, northern central projecting gable porch on two square columns over raised concrete platform with two doors/six-pane transoms and no north windows, eastern four sets of tripled nine-over-nine double-hung windows, western projecting gable porch with double doors/twelve-pane transom. Photo viewed from northwest (Text PDF p.14): gable-on-hip roof, projecting porch, triple windows, rafter tails.
MATCH: score 36.8 (>=34), dist 3.2m, area 384.0m2, margin 36.8 over next candidate; 16.4x23.6m rectangle fits four-room schoolhouse. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -8.7deg from east, v north-ish; explicit hand dimensions, no generator."""
import math, sys
from pathlib import Path
REF="91000693"; NAME="Oak Grove School"; GERS="fd672ccb-b62b-4a2d-82c1-65dc23c8a453"
ANG=-8.7; EAVE=3.8; TOTAL=6.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.55, 0.52, 0.48, 1]; TEXTURE="novelty siding"
ANCHOR=(-92.28109935,34.31595495)
FOOTPRINTS=[{'gersId': 'fd672ccb-b62b-4a2d-82c1-65dc23c8a453', 'version': 4, 'outline': [[-92.2811682, 34.3160709], [-92.2812063, 34.3158607], [-92.2810305, 34.315839], [-92.2809924, 34.3160492], [-92.2811682, 34.3160709]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000036ebe7a8fe1157c0d05be10275284140777bb548ff1157c0bc4b981f6e2841406dab5967fc1157c092e68f696d2841402c1b8cc7fb1157c0a7f6d84c7428414036ebe7a8fe1157c0d05be10275284140",-92.28109935,34.31595495)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - rectangular block, gable-on-hip roof (ridge along v/N-S)
    s.walls(-8.2,8.2,-11.8,11.8,0,EAVE)
    s.roof_hip(-8.2,8.2,-11.8,11.8,EAVE,TOTAL,4.2,over=0.55)
    s.roof_gable(-4.6,4.6,-8.5,8.5,5.35,TOTAL,axis='v',over=0.25)
    s.band(-8.2,8.2,-11.8,11.8,0,0.65,mat='accent',off=0.05)
    # Stage 2: openings - north two doors/no windows, east 4 triple windows, west porch doors
    N=((-8.2,11.8),(8.2,11.8)); E=((8.2,-11.8),(8.2,11.8)); W=((-8.2,11.8),(-8.2,-11.8)); S=((8.2,-11.8),(-8.2,-11.8))
    s.win(N,0.38,1.05,0.65,2.95,'door'); s.win(N,0.62,1.05,0.65,2.95,'door')
    for t in (0.16,0.39,0.62,0.85): s.win(E,t,2.7,1.15,3.25); s.win(W,t,2.2,1.15,3.25)
    s.win(S,0.35,1.4,1.15,3.1); s.win(S,0.65,1.4,1.15,3.1)
    # Stage 3: north+west gable porches, columns, platform/steps, chimneys, rafter brackets
    s.walls(-2.6,2.6,11.8,14.0,3.15,3.3,sides="EW"); s.roof_gable(-2.6,2.6,11.8,14.1,3.3,4.85,axis='v',over=0.35)
    for u in (-2.25,2.25): s.column(u,13.7,0.65,3.3,0.17)
    s.box(-2.7,2.7,11.8,14.1,0,0.65,mat='accent'); s.steps(((-2.7,14.1),(2.7,14.1)),0.5,w=2.2,top=0.65,n=3)
    s.roof_gable(-10.3,-8.2,-2.4,2.4,3.25,4.7,axis='u',over=0.3)
    for v in (-2.05,2.05): s.column(-10.0,v,0.55,3.25,0.16)
    s.box(-10.35,-8.2,-2.5,2.5,0,0.55,mat='accent')
    for v in (-3.2,3.2): s.chimney(0,v,5.2,6.55,0.75,mat='accent')
    s.brackets(E,3.72,n=14); s.brackets(W,3.72,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination form/photo proportion; Overture height 5.02m noted.",photo_credit="NRHP nomination Text PDF photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
