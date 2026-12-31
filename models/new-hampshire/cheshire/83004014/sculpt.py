#!/usr/bin/env python3
"""Burpee Farm (83004014), Burpee Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Section 7 inventory form) + Photos PDF, cache-cheshire-4. 1793 1.5-story central-chimney Cape farmhouse, asymmetric facade (door off center), narrow openings, red painted clapboard, 2/2 sash (orig 9/6), one-story rear ell (c.1900, dormers added), barn foundations nearby (barn torn down c.1960, not modelled). Photo viewed: long eave facade, steep gable roof, central brick chimney, sparse windows, door right of center.
MATCH: assumptive identity_held: nearest footprint 16.8m, score 23.2, L-shaped ML outline (south main block + north ell) converges with Cape house + rear ell; next candidate 131m rejected by distance. GERS 2ee3d790-79f3-4a4a-a058-f2c6ea846daf v4, score 23.2, dist 16.8m, area 195.9m2, Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004014"; NAME="Burpee Farm"; GERS="2ee3d790-79f3-4a4a-a058-f2c6ea846daf"
ANG=0; EAVE=3.4; TOTAL=6.4
WALL=[0.55, 0.18, 0.14, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.42, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.07044066666667, 42.872350833333336)
FOOTPRINTS=[
 {'gersId': '2ee3d790-79f3-4a4a-a058-f2c6ea846daf', 'version': 4, 'outline': [[-72.070509, 42.872448], [-72.070516, 42.872248], [-72.070388, 42.872246], [-72.070384, 42.872358], [-72.070425, 42.872358], [-72.070422, 42.872447], [-72.070509, 42.872448]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b7442e38830452c0f5ba4560ac6f454010768a55830452c02e008dd2a56f4540f981ab3c810452c08d08c6c1a56f4540598ae42b810452c0b5334c6da96f454088f4dbd7810452c0b5334c6da96f4540cfba46cb810452c0253fe257ac6f4540b7442e38830452c0f5ba4560ac6f4540",-72.07044066666667,42.872350833333336)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: footprint L is too big for documented Cape+ell, so model at
    # Cape scale inside it (south-anchored): main 10.7 wide x 8.0 deep,
    # ell 4.6 wide x 7.0 long, 1 storey. Dormers moved to rear ell.
    s.walls(-5.35,5.35,-11.6,-3.6,0,3.4)  # main Cape
    s.roof_gable(-5.35,5.35,-11.6,-3.6,3.4,6.1,axis="u",over=0.35)
    s.walls(-3.9,0.7,-3.6,3.4,0,2.7)  # one-storey rear ell
    s.roof_gable(-3.9,0.7,-3.6,3.4,2.7,4.5,axis="v",over=0.3)
    F=((-5.35,-11.6),(5.35,-11.6)); E=((5.35,-11.6),(5.35,-3.6)); W=((-5.35,-3.6),(-5.35,-11.6))
    for t in (0.16,0.36,0.84): s.win(F,t,0.8,1.0,2.5)
    s.win(F,0.62,0.95,0.15,2.35,'door')  # asymmetric door
    for t in (0.3,0.65): s.win(E,t,0.8,1.0,2.5); s.win(W,t,0.8,1.0,2.5)
    # ell openings + later dormers on ell roof slopes (not main)
    s.win(((-3.9,3.4),(0.7,3.4)),0.5,0.8,1.0,2.3)
    for v in (-1.5,1.5):
        s.win(((0.7,-3.6),(0.7,3.4)),(v+3.6)/7.0,0.75,1.0,2.3)
        s.win(((-3.9,3.4),(-3.9,-3.6)),(3.4-v)/7.0,0.75,1.0,2.3)
    s.dormer(0.7,-0.6,'E',2.85,w=1.0,h=1.1,depth=1.3)
    s.dormer(-3.9,0.9,'W',2.85,w=1.0,h=1.1,depth=1.3)
    s.chimney(-0.4,-7.6,5.0,7.0,w=1.1,mat='accent')  # central brick chimney
    s.band(-5.35,5.35,-11.6,-3.6,0,0.45,mat='roof',off=0.05)  # stone foundation
    s.steps(F,0.62,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.4m from 1.5-story Cape form + photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
