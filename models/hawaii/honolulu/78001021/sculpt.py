#!/usr/bin/env python3
"""Hawaii Theatre (78001021). Evidence: 1922 theatre 120 ft wide on Bethel x 133 ft on South Pauahi, reinforced-concrete frame, cement plaster/granite/terra-cotta scored masonry tinted grey, two low hipped roof sections with ridge monitors (auditorium + upstage), stage height 85 ft, auditorium 75 ft, Beaux Arts symmetry, paired Corinthian columns/pilasters, Roman-arched windows, Art Deco marquee, storefronts/box office at street. Photos viewed (front Bethel/north Pauahi aerial, front/partial south, arched window detail).
Local frame u at -24 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF = "78001021"; NAME = 'Hawaii Theatre'
GERS = "532f0191-293f-43c2-ab0a-956cc6869e06"
FOOTPRINTS=[
 {'gersId': '532f0191-293f-43c2-ab0a-956cc6869e06', 'version': 1, 'outline': [[-157.8614057, 21.3126145], [-157.8617518, 21.3124536], [-157.8617718, 21.3125338], [-157.8618409, 21.3126713], [-157.8618686, 21.3127795], [-157.861894, 21.3127839], [-157.8620356, 21.3127064], [-157.86175, 21.3122634], [-157.8613481, 21.3124897], [-157.8613413, 21.3125296], [-157.8614057, 21.3126145]]},
]
ANG = -24; EAVE = 15.5; TOTAL = 21.4
WALL = [0.7, 0.69, 0.66, 1]; ROOF = [0.5, 0.48, 0.44, 1]
ACCENT = [0.24, 0.2, 0.18, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.86170078, 21.31258257)
WKB = "0103000000010000000b000000d1c2afa290bb63c061c1fd80075035409dc8827893bb63c0798489f5fc4f3540af3374a293bb63c005e51137025035405efb5d3394bb63c0d7e5ef390b503540614e756d94bb63c0f75b3b5112503540ccd3b9a294bb63c020370d9b125035409cbfaecb95bb63c0f93fd1860d5035407f6abc7493bb63c0debc827ef04f354018ffe32990bb63c03cd63153ff4f35403646a11b90bb63c02f089bf001503540d1c2afa290bb63c061c1fd8007503540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    # Stage 5 fix: low near-flat parapeted roofs with small ridge monitors
    # (not steep twin hips), Pauahi side two regular rows of small windows,
    # paired Corinthian pilasters, deep marquee sign band, grey walls.
    s.walls(2,37,-29,11,0,15.5)
    s.box(2,37,-29,11,15.5,16.3,"wall")  # parapet
    s.roof_hip(4,35,-27,9,15.9,17.3,9,over=0.1)  # low auditorium hip behind parapet
    s.walls(2,15,-24,6,0,19.5); s.box(2,15,-24,6,19.5,20.2,"wall")
    s.roof_hip(3.5,13.5,-22.5,4.5,19.9,21.0,5,over=0.1)  # low stage hip
    s.box(18,30,-13,-7,16.9,18.1,"wall"); s.roof_hip(18,30,-13,-7,18.1,18.9,4,over=0.3)  # ridge monitor
    s.box(6,12,-16,-11,20.4,21.4,"wall")  # stage monitor
    front=((37,-29),(37,11)); north=((37,11),(2,11)); south=((2,-29),(37,-29))
    for t in (0.22,0.5,0.78): s.win(front,t,4.6,5.2,14.2,"arch")
    for t in (0.10,0.90): s.win(front,t,1.8,8.5,13.5)  # flanking windows beside arches
    for t in (0.14,0.38,0.62,0.88): s.win(front,t,3.4,0.4,4.4,"door")
    for i in range(10):  # Pauahi: two regular rows of smaller windows
        t=(i+0.5)/10
        s.win(north,t,1.5,5.8,9.2); s.win(north,t,1.5,10.4,13.8)
        s.win(south,t,1.5,5.8,9.2); s.win(south,t,1.5,10.4,13.8)
    for t in (0.15,0.4,0.65,0.9): s.win(north,t,1.9,0.3,4.2,"door")  # Pauahi exits
    s.box(37,41.2,-20,2,4.4,5.9,"accent")  # deep marquee sign band
    s.box(40.7,41.25,-20,2,5.9,7.6,"trim")  # vertical sign band face
    for v in range(-19,2,2): s.box(41.25,41.45,v,v+0.5,5.0,5.5,"trim")  # marquee bulbs row
    for v in (-26,-18,-9,0,8):  # paired Corinthian columns + capitals
        for dv in (-0.85,0.85):
            s.column(37.55,v+dv,4.8,14.6,0.34,"trim")
            s.box(37.2,37.9,v+dv-0.42,v+dv+0.42,14.6,15.2,"trim")
    s.band(2,37,-29,11,14.7,15.5,"trim",0.16)  # cornice
    s.band(2,37,-29,11,4.55,4.95,"trim",0.10)
    s.band(2,37,-29,11,0,1.0,"accent",0.09)
    for v in range(-27,12,6): s.box(36.8,37.3,v,v+0.7,0,15.5,"trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 15.5 m / total 25.9 m; see README.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
