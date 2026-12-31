#!/usr/bin/env python3
"""Minor Sod House (04001428), SW 1/4, SW1/4, NW 1/4, SW 1/4, S.20, T.5S, R.36W, McDonald.
Evidence read/viewed: NPS nomination Section 7 + photos (see README). 1907 one-story sod house, rectangular 48x19 ft, length N-S, 24-inch stacked native-sod brick walls, 8-ft eave walls, 12-ft peaked gable end walls extending above sidewalls, gabled roof galvanized corrugated tin (orig. wood shingles), 12-inch eave overhang open soffits, red brick chimney 2 ft above peak about 15 ft from south end. Exterior cement-coated (c.1918), painted 2001; wood-framed stucco lean-to 16x10 ft on east side south end, walls sloping 8 ft to 5.5 ft, same roofing. Nine double-sash windows c.24x57 in. set near outer wall edge (double window west living room), doors centred south gable end and near centre west eave side, screen doors. Root cellar SW separate. B/W Photos PDF viewed: pale cement walls, light metal roof, tall narrow windows.
MATCH: Assumptive nearest: chosen GERS score 29.9, dist 10.1 m, area 118.9 m2, only candidate. Footprint 14.8x8.0 m matches 48-ft length (14.6 m) and 19-ft main width + 10-ft east lean-to merged into one ML rectangle (8.8 m nominal). Rural address has no road name, so road-match test cannot corroborate; flagged assumptive/identity_held in report. Size/plan convergence is strong. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.8m at 90deg, v depth 8.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04001428"; NAME="Minor Sod House"; GERS="050f322c-a4e8-4b7c-b267-61f68c9b6c9d"
ANG=90; EAVE=2.44; TOTAL=3.66; W=14.8; D=8.0
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.3, 0.24, 0.19, 1]; TEXTURE="stucco"
ANCHOR=(-101.3941245,39.601424)
FOOTPRINTS=[
 {'gersId': '050f322c-a4e8-4b7c-b267-61f68c9b6c9d', 'version': 4, 'outline': [[-101.394078, 39.601357], [-101.394078, 39.601491], [-101.394171, 39.601491], [-101.394171, 39.601357], [-101.394078, 39.601357]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ad84ee92385959c03f1c2444f9cc4340ad84ee92385959c04feb36a8fdcc4340068200193a5959c04feb36a8fdcc4340068200193a5959c03f1c2444f9cc4340ad84ee92385959c03f1c2444f9cc4340",-101.3941245,39.601424)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (sod main block + east lean-to; +v west)
    s.walls(-7.4,7.4,-1.8,4.0,0,2.44)
    s.roof_gable(-7.4,7.4,-1.8,4.0,2.44,3.66,axis='u',over=0.3)
    s.walls(-7.4,-2.5,-4.0,-1.8,0,1.7)
    s.roof_shed_u(-7.4,-2.5,-4.0,-1.8,2.44,1.7,over=0.2)
    # Stage 2: openings/features (u north, south gable at -u, west eave at +v)
    Sg=((-7.4,4.0),(-7.4,-1.8)); Ng=((7.4,-1.8),(7.4,4.0))
    Wd=((7.4,4.0),(-7.4,4.0)); E=((-2.5,-1.8),(7.4,-1.8))
    s.win(Sg,0.5,1.0,0.1,2.15,'door'); s.win(Sg,0.78,0.62,0.75,2.2)
    for t in (0.1,0.28,0.82): s.win(Wd,t,0.62,0.75,2.2)
    s.win(Wd,0.53,0.62,0.75,2.2); s.win(Wd,0.565,0.62,0.75,2.2)
    s.win(Wd,0.42,0.95,0.1,2.15,'door')
    for t in (0.25,0.55,0.85): s.win(E,t,0.62,0.75,2.2)
    s.win(Ng,0.5,0.62,0.75,2.2)
    for t in (0.3,0.7): s.win(((-2.5,-4.0),(-7.4,-4.0)),t,0.7,0.7,1.55)
    s.win(((-7.4,-1.8),(-7.4,-4.0)),0.5,0.7,0.7,1.55)
    # Stage 3: materials/refinement
    s.chimney(-2.8,1.1,3.3,4.35,0.55,mat='accent')
    s.band(-7.4,7.4,-1.8,4.0,0,0.35,mat='trim',off=0.05)
    s.band(-7.4,-2.5,-4.0,-1.8,0,0.3,mat='trim',off=0.05)
    s.steps(Sg,0.5,w=1.5,top=0.18,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.44m (8 ft) and total 3.66m (12 ft gable peak) directly from nomination.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
