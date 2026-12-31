#!/usr/bin/env python3
"""Municipal Auditorium and City Hall (100003427), 201 N. 4th St., Leoti.
Evidence read/viewed: NPS nomination Section 7 + photos (see README). 1939-42 one-story restrained Moderne WPA building, 127x70 ft, buff native limestone smooth-cut blocks in running bond, water table, angled parapet cap, flat concrete roof. Overlapping volumes: taller auditorium mass (19-ft ceiling, about 2 ft taller) north/west, lower city hall/fire station south, SW void where city hall west wall steps back 20 ft. West auditorium facade symmetrical: central 12-ft stone entry portal, paired doors, glass-block sidelights, one 4-horizontal-pane metal window each side, octagonal stone above each, sign band above entry. South city-hall facade ten openings: grouped windows, city hall entrance, fire office entrance, two historic wooden garage doors (6 rows x 5 panels, glass third row) at east, slightly projecting. North facade five pilasters with openings between (many infilled/smaller); east/alley six openings. Transite vent tubes to flat roof. Photos embedded in Text PDF viewed (west/south/east/north); Photos PDF is a not-digitized placeholder PNG.
MATCH: Chosen GERS score 90.0 point-in-footprint, dist 0.0 m, area 814.7 m2, margin 66.7 over next candidate (23.3, 171.1 m2). Footprint 39.6x22.7 m matches nomination 127x70 ft (38.7x21.3 m) plus parapet/steps; name 'Museum of the Great Plains' is current use in nomination. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 39.6m at -1.2deg, v depth 22.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100003427"; NAME="Municipal Auditorium and City Hall"; GERS="ee45fc48-6ee1-49e3-a52d-f8269e120385"
ANG=-1.2; EAVE=5.9; TOTAL=6.65; W=39.6; D=22.7
WALL=[0.78, 0.66, 0.47, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.42, 0.15, 0.11, 1]; TEXTURE="ashlar"
ANCHOR=(-101.35799308333333,38.48271775)
FOOTPRINTS=[
 {'gersId': 'ee45fc48-6ee1-49e3-a52d-f8269e120385', 'version': 2, 'outline': [[-101.3577266, 38.4828357], [-101.3581749, 38.4828285], [-101.3581779, 38.4826886], [-101.3580778, 38.482685], [-101.3580778, 38.4826307], [-101.3577235, 38.482638], [-101.3577266, 38.4828357]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000032fa1bfee45659c0af6b6a8fcd3d4340e06f6a56ec5659c0d2890453cd3d434099a9ff62ec5659c0769373bdc83d43401d1b26bfea5659c087a2409fc83d43401d1b26bfea5659c0d645c0d7c63d4340af601bf1e45659c047e7fc14c73d434032fa1bfee45659c0af6b6a8fcd3d4340",-101.35799308333333,38.48271775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (two overlapping flat-roof volumes)
    s.walls(-16,23.5,-3.5,13,0,6.5)
    s.walls(-7.4,23.5,-9.6,-3.5,0,5.9)
    s.box(-15.8,23.3,-3.3,12.8,6.5,6.65,mat='roof')
    s.box(-7.2,23.3,-9.4,-3.7,5.9,6.05,mat='roof')
    # Stage 2: openings/features
    Wd=((-16,13),(-16,-3.5)); Wc=((-7.4,-3.5),(-7.4,-9.6))
    S=((-7.4,-9.6),(23.5,-9.6)); N=((23.5,13),(-16,13)); E=((23.5,-9.6),(23.5,13))
    s.win(Wd,0.22,1.3,1.6,4.2); s.win(Wd,0.78,1.3,1.6,4.2)
    s.win(Wd,0.5,2.4,0.3,3.9,'door')
    s.win(Wc,0.35,1.2,1.6,4.0); s.win(Wc,0.68,1.2,1.6,4.0)
    for t in (0.07,0.15,0.23,0.32,0.52,0.59): s.win(S,t,1.25,1.5,4.0)
    s.win(S,0.42,1.7,0.25,3.6,'door'); s.win(S,0.68,1.7,0.25,3.6,'door')
    s.win(S,0.82,3.3,0.1,4.1,'door'); s.win(S,0.93,3.3,0.1,4.1,'door')
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92): s.win(N,t,1.2,2.0,4.6)
    for t in (0.15,0.32,0.62,0.8): s.win(E,t,1.15,1.6,4.0)
    s.win(E,0.47,1.1,0.25,3.2,'door'); s.win(E,0.95,1.1,0.25,3.2,'door')
    # Stage 3: materials/refinement
    s.band(-16,23.5,-3.5,13,6.18,6.5,mat='trim',off=0.08)
    s.band(-7.4,23.5,-9.6,-3.5,5.6,5.9,mat='trim',off=0.08)
    s.band(-16,23.5,-3.5,13,0,0.55,mat='trim',off=0.05)
    s.band(-7.4,23.5,-9.6,-3.5,0,0.55,mat='trim',off=0.05)
    for u in (-8,0,8,16,22): s.box(u-0.3,u+0.3,12.9,13.18,0,6.5,mat='wall')
    for u in (-12,-4,4,12,20): s.box(u-0.28,u+0.28,-3.78,-3.5,0,6.5,mat='wall')
    s.box(-16.18,-16,2.2,7.3,4.35,5.0,mat='accent')
    s.win(Wd,0.22,0.55,4.75,5.3,'disc'); s.win(Wd,0.78,0.55,4.75,5.3,'disc')
    s.steps(Wd,0.5,w=3.0,top=0.35,n=3); s.steps(S,0.42,w=2.2,top=0.35,n=3)
    for u in range(-12,22,6): s.cyl(u,4.5,0.11,6.6,7.15,mat='trim',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.9m city-hall parapet / total 6.65m auditorium parapet from 19-ft auditorium ceiling + structure and photo proportion; Overture height 5.6m corroborates.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
