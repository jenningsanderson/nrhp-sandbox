#!/usr/bin/env python3
"""Chambers House (S. College Ave., Newark).
Evidence: Text p.42: 'Queen-Anne style, two-story, frame dwelling...1890...rectangular with a gable end facade...cross gables, bay windows, a wrap-around porch'; weatherboard, 2/2 sash, paneled shutters first/louvered second; facade gable 3 bays first, transomed doorway in glazed 3-sided vestibule, 2nd-floor bay window fish-scale/diamond shingles; porch to south elevation, paired Tuscan columns on tall brick piers, turned baluster railing, notched rafter ends; facade+cross gables chamfered diagonal bracing, hexagonal shingles; standing seam tin roof; carriage house rear (2nd contributing, separate - not in footprint). Photo NE facade: gable front east, wrap porch, cross gable north, bay window.
MATCH: Top candidate: score 90.0, point-in-footprint, dist 0.0 m, area 244.6 m2, Overture name 'University Visitors Center Annex' (current use). Rectangle 26.4x9.9 m is longer than 1890 house alone - western part modelled as lower rear annex wing, flagged; carriage house excluded.
Frame ANG=0 deg: u along footprint long axis/facade, v across; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001389"; NAME='Chambers House'; GERS="965ad363-eb23-4e13-91f6-91f04ffd0e32"
ANG=0; EAVE=6.8; TOTAL=10.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.38, 0.24, 0.2, 1]; TEXTURE="weatherboard"  # accent=brick-brown porch piers
ANCHOR=(-75.7539114, 39.67827082)
FOOTPRINTS=[
 {'gersId': '965ad363-eb23-4e13-91f6-91f04ffd0e32', 'version': 2, 'outline': [[-75.7537326, 39.678237], [-75.7537342, 39.6783201], [-75.7539089, 39.6783182], [-75.7539088, 39.6783177], [-75.7540409, 39.6783162], [-75.7540393, 39.6782297], [-75.7539445, 39.6782308], [-75.7539449, 39.6782518], [-75.7539301, 39.6782519], [-75.7539298, 39.6782348], [-75.7537326, 39.678237]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000076bba8273df052c0f5f75278d0d643401cb85e2e3df052c017dc6a31d3d64340746a1d0b40f052c00ba47a21d3d64340aa0ab20a40f052c023e6481dd3d643402c56c33442f052c06aacb310d3d6434085590d2e42f052c08456163bd0d64340f19f6ea040f052c0e9915044d0d643401a1f1ca240f052c000ba79f4d0d6434015be086440f052c0957950f5d0d64340b59ec66240f052c02a81de65d0d6434076bba8273df052c0f5f75278d0d64340",-75.7539114,39.67827082)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-1.0,12.6,-3.9,4.9,0,6.8)  # main rectangular block, gable facade east (+u)
    s.roof_gable(-1.0,12.6,-3.9,4.9,6.8,10.4,axis="u",over=0.4)  # standing-seam tin gable
    s.walls(3.0,8.2,4.9,5.35,0,6.2,sides="NEW")  # north cross-gable projection (footprint edge)
    s.roof_gable(3.0,8.2,-0.5,5.35,6.2,9.3,axis="v",over=0.3)
    # stage-5: west annex shrunk to a short, low, set-in rear ell
    # (4.5 m, eave 4.6) so the 1890 gable-front Queen Anne block
    # dominates; the rest of the too-big footprint is left unfilled.
    s.walls(-5.5,-1.0,-3.6,4.2,0,4.6)
    s.roof_gable(-5.5,-1.0,-3.6,4.2,4.6,6.4,axis="u",over=0.3)
    s.box(12.6,15.2,-4.4,5.3,0,0.55,mat='trim')  # east porch deck
    s.box(-1.0,12.6,-4.5,-3.9,0,0.55,mat='trim')  # south porch strip
def openings(s):
    for t in (0.18,0.82): s.win(((12.6,-3.9),(12.6,4.9)),t,1.05,1.1,3.4); s.win(((12.6,-3.9),(12.6,4.9)),t,1.0,4.1,6.3)
    s.win(((12.6,-3.9),(12.6,4.9)),0.5,1.25,0.55,3.3,"door")  # transomed doorway in vestibule
    s.win(((12.6,-3.9),(12.6,4.9)),0.5,0.9,8.0,9.4)  # gable window
    for t in (0.2,0.45,0.7,0.9): s.win(((-1,-3.9),(12.6,-3.9)),t,1.0,1.1,3.4); s.win(((-1,-3.9),(12.6,-3.9)),t,1.0,4.1,6.3)
    for t in (0.18,0.82): s.win(((12.6,4.9),(-1,4.9)),t,1.0,1.1,3.4); s.win(((12.6,4.9),(-1,4.9)),t,1.0,4.1,6.3)
    s.win(((3.0,5.35),(8.2,5.35)),0.5,1.1,4.1,6.2); s.win(((3.0,5.35),(8.2,5.35)),0.5,0.85,7.2,8.5)
    s.win(((-5.5,-3.6),(-1,-3.6)),0.5,1.0,1.1,3.2); s.win(((-5.5,-3.6),(-1,-3.6)),0.5,0.9,3.4,4.4)
    s.win(((-5.5,4.2),(-5.5,-3.6)),0.5,1.0,1.1,3.2)  # annex west window
def refine(s):
    s.box(12.6,13.7,-0.7,1.7,3.7,6.5,mat='wall')  # 2nd-floor facade bay window, shingled
    s.box(12.5,13.85,-0.85,1.85,6.5,6.75,mat='roof')
    s.win(((13.7,-0.7),(13.7,1.7)),0.5,1.3,4.1,6.2)
    for v in (-4.0,-1.3,1.4,4.9):
        s.box(14.55,15.05,v-0.25,v+0.25,0,1.15,mat='accent')  # tall brick piers, brick-brown palette
        s.column(14.8,v-0.18,1.15,3.75,0.11); s.column(14.8,v+0.18,1.15,3.75,0.11)  # paired Tuscan columns
    s.box(12.5,15.25,-4.5,5.35,3.75,4.05,mat='roof')  # east porch roof
    for u in (1.5,5.5,9.5,12.2): s.column(u,-4.3,0.55,3.75,0.11)
    s.box(-1.0,12.7,-4.6,-3.8,3.75,4.05,mat='roof')  # south porch roof
    s.rail(((15.05,-4.2),(15.05,5.1)),0.55,1.35,n=14)
    s.brackets(((12.75,-3.9),(12.75,4.9)),6.8,n=7)  # notched rafter/gable trim approx
    # stage-5: undocumented chimney removed (none in NE photo roofline)
    s.steps(((15.2,-3.9),(15.2,4.9)),0.5,w=2.0,top=0.55,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story Queen Anne: eave 6.8 m, gable ridge 10.4 m; Overture height 6.49 m near eave. Text address 196 S. College Ave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
