#!/usr/bin/env python3
"""Richfield Milling Company (16000647), 303 S. Main St., Richfield.
Evidence: c.1910 three-story heavy-timber/frame roller mill, weatherboard walls, concrete foundation, attached c.1960 one-story NE warehouse, two-story shed-roof rear extension, detached metal silo SW, narrow grain elevator displaced from the roof to the ground behind/SW of the mill by 2016 (modelled in its current ground position). NPS Text PDF digitized, Section 7 read; Photos placeholder, no photo viewed.
MATCH: Score 90.0 point-in-footprint, 491.5m2 merged mill+addition footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 64deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="16000647"; NAME='Richfield Milling Company'; GERS="7387a2ee-d567-4be8-a37a-0079f768e8d6"
ANG=64; EAVE=9.6; TOTAL=12.6
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.45, 0.42, 0.38, 1]; TEXTURE="wood"
ANCHOR=(-80.26073503,35.46589785)
FOOTPRINTS=[
 {'gersId': '7387a2ee-d567-4be8-a37a-0079f768e8d6', 'version': 4, 'outline': [[-80.2607297, 35.4658888], [-80.2606528, 35.4658583], [-80.2605656, 35.4660039], [-80.2607455, 35.4660753], [-80.2609098, 35.4658008], [-80.2608068, 35.46576], [-80.2607297, 35.4658888]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000023a69fcbaf1054c04ec9833ea2bb414018e71489ae1054c0fb88a93ea1bb41409c9d561bad1054c07b270b04a6bb414011c5e40db01054c0987cfd5aa8bb41402d8d04bfb21054c0ae39515c9fbb4140c324010fb11054c07ae40f069ebb414023a69fcbaf1054c04ec9833ea2bb4140",-80.26073503,35.46589785)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-16,10,-7,7,0,9.6)
    s.roof_gable(-16,10,-7,7,9.6,12.6,axis='u',over=0.35)
    s.walls(10,19,-6,6,0,4.2)
    s.roof_shed_v(10,19,-6,6,5.4,4.2,over=0.3)
    # Two-story shed-roof rear extension, SE end (14 ft deep x 23 ft wide).
    s.walls(-15,-8,7,11.3,0,6.2); s.roof_shed_v(-15,-8,7,11.3,7.0,6.2,over=0.25)
    # Stage 2: openings / bay rhythm
    s.win(((-16,-7),(10,-7)),0.15,1.1,1.2,3.4,'rect')
    s.win(((-16,-7),(10,-7)),0.38,1.1,1.2,3.4,'rect')
    s.win(((-16,-7),(10,-7)),0.62,1.1,1.2,3.4,'rect')
    s.win(((-16,-7),(10,-7)),0.85,1.1,1.2,3.4,'rect')
    s.win(((-16,-7),(10,-7)),0.15,1.1,4.6,6.6,'rect')
    s.win(((-16,-7),(10,-7)),0.38,1.1,4.6,6.6,'rect')
    s.win(((-16,-7),(10,-7)),0.62,1.1,4.6,6.6,'rect')
    s.win(((-16,-7),(10,-7)),0.85,1.1,4.6,6.6,'rect')
    s.win(((-16,-7),(10,-7)),0.27,1.0,7.8,9.2,'rect')
    s.win(((-16,-7),(10,-7)),0.5,1.0,7.8,9.2,'rect')
    s.win(((-16,-7),(10,-7)),0.73,1.0,7.8,9.2,'rect')
    s.win(((-16,7),(10,7)),0.2,1.1,4.6,6.6,'rect')
    s.win(((-16,7),(10,7)),0.45,1.1,4.6,6.6,'rect')
    s.win(((-16,7),(10,7)),0.7,1.1,4.6,6.6,'rect')
    s.win(((-16,-7),(-16,7)),0.5,1.5,0.2,3.2,'door')
    s.win(((10,-6),(19,-6)),0.3,1.4,0.2,3.0,'door')
    s.win(((10,-6),(19,-6)),0.7,1.4,0.2,3.0,'door')
    s.win(((-8,7),(10,7)),0.3,1.1,1.2,3.4,'rect'); s.win(((-8,7),(10,7)),0.7,1.1,1.2,3.4,'rect')  # mill rear ground row
    s.win(((-16,-7),(-16,7)),0.5,1.1,4.6,6.6,'rect'); s.win(((-16,-7),(-16,7)),0.5,1.0,7.8,9.2,'rect')  # gable-end windows
    for t in (0.3,0.7): s.win(((10,6),(19,6)),t,1.0,1.2,3.0,'rect')  # warehouse windows
    for t in (0.35,0.65): s.win(((19,-6),(19,6)),t,0.95,1.4,3.2,'rect')  # warehouse gable windows (Section 7)
    s.win(((-15,11.3),(-8,11.3)),0.5,1.4,0.2,3.0,'door'); s.win(((-15,11.3),(-8,11.3)),0.5,1.0,4.0,5.8,'rect')  # rear extension
    # Stage 3: materials / documented features / refinement
    # Grain elevator in its CURRENT position: on the ground behind/SW of the
    # mill (removed from the roof 2010; 15 ft tall, low-slope metal gable,
    # 2-over-2 windows on its side walls). Not on the rooftop.
    s.walls(-23.2,-19.2,-0.2,4.2,0,3.8)
    s.roof_gable(-23.2,-19.2,-0.2,4.2,3.8,4.57,axis='u',over=0.25)
    s.win(((-23.2,-0.2),(-23.2,4.2)),0.5,0.9,1.6,3.0,'rect'); s.win(((-19.2,-0.2),(-19.2,4.2)),0.5,0.9,1.6,3.0,'rect')
    s.cyl(-19,10,2.2,0,11.0,mat='trim',seg=14)  # detached metal silo SW, approx position
    s.cone(-19,10,2.45,11.0,12.4,mat='roof',seg=14)
    s.band(-16,10,-7,7,9.3,9.6,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
