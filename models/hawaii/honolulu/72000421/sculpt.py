#!/usr/bin/env python3
"""Royal Brewery (72000421). Evidence: Four-story steel-frame brewery (1899-1900, Honolulu Brewing and Malting Co.), concrete-encased frame, decorative brick facade fronting 105 ft on Queen St, three-story brick arches, corbels, intricate masonry, grand proportion. Photo viewed: brick facade with central gabled tower bay and tall arched window, flanking tall arched bays, stepped parapet, regular side windows (B/W, single exterior view).
Match: ASSUMPTIVE flagged: top candidate 83bafe8b Kakaako Fire Station (score 34.3, 5.7 m, 498.9 m2, h8) REJECTED wrong-name/wrong building; 34e77446 Honolulu Fire Dept HQ and 3be52ec7 Honuakaha also rejected wrong-name. Chosen e7b4f984 unnamed, 23.2 m from point (<=25 m), area 655 m2, long face 31.4 m = 105 ft nomination Queen St frontage, depth ~26 m; size/frontage convergence is the defensible link. Overture height 8 m contradicts four-story photo, ignored.
Local frame u at 122 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "72000421"; NAME = "Royal Brewery"
GERS = "e7b4f984-967f-4679-a9df-7c8c5722f57a"
FOOTPRINTS=[
 {'gersId': 'e7b4f984-967f-4679-a9df-7c8c5722f57a', 'version': 1, 'outline': [[-157.8583042, 21.3029937], [-157.8584383, 21.3031904], [-157.8586971, 21.3030418], [-157.8586123, 21.302944], [-157.8585766, 21.3029312], [-157.8585449, 21.3029268], [-157.8583042, 21.3029937]]},
]
ANG = 122; EAVE = 17.0; TOTAL = 21.6
WALL = [0.58, 0.3, 0.22, 1]; ROOF = [0.35, 0.33, 0.32, 1]
ACCENT = [0.16, 0.15, 0.14, 1]; TEXTURE = "brick"
ANCHOR = (-157.85852889999998, 21.303004650000002)
WKB = "010300000001000000070000009fa05e3a77bb63c0df64c0fe904d35404804995378bb63c00e76d4e29d4d3540713557727abb63c02b52bc25944d3540308e80c079bb63c0f984ecbc8d4d35408c43a27579bb63c023f02ce68c4d3540b974273379bb63c0fa145b9c8c4d35409fa05e3a77bb63c0df64c0fe904d3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def _arch_outline(w, h0, h1):
    r = w / 2; spring = h1 - r
    o = [(-.5, h0), (.5, h0), (.5, spring)]
    for i in range(1, 9):
        a = math.pi * i / 8
        o.append((0.5 * math.cos(a), spring + r * math.sin(a)))
    o.append((-.5, spring))
    return o

def arch_bay(s, seg, t, w, h0, h1, floors=()):
    # Masonry arch bay (photo): thin pale voussoir ring, brick ring,
    # dark glazing, brick mullions + floor divisions inside the arch
    # (no warped black void, no wide pale trim).
    a, b = s.T(*seg[0]), s.T(*seg[1])
    s.B.poly(a, b, t, w + 0.55, _arch_outline(w + 0.55, h0 - 0.08, h1 + 0.28), "trim", 0.045)
    s.B.poly(a, b, t, w + 0.28, _arch_outline(w + 0.28, h0 - 0.04, h1 + 0.14), "wall", 0.06)
    s.B.poly(a, b, t, w, _arch_outline(w, h0, h1), "accent", 0.075)
    L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    for du in (-w / 4, 0.0, w / 4):
        s.B.poly(a, b, t + du / L, 0.14,
                 [(-.5, h0), (.5, h0), (.5, h1 - w * 0.32), (-.5, h1 - w * 0.32)],
                 "wall", 0.09)
    for h in floors:
        s.B.poly(a, b, t, w, [(-.5, h - 0.11), (.5, h - 0.11),
                              (.5, h + 0.11), (-.5, h + 0.11)], "wall", 0.09)
    s.B.poly(a, b, t, w + 0.4, [(-.5, h0 - 0.18), (.5, h0 - 0.18),
                                (.5, h0 - 0.02), (-.5, h0 - 0.02)], "wall", 0.09)

def rect_bay(s, seg, t, w, h0, h1):
    a, b = s.T(*seg[0]), s.T(*seg[1])
    s.B.poly(a, b, t, w + 0.3, [(-.5, h0 - .08), (.5, h0 - .08),
                                (.5, h1 + .08), (-.5, h1 + .08)], "wall", 0.05)
    s.B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)],
             "accent", 0.07)
    s.B.poly(a, b, t, 0.09, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)],
             "wall", 0.085)
    s.B.poly(a, b, t, w, [(-.5, (h0 + h1) / 2 - .05), (.5, (h0 + h1) / 2 - .05),
                          (.5, (h0 + h1) / 2 + .05), (-.5, (h0 + h1) / 2 + .05)],
             "wall", 0.085)

def massing(s):
    # Stage 5: central tower bay projects 1.3 m from the Queen St face
    # (u=12.7) with a stepped parapet to photo proportions. Footprint
    # identity/orientation remain assumptive (flagged, not rematched).
    s.walls(-13.4, 12.7, -19.1, 12.6, 0, EAVE)
    s.box(-12.9, 12.2, -18.6, 12.1, EAVE - 0.1, EAVE + 0.15, "roof")  # inset cap, parapet stands proud
    s.box(10.2, 14.0, -7.0, 2.0, 0, 19.4, "wall")       # central tower bay
    s.roof_gable(10.2, 14.0, -7.0, 2.0, 19.4, TOTAL, axis="u", over=0.35)
    # Stepped front parapet: high beside tower, lower at the ends.
    s.box(12.35, 13.0, -12.5, -7.0, EAVE, 18.1, "wall")
    s.box(12.35, 13.0, 2.0, 7.5, EAVE, 18.1, "wall")
    s.box(12.35, 13.0, -19.1, -12.5, EAVE, 17.6, "wall")
    s.box(12.35, 13.0, 7.5, 12.6, EAVE, 17.6, "wall")
    for v in (-18.6, -12.5, -7.0, 2.0, 7.5, 12.1):     # parapet piers
        s.box(12.25, 13.15, v - 0.45, v + 0.45, EAVE, 18.45, "wall")
        s.box(12.2, 13.2, v - 0.55, v + 0.55, 18.45, 18.65, "trim")
    s.box(-8, 3, -13, 1, EAVE, 18.6, "wall")           # roof monitor/bulkhead
    s.roof_gable(-8, 3, -13, 1, 18.6, 19.9, axis="v", over=0.3)

def openings(s):
    front = ((12.7, -19.1), (12.7, 12.6))
    def ft(v):
        return (v + 19.1) / 31.7
    # Three-story brick arches flanking the tower, with floor structure.
    for v in (-12.5, 7.5):
        arch_bay(s, front, ft(v), 2.45, 3.2, 14.6, floors=(6.9, 10.6))
    for v in (-17.2, 11.3):                            # outer smaller arches
        arch_bay(s, front, ft(v), 1.45, 5.0, 12.8, floors=(8.8,))
    # Tower: tall central arch + paired small windows in the gable.
    tower = ((14.0, -7.0), (14.0, 2.0))
    arch_bay(s, tower, 0.5, 2.25, 3.4, 15.6, floors=(7.4, 11.2))
    for t in (0.36, 0.5, 0.64):
        rect_bay(s, tower, t, 0.62, 17.35, 18.6)
    # Top-floor small paired windows under the parapet (regular rhythm).
    for v in (-16.5, -12.5, -9.5, 4.5, 7.5, 10.5):
        rect_bay(s, front, ft(v), 1.05, 15.15, 16.35)
    # Ground floor: entrance in tower, regular windows either side.
    s.win(tower, 0.5, 2.4, 0, 3.1, "door")
    for v in (-16.5, -12.5, -9.0, 4.5, 7.5, 10.8):
        rect_bay(s, front, ft(v), 1.35, 0.9, 2.9)
    # Regular industrial side windows, four floors (photo side wall).
    for seg, n in ((((12.7, 12.6), (-13.4, 12.6)), 5),
                   (((-13.4, -19.1), (12.7, -19.1)), 5)):
        for i in range(n):
            t = (i + 0.5) / n
            for f in range(4):
                if f == 3:
                    arch_bay(s, seg, t, 1.35, 13.9, 16.15)
                else:
                    rect_bay(s, seg, t, 1.35, 1.7 + f * 4.0, 4.15 + f * 4.0)

def materials(s):
    # Brick string courses (wall mat, not pale trim bands), one thin
    # stone course, corbel table under the front cornice, legend band
    # on the tower below the gable (lettering illegible in photo;
    # modelled as a recessed band with a central emblem disc).
    s.band(-13.4, 12.7, -19.1, 12.6, 16.35, 17.0, mat="wall", off=0.14)
    s.band(-13.4, 12.7, -19.1, 12.6, 3.05, 3.35, mat="wall", off=0.1)
    s.band(-13.4, 12.7, -19.1, 12.6, 0, 0.85, mat="accent", off=0.07)
    v = -18.3
    while v <= 12.0:                                   # corbel table
        if not (-7.6 < v < 2.6):
            s.box(12.55, 13.12, v - 0.22, v + 0.22, 15.78, 16.32, "wall")
        v += 1.55
    for v in (-6.2, -4.7, -3.2, -1.7, -0.2, 1.3):      # tower corbels
        s.box(13.85, 14.32, v - 0.2, v + 0.2, 18.88, 19.38, "wall")
    # Legend band + emblem on tower face.
    s.box(13.98, 14.14, -6.3, 1.3, 16.35, 17.02, "accent")
    s.win(((14.16, -7.0), (14.16, 2.0)), 0.5, 0.62, 16.38, 17.0, "disc", mat="trim")
    s.steps(((14.0, -7.0), (14.0, 2.0)), 0.5, w=3.6, top=0.5, n=3)

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 17.0 m / total 21.6 m (tower gable); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
