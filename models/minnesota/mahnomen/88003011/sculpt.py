#!/usr/bin/env python3
"""Mahnomen City Hall (88003011), 104 W. Madison Ave., Mahnomen.
Evidence: 1937 WPA reinforced-concrete building encased in random-coursed ashlar fieldstone, SW corner Main/Madison; modified L plan: two-story hipped-roof block (fire station below, council above), one-story hipped-roof former municipal liquor store at southeast (now library, pair of central doors flanked by large fixed windows, north wall three double-transom sets), three-story bell tower at north junction with north wooden door, tall narrow 14-light windows mid-level north/east, third-story bell openings steel-panelled 1984; CITY HALL raised letters on concrete lintel, four casements above entry, three small fixed windows second-story east, casements west, south elevation no openings; 1948 one-story west addition flush with facade, two-thirds as deep, stone facade reused, brick other walls, two north garage doors (one later enclosed); smooth concrete cornice tiers, belt course, wide concrete window/door surrounds imitating quoins. Photos 1,3,5 viewed.
MATCH: Chosen candidate 0: score 36.1, dist 3.9 m, area 297.9 m2 (22.8x15.2 m L). The historic building's one-story east library wing is a separate Overture footprint (candidate 1, GERS 000d7c0b-9277-42db-9b91-0dd8dae92cd1, score 32.7, dist 22.0 m, area 153.1 m2, named Mahnomen Public Library); both footprints listed in FOOTPRINTS and wing modelled, primary GERS is candidate 0. Identity confident; footprint split across two GERS (one-of-several).
Anchor = footprint ring vertex-mean (-95.96918128, 47.31406603), never NRHP point [-95.96929218499997, 47.314181329000064].
Frame angle 0 deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="88003011"; NAME="Mahnomen City Hall"; GERS="69fd8e84-317a-4c70-9bca-91c51b5a68e4"
ANG=0; EAVE=7.0; TOTAL=10.2
WALL=[0.42, 0.36, 0.3, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="stone"
ANCHOR=(-95.96918128,47.31406603)
FOOTPRINTS=[
 {'gersId': '69fd8e84-317a-4c70-9bca-91c51b5a68e4', 'version': 1, 'outline': [[-95.9690408, 47.3141469], [-95.9693417, 47.3141462], [-95.9693412, 47.3140416], [-95.969162, 47.314042], [-95.9691619, 47.3140096], [-95.9690401, 47.3140099], [-95.9690408, 47.3141469]]},
 {'gersId': '000d7c0b-9277-42db-9b91-0dd8dae92cd1', 'version': 1, 'outline': [[-95.9690334, 47.3140112], [-95.9688192, 47.3140097], [-95.9688177, 47.3140957], [-95.9690305, 47.3140957], [-95.9690334, 47.3140112]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000571fb4c304fe57c0e4d132f735a847408a09c5b109fe57c0d39453f135a84740962aacaf09fe57c0b1cae08332a84740a9a10dc006fe57c004c93b8732a84740df41a2bf06fe57c0a550717731a84740ce80c4c004fe57c0648ff57931a84740571fb4c304fe57c0e4d132f735a84740",-95.96918128,47.31406603)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-1.5,6.2,-6.2,8.9,0,7.0)  # 1937 two-story block
    s.roof_hip(-1.5,6.2,-6.2,8.9,7.0,8.3,2.2,over=0.25)
    s.walls(6.2,10.66,3.4,8.94,0,10.2)  # three-story bell tower, NE junction
    s.box(6.0,10.86,3.2,9.14,10.2,10.45,mat='trim')  # concrete cap tier
    s.walls(6.2,10.66,-6.2,3.4,0,7.0)  # east strip south of tower (two-story depth)
    s.box(6.1,10.76,-6.3,3.5,7.0,7.2,mat='roof')
    s.walls(-12.1,-1.5,-2.7,8.9,0,3.9)  # 1948 one-story west addition
    s.box(-12.3,-1.3,-2.9,9.1,3.9,4.15,mat='trim')  # parapet cap
    s.walls(10.66,27.5,-6.2,3.3,0,3.7)  # east library wing (separate GERS footprint)
    s.roof_hip(10.66,27.5,-6.2,3.3,3.7,5.3,3.0,over=0.3)
    # Stage 2 openings

    N=((-12.1,8.9),(10.66,8.9))
    s.win(N,0.16,3.2,0.15,3.3,'door'); s.win(N,0.32,3.2,0.15,3.3,'door')  # 1948 garage doors (police)
    s.win(N,0.47,1.6,0.15,2.9,'door')  # CITY HALL entry
    for t in (0.52,0.60,0.68):
        s.win(N,t,0.95,4.6,6.3)  # casements above entry
    s.win(N,0.90,1.1,0.15,2.7,'door')  # tower north door
    s.win(N,0.90,0.75,4.2,6.6); s.win(N,0.90,0.9,8.0,9.7)  # tower tall + bell opening
    E=((27.5,-6.2),(27.5,3.3))
    s.win(E,0.5,1.7,0.15,2.8,'door')
    for t in (0.22,0.78):
        s.win(E,t,2.2,0.9,2.9)  # library large fixed windows
    LN=((10.66,3.3),(27.5,3.3))
    for t in (0.25,0.5,0.75):
        s.win(LN,t,1.8,1.1,2.7)  # library north double-transom sets
    TE=((10.66,3.4),(10.66,8.94))
    s.win(TE,0.5,0.75,4.2,6.6); s.win(TE,0.5,0.9,8.0,9.7)
    W=((-1.5,-6.2),(-1.5,8.9))
    for t in (0.25,0.45,0.65):
        s.win(W,t,0.9,4.6,6.3)  # second-story west casements (above addition roof zone)
    # Stage 3 refinement

    s.band(-1.5,10.66,-6.2,8.9,6.7,7.0,mat='trim',off=0.09)  # concrete cornice tiers
    s.band(-1.5,10.66,-6.2,8.9,3.45,3.7,mat='trim',off=0.07)  # belt course
    s.band(6.2,10.66,3.4,8.94,9.9,10.2,mat='trim',off=0.09)
    s.box(-0.6,3.4,8.9,9.15,3.05,3.4,mat='trim')  # CITY HALL lintel (lettering not modelled)
    s.chimney(8.4,6.0,10.2,11.3,0.85)  # tower-top chimney seen in photos
    s.chimney(2.0,-3.0,7.6,8.9,0.8)
    s.box(26.9,28.1,-2.6,0.6,2.85,3.05,mat='trim')  # library entry awning slab
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF" if "88003011"!="100012386" else "MN SHPO nomination (NPS PDFs not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
