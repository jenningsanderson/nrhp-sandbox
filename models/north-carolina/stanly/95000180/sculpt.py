#!/usr/bin/env python3
"""Opera House--Starnes Jewelers Building (95000180), 127--133 W. Main St., Albemarle.
Evidence: 1907-08 two-story-with-attic (2.5-story) Colonial Revival brick commercial building, parapet-front standing-seam metal roof, pair of storefronts flanking center stair doorway, opera house/offices above; 1939 Art Moderne black Carrara glass storefronts with plate glass/chromium; round pivot windows with spider-web muntins noted in district nomination. NPS PDFs not digitized; NC HPO nomination extracts read, no photo viewed.
MATCH: Rejected nearest north-side footprint (7.5m, 533m2): nomination/district text places building on SOUTH side of W Main St. Chosen south-side 478.5m2, 16.7m, score 23.3, size fits two storefronts + deep hall; smaller 244m2 south-west neighbour rejected as too narrow for 127-133 frontage. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="95000180"; NAME='Opera House--Starnes Jewelers Building'; GERS="75438c92-464a-4022-a0e9-540d453bf9d0"
ANG=0; EAVE=9.4; TOTAL=10.6
WALL=[0.58, 0.35, 0.28, 1]; ROOF=[0.5, 0.52, 0.54, 1]; ACCENT=[0.08, 0.08, 0.09, 1]; TEXTURE="brick"
ANCHOR=(-80.19880197,35.35009675)
FOOTPRINTS=[
 {'gersId': '75438c92-464a-4022-a0e9-540d453bf9d0', 'version': 1, 'outline': [[-80.1987034, 35.3502294], [-80.1988823, 35.350231], [-80.1988995, 35.3499633], [-80.1987227, 35.3499633], [-80.1987034, 35.3502294]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a826778eb70c54c0828c2551d4ac41403590d37cba0c54c0cf85915ed4ac414035ecf7c4ba0c54c06e26f098cbac4140435e6adfb70c54c06e26f098cbac4140a826778eb70c54c0828c2551d4ac4140",-80.19880197,35.35009675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-8.2,8.2,-14.8,14.8,0,9.4)
    # Parapet-front attic story: brick parapet + side returns, standing-seam
    # shed roof set back behind it (not a flat slab), attic openings in parapet.
    s.box(-8.2,8.2,14.15,14.8,9.4,10.6,mat='wall')  # front parapet / attic face
    s.box(-8.2,-7.55,-14.8,14.8,9.4,10.35,mat='wall'); s.box(7.55,8.2,-14.8,14.8,9.4,10.35,mat='wall')
    s.roof_shed_v(-8.2,8.2,-14.8,14.15,9.55,10.35,over=0.05)  # standing-seam roof behind parapet
    for t in (0.25,0.5,0.75): s.win(((-8.2,14.85),(8.2,14.85)),t,0.8,9.75,10.3,'rect')  # attic openings (inferred)
    s.box(-8.35,8.35,14.1,14.95,10.45,10.6,mat='trim')  # parapet coping
    # Stage 2: openings / bay rhythm
    s.win(((-8.2,14.8),(8.2,14.8)),0.14,1.5,5.2,8.6,'arch')
    s.win(((-8.2,14.8),(8.2,14.8)),0.32,1.5,5.2,8.6,'arch')
    s.win(((-8.2,14.8),(8.2,14.8)),0.68,1.5,5.2,8.6,'arch')
    s.win(((-8.2,14.8),(8.2,14.8)),0.86,1.5,5.2,8.6,'arch')
    s.win(((-8.2,14.8),(8.2,14.8)),0.5,1.1,5.6,8.2,'disc')
    # Ground storefront glazing is on the Carrara front plane only (stage 3);
    # no duplicated windows behind it. Centre stair door on that front plane.
    s.win(((-8.2,15.2),(8.2,15.2)),0.5,1.4,0.2,3.6,'door')
    s.win(((8.2,-14.8),(8.2,14.8)),0.2,1.05,5.2,8.4,'rect')
    s.win(((8.2,-14.8),(8.2,14.8)),0.4,1.05,5.2,8.4,'rect')
    s.win(((8.2,-14.8),(8.2,14.8)),0.6,1.05,5.2,8.4,'rect')
    s.win(((8.2,-14.8),(8.2,14.8)),0.8,1.05,5.2,8.4,'rect')
    s.win(((-8.2,-14.8),(-8.2,14.8)),0.3,1.05,5.2,8.4,'rect')
    s.win(((-8.2,-14.8),(-8.2,14.8)),0.55,1.05,5.2,8.4,'rect')
    s.win(((-8.2,-14.8),(-8.2,14.8)),0.8,1.05,5.2,8.4,'rect')
    s.win(((-8.2,-14.8),(8.2,-14.8)),0.3,1.2,5.2,8.4,'rect')
    s.win(((-8.2,-14.8),(8.2,-14.8)),0.7,1.2,5.2,8.4,'rect')
    # Stage 3: materials / documented features / refinement
    s.band(-8.2,8.2,-14.8,14.8,9.15,9.75,mat='trim',off=0.12)  # parapet cornice
    s.box(-8.2,8.2,14.8,15.15,0,4.25,mat='accent')  # 1939 black Carrara glass storefront band
    s.win(((-8.2,15.2),(8.2,15.2)),0.22,4.4,0.5,3.7); s.win(((-8.2,15.2),(8.2,15.2)),0.78,4.4,0.5,3.7)
    for u in (-6.5,-3.2,3.2,6.5): s.box(u-0.06,u+0.06,15.12,15.24,0.4,3.8,mat='trim')  # chromium storefront framing (1939)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
