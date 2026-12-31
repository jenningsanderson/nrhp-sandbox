#!/usr/bin/env python3
"""Woodward Theater, The (08001153), 818 Main, Woodward.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1929 two-story brick Italian Renaissance theater 48x150ft, facade south, center facade rises above roofline with scroll brackets, central entry + storefronts either side (replacement metal/glass, plate glass, ceramic tile first floor), second floor three sets of three 2/2 windows stone sills/lintels, brick pilasters stone capitals, flat roof behind brick/stone parapet rising center with stone brackets/cornice/frieze stone flowers, large metal/neon marquee parallel between floors + perpendicular 'Woodward' blade sign center, east/west solid red brick concealed, north stage house rises above neighbours, metal doors rear corners. Color Photos 1-2 viewed.
MATCH: score 38.9, dist 1.1m, margin 24.3; but 17.4x16.9m L footprint (232m2) is only front portion of documented 14.6x45.7m/668m2 building - partial footprint flagged, north candidate 1056m2 merged rejected as chosen GERS. Modelled front block + taller rear volume within footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08001153"; NAME='Woodward Theater, The'; GERS="4e14fa32-daad-48ce-95b3-1e5d992ce04b"
ANG=0; EAVE=8.6; TOTAL=12.0
WALL=[0.74, 0.62, 0.44, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.62, 0.16, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-99.38919552,36.43789610)
FOOTPRINTS=[
 {'gersId': '4e14fa32-daad-48ce-95b3-1e5d992ce04b', 'version': 4, 'outline': [[-99.3891054, 36.4379714], [-99.3892985, 36.437972], [-99.3892992, 36.4378198], [-99.3891823, 36.4378194], [-99.3891819, 36.4378971], [-99.3891058, 36.4378969], [-99.3891054, 36.4379714]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009cec551ae7d858c0abca63720f38424070784144ead858c028486c770f384240f9163147ead858c04845ad7a0a384240a7abe05ce8d858c0f54652770a3842407d2c335be8d858c0b2c11d030d384240c56b031ce7d858c0884270010d3842409cec551ae7d858c0abca63720f384240",-99.38919552,36.43789610)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-9.3,1.2,-8.5,0.1,0,8.6); s.box(-9.5,1.4,-8.7,0.3,8.6,8.95,mat='roof')
    s.walls(-9.3,8.1,0.1,8.4,0,10.9); s.box(-9.5,8.3,-0.1,8.6,10.9,11.2,mat='roof')  # stage5: stage house kept taller but not blank-oversized
    s.box(-6.7,-1.4,-8.8,-8.3,8.6,9.75,mat='wall'); s.box(-6.1,-2.0,-8.85,-8.3,9.75,10.45,mat='wall')  # stepped central raised parapet
    # openings/features
    s.win(((1.2,-8.5),(-9.3,-8.5)),0.5,2.7,0.15,3.45,'door')
    for t in (0.16,0.84): s.win(((1.2,-8.5),(-9.3,-8.5)),t,3.05,0.45,3.35)  # stage5: storefronts, plate glass
    for c in (0.2,0.5,0.8):  # three-by-three second-floor windows, regular/enlarged
        for dt in (-0.09,0,0.09): s.win(((1.2,-8.5),(-9.3,-8.5)),c+dt,0.88,5.15,7.85)
    for u in (-8.6,-4.05,0.55): s.box(u-1.65,u+1.65,-8.78,-8.48,4.95,5.18,mat='trim'); s.box(u-1.65,u+1.65,-8.78,-8.48,7.85,8.08,mat='trim')  # stone sills/lintels
    for u in (2.8,4.65,6.5): s.box(u-0.52,u+0.52,-0.04,0.14,5.4,8.2,mat='accent')  # stage-house south windows above front roof (panels; win flips on re-entrant face)
    for u in (-6.0,-1.0,4.0): s.box(u-0.42,u+0.42,-0.24,0.1,0,10.9,mat='wall')  # stage-house pilasters, proud of south face
    for t in (0.08,0.92): s.win(((-9.3,8.4),(8.1,8.4)),t,1.2,0.2,2.8,'door')
    # materials/refinement
    s.box(-9.05,0.95,-10.35,-8.5,3.85,4.35,mat='trim'); s.box(-9.05,0.95,-10.48,-10.32,4.35,4.85,mat='accent')  # stage5: marquee slab + fascia, not garbled block
    for u in (-8.4,-4.05,0.3): s.column(u,-10.15,4.85,6.4,0.05,mat='accent')
    s.box(-4.42,-3.68,-10.75,-8.45,4.85,11.55,mat='trim'); s.box(-4.32,-3.78,-10.82,-8.5,5.05,11.35,mat='accent')  # perpendicular blade sign with border, stays a sign
    s.box(-4.55,-3.55,-10.85,-10.6,11.35,11.85,mat='accent')
    for u in (-8.95,-6.35,-1.75,0.85):
        s.box(u-0.34,u+0.34,-8.8,-8.45,4.9,8.6,mat='wall'); s.box(u-0.46,u+0.46,-8.86,-8.45,8.15,8.6,mat='trim')  # pilasters + stone capitals
    s.band(-9.3,1.2,-8.5,0.1,8.05,8.62,mat='trim',off=0.18)  # cornice/frieze
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((1.2,-8.5),(-9.3,-8.5)),t,0.42,8.12,8.55,'disc')  # stone-flower frieze discs
    for u in (-6.95,-1.15): s.box(u-0.3,u+0.3,-8.95,-8.45,8.6,9.35,mat='trim')  # scroll brackets at parapet shoulders
    s.band(-9.3,1.2,-8.5,0.1,0,3.65,mat='trim',off=0.06)  # ceramic-tile first floor
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 12.0m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
