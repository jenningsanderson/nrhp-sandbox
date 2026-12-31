#!/usr/bin/env python3
"""Kakaako Pumping Station (78001022). Evidence: 1900 Industrial Romanesque cut-bluestone pumping station: single-story with central large two-story rectilinear element, large arched bluestone window, curved gable parapet with 1900 date, small octagonal projection with octagonal hip roof right, lower hip-roof element with large arched door left, triple arched windows, rear tower approx 80 ft tapering with scalloped parapet cap, green tile gable/hip roofs. Photos viewed (front looking SW with tower, stone detail/arch, side elevation).
Local frame u at -41 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF = "78001022"; NAME = 'Kakaako Pumping Station'
GERS = "75c6512d-626b-48ca-b2ae-f1dc1f452750"
FOOTPRINTS=[
 {'gersId': '75c6512d-626b-48ca-b2ae-f1dc1f452750', 'version': 1, 'outline': [[-157.8624181, 21.2997341], [-157.8625666, 21.2996191], [-157.8624935, 21.2995371], [-157.8623249, 21.2996676], [-157.8619168, 21.2992101], [-157.861817, 21.2992874], [-157.8622276, 21.2997478], [-157.8622563, 21.2997256], [-157.8623028, 21.2997777], [-157.8623941, 21.2997071], [-157.8624181, 21.2997341]]},
]
ANG = -41; EAVE = 8.5; TOTAL = 25.2
WALL = [0.27, 0.29, 0.32, 1]; ROOF = [0.3, 0.42, 0.34, 1]
ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "stone"
ANCHOR = (-157.86227177, 21.29960136)
WKB = "0103000000010000000b00000050dfd7ed98bb63c0f9febc5fbb4c3540e73345259abb63c0c8c15bd6b34c354067f0f78b99bb63c04d70a076ae4c3540d980632a98bb63c0baab0d04b74c3540ef7b8ad294bb63c005227a08994c354061c43e0194bb63c0d91a5b199e4c3540adf6555e97bb63c0460c9645bc4c3540a428869a97bb63c023c621d1ba4c3540faa70afc97bb63c0f291393bbe4c35406df882bb98bb63c006e1c09ab94c354050dfd7ed98bb63c0f9febc5fbb4c3540"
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
    # Stage 5 fix: dark bluestone throughout, curved-gable parapet + 1900
    # panel over a large central arch, octagon to the right clear of the
    # centre, triple arches at both ends, continuously tapering tower with
    # scalloped cap and gable link, dentil cornice, bullet abutments.
    s.walls(-9,7,-8,8,0,8.5); s.roof_gable(-9,7,-8,8,8.5,11.4,axis="v",over=0.6)
    s.walls(-22,-9,-7,7,0,5.6); s.roof_hip(-22,-9,-7,7,5.6,8.0,6,over=0.6)  # lower left element
    s.cyl(11.5,-1,3.4,0,6.2,"wall",8); s.cone(11.5,-1,3.9,6.2,8.6,"roof",8)  # octagon, right side
    # tapering tower: continuous stacked tiers, plastered (trim) upper
    tiers=[(-4.2,2.2,8.6,15.6,0,9,"wall"),(-3.7,1.7,9.1,15.1,9,15,"wall"),
           (-3.2,1.2,9.6,14.6,15,20,"trim"),(-2.8,0.8,10.0,14.2,20,23.4,"trim")]
    for u0,u1,v0,v1,h0,h1,mat in tiers: s.box(u0,u1,v0,v1,h0,h1,mat)
    s.cone(-1,12.1,3.6,23.4,25.2,"accent",8)  # scalloped cap (octagonal cone)
    s.roof_gable(-5,3,7.5,12,8.2,10.4,axis="v",over=0.4)  # gable link centre->tower
    front=((-9,-8),(7,-8)); left=((-22,-7),(-9,-7)); side=((7,-8),(7,8))
    s.win(front,0.5,5.2,1.0,7.9,"arch")  # large central bluestone window
    s.win(left,0.5,3.8,0,5.0,"arch")  # large arched door, lower element
    for t in (0.14,0.86):
        s.win(front,t,1.6,1.4,4.8,"arch"); s.win(front,t,1.4,5.6,7.8,"arch")
    for t in (0.25,0.5,0.75):  # triple arches at both ends
        s.win(((-22,7),(-22,-7)),t,1.35,1.6,4.6,"arch")
        s.win(((14.6,2.2),(14.6,-4.2)),t,1.1,1.6,4.6,"arch")
        s.win(side,t,1.4,1.4,4.8,"arch")
    s.win(((-4,8.6),(2,8.6)),0.5,1.5,13.5,16.5,"arch")  # tower opening
    # curved gable parapet: stepped arc over central arch + 1900 panel
    for i,(hw,hh) in enumerate(((4.6,9.3),(3.6,10.0),(2.4,10.6),(1.2,11.1))):
        s.box(-1-hw,-1+hw,-8.55,-7.95,8.5,hh,"wall")
    s.box(-2.3,0.3,-8.75,-8.35,9.0,10.2,"trim")  # 1900 date panel
    for u in range(-8,7): s.box(u,u+0.45,-8.35,-8.05,7.95,8.35,"trim")  # dentils
    for u in (-9.3,7.3): s.cyl(u,-8.2,0.55,0,7.6,"wall",10)  # bullet abutments
    s.band(-9,7,-8,8,7.9,8.5,"trim",0.12); s.band(-22,-9,-7,7,5.05,5.6,"trim",0.10)
    s.band(-9,7,-8,8,0,1.1,"accent",0.09); s.band(-22,-9,-7,7,0,1.0,"accent",0.09)
    for u in (-8,6): s.box(u,u+0.7,-8.3,-7.85,0,8.5,"trim")  # scroll-capital pilasters (edges)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 8.5 m / total 24.4 m; see README.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
