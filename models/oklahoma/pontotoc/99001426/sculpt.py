#!/usr/bin/env python3
"""Sugg Clinic (99001426), 100 E. 13th St., Ada.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). 1947 three-story Art Moderne clinic, rectangular, flat roof/parapet with dark-green coping, light-green glazed terra-cotta walls, dark-green belt courses/sills/lintels/base, symmetrical stepped south facade with massive central bay, glass-block entry surround/sidelights/transom, tall glass-block + 12/12 windows, curved corners/corner windows, rooftop brick penthouse, signage lettering not modelled. Photos 1-2 viewed (south, NE).
MATCH: Chosen 191d2d3e score64.4 dist0.6m area465.8m2 name-sim1.00 'Sugg Clinic', margin 46.0; 22.3x21.1m rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -11.2..11.1m at 0deg, v -10.5..10.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001426"; NAME="Sugg Clinic"; GERS="191d2d3e-83c3-4360-91f1-edccbf5e8b7d"
ANG=0; EAVE=11.4; TOTAL=12.6; U0=-11.2; U1=11.1; V0=-10.5; V1=10.6
WALL=[0.62, 0.72, 0.62, 1]; ROOF=[0.3, 0.42, 0.36, 1]; ACCENT=[0.16, 0.34, 0.28, 1]; TEXTURE="terra-cotta"
ANCHOR=(-96.67835313,34.77256153)
FOOTPRINTS=[
 {'gersId': '191d2d3e-83c3-4360-91f1-edccbf5e8b7d', 'version': 1, 'outline': [[-96.6782321, 34.7724663], [-96.6782319, 34.7726563], [-96.6784753, 34.772657], [-96.6784732, 34.7724665], [-96.6782321, 34.7724663]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003c269c27682b58c08de1fb2ce0624140a766c526682b58c031c6d166e66241403429aa236c2b58c04303b16ce6624140994ddb1a6c2b58c0b760a92ee06241403c269c27682b58c08de1fb2ce0624140",-96.67835313,34.77256153)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,TOTAL-0.4,mat='wall'); s.band(U0,U1,V0,V1,TOTAL-0.4,TOTAL,mat='accent',off=0.1)
    s.walls(-3.2,3.2,V0-0.7,V0+2,0,12.2)
    # Stage 2: openings/features
    F=((U0,V0),(U1,V0))
    s.win(((-3.2,V0-0.7),(3.2,V0-0.7)),0.5,2.0,0.2,3.6,'door')
    for h0 in (1.0,4.8,8.6):
        for t in (0.08,0.24,0.76,0.92): s.win(F,t,2.4,h0,h0+2.4)
        for t in (0.38,0.62): s.win(F,t,1.1,h0,h0+2.2)
    for seg in (((U0,V1),(U0,V0)),((U1,V0),(U1,V1))):
        for h0 in (1.0,4.8,8.6):
            for t in (0.18,0.5,0.82): s.win(seg,t,2.0,h0,h0+2.4)
    # Stage 3: materials/refinement
    for h in (0.55,3.85,7.65,11.0): s.band(U0,U1,V0,V1,h,h+0.35,mat='accent',off=0.08)
    s.walls(-3,3,-2,4,TOTAL,14.6); s.box(-3.3,3.3,-2.3,4.3,14.6,14.9,mat='roof'); s.win(((-3,-2),(3,-2)),0.5,1.4,12.8,14.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4m/total 12.6m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
