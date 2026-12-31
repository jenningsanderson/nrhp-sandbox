#!/usr/bin/env python3
"""Barry, Mr. & Mrs. David Jr., House (100000481). Evidence: Two 1-story Japanese-influenced pavilions, staggered ganko: Lower 26x32ft over carport (living/kitchen/lanai), Upper 22x34ft bedrooms with south engawa, irimoya double-pitched gable/hip roofs, wide 4ft eaves, grey-redwood vertical siding, shoji sliding panels, vaulted ceiling ~15ft. Photos 1-8 viewed.
Local frame u at -45 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = '100000481'; NAME = 'Barry, Mr. & Mrs. David Jr., House'
GERS = '34b3126c-8802-4b7a-bb18-35aa07ce7f1b'
FOOTPRINTS=[
 {'gersId': '34b3126c-8802-4b7a-bb18-35aa07ce7f1b', 'version': 1, 'outline': [[-157.8026607, 21.2568946], [-157.8027648, 21.2567994], [-157.8026786, 21.2567176], [-157.8025746, 21.2568127], [-157.8026607, 21.2568946]]},
 {'gersId': 'ec0cc67f-076e-4938-9c40-fb88cf07e5fe', 'version': 1, 'outline': [[-157.8028493, 21.2568617], [-157.8027254, 21.2568997], [-157.8027551, 21.2569836], [-157.802879, 21.2569456], [-157.8028493, 21.2568617]]},
]
ANG = -45; EAVE = 5.4; TOTAL = 7.9
WALL = [0.34, 0.28, 0.23, 1]; ROOF = [0.58, 0.54, 0.47, 1]  # dark redwood, pale shakes
ACCENT = [0.17, 0.14, 0.11, 1]; TEXTURE = 'redwood'
ANCHOR = (-157.80266788, 21.256823779999998)
WKB = '010300000001000000050000001a097e65afb963c0dd8431d8c3413540294cce3fb0b963c0e6a1009bbd4135405f06088bafb963c0c04ea03eb84135403673edb0aeb963c08db2237abe4135401a097e65afb963c0dd8431d8c3413540'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)



def _pu(s, u, v, w, h0, h1, mat="accent", mv=0, mh=0, bar="trim"):
    """Flat panel on a v=const face (box, so no fan-triangulation X read)."""
    s.box(u - w / 2, u + w / 2, v - 0.07, v + 0.07, h0, h1, mat)
    for i in range(1, mv + 1):
        x = u - w / 2 + w * i / (mv + 1)
        s.box(x - 0.035, x + 0.035, v - 0.1, v + 0.1, h0, h1, bar)
    for j in range(1, mh + 1):
        z = h0 + (h1 - h0) * j / (mh + 1)
        s.box(u - w / 2, u + w / 2, v - 0.1, v + 0.1, z - 0.035, z + 0.035, bar)


def _pv(s, u, v, w, h0, h1, mat="accent", mv=0, mh=0, bar="trim"):
    """Flat panel on a u=const face."""
    s.box(u - 0.07, u + 0.07, v - w / 2, v + w / 2, h0, h1, mat)
    for i in range(1, mv + 1):
        y = v - w / 2 + w * i / (mv + 1)
        s.box(u - 0.1, u + 0.1, y - 0.035, y + 0.035, h0, h1, bar)
    for j in range(1, mh + 1):
        z = h0 + (h1 - h0) * j / (mh + 1)
        s.box(u - 0.1, u + 0.1, v - w / 2, v + w / 2, z - 0.035, z + 0.035, bar)


def build():
    s = UVSculptor(PTS, T, _th)

    def irimoya(u0, u1, v0, v1, eave, hip_top, ridge_top):
        """Irimoya roof: hipped lower part on all four sides, gabled upper
        part with lattice-screen gable ends and a shake ridge cap.
        Eaves overhang ~4 ft (1.22 m) with a pale exposed underside slab."""
        s.box(u0 - 1.04, u1 + 1.04, v0 - 1.04, v1 + 1.04, eave - 0.22, eave, "roof")
        s.roof_hip(u0, u1, v0, v1, eave, hip_top, inset=(v1 - v0) / 2 + 0.6, over=1.22)
        gu0, gu1 = u0 + (u1 - u0) * 0.22, u1 - (u1 - u0) * 0.22
        gv0, gv1 = v0 + (v1 - v0) * 0.3, v1 - (v1 - v0) * 0.3
        s.roof_gable(gu0, gu1, gv0, gv1, hip_top - 0.35, ridge_top,
                     axis="u", over=0.55, gable="accent")
        vm = (gv0 + gv1) / 2
        for gu in (gu0, gu1):  # wooden screen lattice on the gable ends
            for k in range(-2, 3):
                gv = vm + k * (gv1 - gv0) / 6
                hh = ridge_top - abs(k) * (ridge_top - hip_top + 0.35) / 3.2
                s.box(gu - 0.05, gu + 0.05, gv - 0.045, gv + 0.045,
                      hip_top - 0.3, hh, "trim")
        s.box(gu0 - 0.6, gu1 + 0.6, vm - 0.16, vm + 0.16,
              ridge_top - 0.05, ridge_top + 0.14, "accent")  # ridge cap

    def shoji_u(u, v, w, h0, h1):
        """Shoji panel: pale paper, dark wood grid (regular, evidenced)."""
        _pu(s, u, v, w, h0, h1, mat="trim", mv=max(1, int(w / 0.55)),
            mh=max(1, int((h1 - h0) / 0.6)), bar="accent")

    def shoji_v(u, v, w, h0, h1):
        _pv(s, u, v, w, h0, h1, mat="trim", mv=max(1, int(w / 0.55)),
            mh=max(1, int((h1 - h0) / 0.6)), bar="accent")

    # Lower Pavilion 26 x 32 ft over the carport; Upper 22 x 34 ft,
    # staggered ganko, both dark vertical redwood under pale shake roofs
    s.walls(-3.6, 6.2, -5.4, 2.4, 2.6, 5.4, mat="accent")  # dark redwood siding
    irimoya(-3.6, 6.2, -5.4, 2.4, 5.4, 6.95, 7.8)
    s.walls(-22.7, -12.3, -5.3, 1.3, 0.8, 3.6, mat="accent")
    irimoya(-22.7, -12.3, -5.3, 1.3, 3.6, 5.05, 5.9)

    # Lower south (makai) lanai: three full-height stacking redwood panels
    # with staggered picture windows; breakfast-room sliding window east
    for k, u in enumerate((-2.2, 0.6, 3.4)):
        _pu(s, u, -5.4, 2.6, 2.75, 5.25, mat="accent", mv=1, bar="trim")
        _pu(s, u + (0.45 if k % 2 else -0.45), -5.48, 1.15,
            3.5 + 0.35 * k, 4.45 + 0.35 * k, mat="trim", mv=1, bar="accent")
    _pu(s, 5.35, -5.4, 1.5, 3.4, 4.9, mv=1, mh=1)  # horizontal slider
    # Lower north: shoji to the engawa corridor, screen doors outside it
    for u in (-2.4, -0.2, 2.0, 4.2):
        shoji_u(u, 2.4, 2.0, 2.8, 5.2)
    shoji_v(-3.6, -1.5, 4.6, 2.8, 5.2)   # west folding panels
    _pv(s, 6.2, -1.5, 2.2, 3.6, 5.0, mv=2, mh=2)  # east jalousies

    # Upper south: nine full-height shoji doors (three per bedroom)
    # opening continuously onto the engawa; north louvered windows high
    for k in range(9):
        shoji_u(-21.9 + k * 1.12, -5.3, 1.05, 0.95, 3.45)
    for u in (-20.5, -17.5, -14.5):
        _pu(s, u, 1.3, 1.8, 2.5, 3.4, mh=3)
    _pv(s, -22.7, -2.0, 1.8, 2.5, 3.4, mh=3)
    _pv(s, -12.3, -2.0, 1.8, 2.5, 3.4, mh=3)

    # Upper engawa: cantilevered deck on posts, railing at east end only
    s.box(-22.7, -12.3, -6.7, -5.3, 0.62, 0.82, "accent")
    for u in (-22.2, -19.5, -16.8, -14.1, -12.8):
        s.column(u, -6.45, 0, 0.62, r=0.09, mat="accent")
    s.rail(((-14.6, -6.7), (-12.3, -6.7)), 0.82, 1.65, 5)
    s.rail(((-12.3, -6.7), (-12.3, -5.3)), 0.82, 1.65, 3)

    # Carport under Lower: open bay, pipe columns, CMU back wall north,
    # basalt retaining wall west with 4x4 posts and true X-bracing
    for u in (-3.2, 1.3, 5.8):
        s.column(u, -5.0, 0, 2.6, r=0.08, mat="accent")
    s.box(-3.6, 6.2, 1.9, 2.4, 0, 2.6, "wall")       # CMU retaining/back wall
    s.box(-3.95, -3.45, -5.4, 2.4, 0, 2.35, "accent")  # basalt rock wall
    for v in (-4.9, -1.5, 1.9):
        s.box(-3.55, -3.3, v - 0.11, v + 0.11, 0, 2.6, "accent")

    def x_brace(u, v0, v1, z0, z1):
        for (a, b) in (((v0, z0), (v1, z1)), ((v0, z1), (v1, z0))):
            (va, za), (vb, zb) = a, b
            dv, dz = vb - va, zb - za; L = math.hypot(dv, dz)
            nv, nz = -dz / L * 0.07, dv / L * 0.07
            s.B.g.quad("accent", P(s.T(u, va + nv), za + nz), P(s.T(u, vb + nv), zb + nz),
                       P(s.T(u, vb - nv), zb - nz), P(s.T(u, va - nv), za - nz), u=1, v=1)

    x_brace(-3.28, -4.9, -1.5, 0.25, 2.35)
    x_brace(-3.28, -1.5, 1.9, 0.25, 2.35)
    # Wood stair up the east side of the carport, slat screen beside it
    for k in range(8):
        s.box(6.45, 7.55, -4.6 + k * 0.62, -3.95 + k * 0.62,
              0, 0.33 * (k + 1), "accent")
    for k in range(9):
        s.box(7.6, 7.72, -4.7 + k * 0.62, -4.58 + k * 0.62, 0, 2.9, "accent")

    # Munamon gate between the pavilions (courtyard edge, approximate):
    # two posts under a small gabled cap
    for v in (-3.4, -1.2):
        s.box(-8.35, -8.05, v - 0.14, v + 0.14, 0, 2.7, "accent")
    s.roof_gable(-8.75, -7.65, -3.85, -0.75, 2.7, 3.45, axis="v", over=0.18)

    # Vertical-slat foundation screens
    s.band(-3.6, 6.2, -5.4, 2.4, 2.35, 2.65, mat="accent", off=0.08)
    s.band(-22.7, -12.3, -5.3, 1.3, 0.5, 0.85, mat="accent", off=0.08)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 5.4 m / total 7.9 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
