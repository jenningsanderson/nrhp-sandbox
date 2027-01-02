#!/usr/bin/env python3
"""Albemarle Graded School-Central Elementary School (14000991), 219 E. North St., Albemarle.
Evidence: Complex of four connected brick sections: 1900 school rebuilt 1921 as flat-roofed Classical Revival (eight window bays east/west, 9/9 upper, 6/6 lower, modillion cornice, terra-cotta coping), 1921 north classroom expansion, 1952 cafeteria/classroom addition, 1965 one-story flat-roofed classroom/auditorium addition south with window bands, west entrance portico/canopy and tall square smokestack. NPS Text PDF digitized and Section 7 read; Photos PDF not digitized, no photo viewed. Massing simplified to three footprint blocks.
MATCH: Score 105.1 point-in-footprint, name-sim 0.60 'Albemarle Central School Apartments for Seniors', 4201.8m2 merged complex footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="14000991"; NAME='Albemarle Graded School-Central Elementary School'; GERS="01fcbf25-f34a-47fd-a1b5-85d8810af7da"
ANG=0; EAVE=7.4; TOTAL=11.5
WALL=[0.56, 0.33, 0.26, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-80.19581531,35.35281484)
FOOTPRINTS=[
 {'gersId': '01fcbf25-f34a-47fd-a1b5-85d8810af7da', 'version': 1, 'outline': [[-80.1960654, 35.3526657], [-80.1960669, 35.3524243], [-80.1955044, 35.3524008], [-80.1954932, 35.3526834], [-80.1957952, 35.3526946], [-80.1957789, 35.3529199], [-80.195586, 35.3529155], [-80.1955632, 35.3534061], [-80.1960072, 35.3534082], [-80.1960315, 35.3528005], [-80.1959421, 35.3527944], [-80.1959497, 35.3526647], [-80.1960654, 35.3526657]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000002338e4558c0c54c0e2f54f2624ad414000d52e5c8c0c54c069684d3d1cad4140580ee324830c54c0c88a2b781bad4140c925e9f5820c54c0c96bcaba24ad4140af2d97e8870c54c0e73cbe1825ad4140cc2f39a4870c54c0c64db27a2cad41408d63247b840c54c03160c9552cad41404513831b840c54c07cda3c693cad4140f471c8618b0c54c0b191da7a3cad4140185fb4c78b0c54c098c1189128ad414036dabb508a0c54c0211bed5d28ad41404e4a9c708a0c54c0117aec1d24ad41402338e4558c0c54c0e2f54f2624ad4140",-80.19581531,35.35281484)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Four connected sections at distinct heights/setbacks (Section 7), not
    # three uniform blocks. v increases north; 1965 addition is south.
    # 1900/1921 main block, flat roof, modillion cornice, terra-cotta coping.
    s.walls(-18,22,-1,30,0,7.4); s.box(-18,22,-1,30,7.4,7.75,mat='roof')
    # 1921 north classroom expansion, slightly lower and narrower.
    s.walls(-16,20,30,44,0,7.0); s.box(-16,20,30,44,7.0,7.35,mat='roof')
    # 1952 cafeteria/classroom wing, deeper west setback, lower again.
    s.walls(-14,18,44,65,0,6.7); s.box(-14,18,44,65,6.7,7.05,mat='roof')
    # One-story hyphen south of the 1921 block toward the 1965 foyer.
    s.walls(-20,2,-16,-1,0,4.2); s.box(-20,2,-16,-1,4.2,4.5,mat='roof')
    # 1965 one-story classroom wing (south) + foyer strip (west).
    s.walls(-23,29,-46,-29,0,4.2); s.box(-23,29,-46,-29,4.2,4.5,mat='roof')
    s.walls(-23,-18,-29,-16,0,4.2); s.box(-23,-18,-29,-16,4.2,4.5,mat='roof')
    # 1965 auditorium: flat roof rises above foyer/classroom wing, blind walls.
    s.walls(-18,29,-29,-16,0,5.7); s.box(-18,29,-29,-16,5.7,6.0,mat='roof')
    # Openings: 1900/1921 eight bays east AND west, both floors (9/9 up, 6/6 lo).
    # West entrance was infilled in 1921, so no west door on the historic block.
    for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):
        s.win(((-18,-1),(-18,30)),t,1.3,1.1,3.3,'rect'); s.win(((-18,-1),(-18,30)),t,1.3,4.4,6.9,'rect')
        s.win(((22,-1),(22,30)),t,1.3,1.1,3.3,'rect'); s.win(((22,-1),(22,30)),t,1.3,4.4,6.9,'rect')
    # 1921 north expansion: four bays each side, both floors.
    for t in (0.15,0.38,0.62,0.85):
        s.win(((-16,30),(-16,44)),t,1.25,1.1,3.3,'rect'); s.win(((-16,30),(-16,44)),t,1.25,4.4,6.7,'rect')
        s.win(((20,30),(20,44)),t,1.25,1.1,3.3,'rect'); s.win(((20,30),(20,44)),t,1.25,4.4,6.7,'rect')
    # 1952 wing: tall grouped steel windows west/east, east + north entrances.
    for t in (0.15,0.32,0.5,0.68,0.85):
        s.win(((-14,44),(-14,65)),t,1.6,1.1,3.3,'rect'); s.win(((-14,44),(-14,65)),t,1.6,4.2,6.4,'rect')
    for t in (0.12,0.3,0.48,0.66):
        s.win(((18,44),(18,65)),t,1.6,1.1,3.3,'rect'); s.win(((18,44),(18,65)),t,1.6,4.2,6.4,'rect')
    s.win(((18,44),(18,65)),0.9,1.6,0.2,3.3,'door')  # 1952 east entrance
    s.win(((-14,65),(18,65)),0.18,1.6,0.2,3.3,'door')  # 1952 north entrance
    for t in (0.5,0.8):
        s.win(((-14,65),(18,65)),t,1.4,1.1,3.3,'rect'); s.win(((-14,65),(18,65)),t,1.4,4.2,6.4,'rect')
    # Hyphen: two large six-part west windows, east double door (Section 7).
    for t in (0.3,0.7): s.win(((-20,-16),(-20,-1)),t,2.4,1.2,3.6,'rect')
    s.win(((2,-16),(2,-1)),0.5,1.8,0.2,3.4,'door')
    # 1965 window BANDS (grouped classroom glazing), not punched windows;
    # auditorium walls blind except its centre east door.
    for t in (0.25,0.72): s.win(((-23,-46),(-23,-29)),t,6.5,1.3,3.4,'rect')
    for t in (0.22,0.68): s.win(((-23,-46),(29,-46)),t,12.0,1.3,3.4,'rect')
    s.win(((29,-46),(29,-29)),0.5,8.0,1.3,3.4,'rect')
    s.win(((-23,-46),(29,-46)),0.93,1.8,0.2,3.4,'door')  # 1965 south entrance
    s.win(((29,-29),(29,-16)),0.5,1.8,0.2,3.4,'door')  # auditorium east door, blind wall
    # Primary entrance: foyer west double door + flanking glazing.
    s.win(((-23,-29),(-23,-16)),0.5,2.2,0.2,3.4,'door')
    for t in (0.16,0.84): s.win(((-23,-29),(-23,-16)),t,1.8,1.3,3.4,'rect')
    # Cornices/coping per section: modillion (1921), plain coping (1921N/1952),
    # metal-capped cornice (1965).
    s.band(-18,22,-1,30,7.05,7.45,mat='trim',off=0.1)
    s.band(-16,20,30,44,6.7,7.0,mat='trim',off=0.08); s.band(-14,18,44,65,6.4,6.7,mat='trim',off=0.08)
    s.band(-23,29,-46,-29,4.0,4.25,mat='trim',off=0.08); s.band(-18,29,-29,-16,5.45,5.72,mat='trim',off=0.08)
    # Entrance portico + long canopy west to the sidewalk, steps and railings.
    s.box(-26.5,-23,-24.5,-20.5,3.5,3.75,mat='trim')
    for v in (-24.0,-22.5,-21.0): s.column(-26.2,v,0,3.5,0.14)
    s.box(-34,-26.5,-23.4,-21.6,3.1,3.3,mat='trim')  # long flat canopy (three-tier simplified)
    for u in (-33.5,-30.0): s.column(u,-22.5,0,3.1,0.11)
    s.steps(((-26.5,-24.5),(-26.5,-20.5)),0.5,w=2.4,top=0.45,n=3)
    s.rail(((-26.5,-24.5),(-26.5,-23.2)),0.4,1.15,n=5); s.rail(((-26.5,-21.8),(-26.5,-20.5)),0.4,1.15,n=5)
    # Tall square brick smokestack at the auditorium NE corner (Section 7).
    # No interior chimney: none is documented for the 1921 flat-roof block.
    s.chimney(26.5,-18,5.7,11.5,1.6,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
