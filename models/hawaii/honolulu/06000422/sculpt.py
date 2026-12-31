#!/usr/bin/env python3
"""Holt, Lemon Wond, House (06000422). Evidence: Two-story Fantasy Picturesque/Tudor house 43x34ft on lava-rock foundation, high-pitched lateral gable flaring at eaves, off-center portico with skewed gable + half-timbering, enclosed wrap lanai one side, 3 casements other side, shed dormers front/rear, clapboard walls, composition shingles. Photos viewed (front south, entry SW, sides).
Local frame u at -30 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = '06000422'; NAME = 'Holt, Lemon Wond, House'
GERS = '1cb19548-563a-49a9-bec5-d120e523d35c'
FOOTPRINTS=[
 {'gersId': '1cb19548-563a-49a9-bec5-d120e523d35c', 'version': 4, 'outline': [[-157.7924488, 21.2844661], [-157.7925006, 21.2843827], [-157.7922596, 21.2842527], [-157.7922078, 21.284336], [-157.7924488, 21.2844661]]},
]
ANG = -30; EAVE = 5.6; TOTAL = 8.6
WALL = [0.9, 0.88, 0.8, 1]; ROOF = [0.32, 0.3, 0.3, 1]
ACCENT = [0.35, 0.25, 0.18, 1]; TEXTURE = 'clapboard'
ANCHOR = (-157.79237312, 21.284380719999998)
WKB = '0103000000010000000500000024f895bd5bb963c0175234c5d2483540efe1372a5cb963c0550cfc4dcd48354025fecd305ab963c0b94cf2c8c44835405b142cc459b963c051137d3eca48354024f895bd5bb963c0175234c5d2483540'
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

    # Main body 43 x 34 ft; front (street) face is v=-6.3, entry off-centre
    s.walls(0, 13.1, -6.3, 4.1, 0, 5.6)

    def flared_gable():
        """High-pitched lateral gable, flaring at both eaves (Section 7):
        shallow flare segment at the eave, steep main slope to the ridge."""
        prof_s = [(-7.15, 5.25), (-6.5, 5.85), (-1.1, 8.6)]   # (v, z) south
        prof_n = [(4.95, 5.25), (4.3, 5.85), (-1.1, 8.6)]     # north
        for prof in (prof_s, prof_n):
            for (v0, z0), (v1, z1) in zip(prof, prof[1:]):
                for i in range(5):  # panelize along u for the renderer
                    a = -0.45 + i * 14.0 / 5; b = -0.45 + (i + 1) * 14.0 / 5
                    s.B.roof_quad("roof", (s.T(a, v0), z0), (s.T(b, v0), z0),
                                  (s.T(b, v1), z1), (s.T(a, v1), z1))
        for u in (0, 13.1):  # gable ends
            s.B.g.triangle("wall", P(s.T(u, -6.3), 5.6), P(s.T(u, 4.1), 5.6),
                           P(s.T(u, -1.1), 8.6))

    flared_gable()

    def casement_u(u, v, w=0.95, h0=1.5, h1=3.4):
        _pu(s, u, v, w, h0, h1, mv=1, mh=3)  # eight-pane casement grid

    def casement_v(u, v, w=0.95, h0=1.5, h1=3.4):
        _pv(s, u, v, w, h0, h1, mv=1, mh=3)

    def lanai_set_u(u, v):
        """Enclosed-lanai sliding set: three 12-pane sliders over a
        redwood panel below (Section 7)."""
        _pu(s, u, v, 2.3, 1.35, 3.45, mv=2, mh=3)
        s.box(u - 1.15, u + 1.15, v - 0.09, v + 0.09, 0.55, 1.35, "accent")

    def lanai_set_v(u, v):
        _pv(s, u, v, 2.3, 1.35, 3.45, mv=2, mh=3)
        s.box(u - 0.09, u + 0.09, v - 1.15, v + 1.15, 0.55, 1.35, "accent")

    # Front: three casements left of the entry, enclosed wrap lanai
    # between them and the portico, upper windows aligned over both
    for u in (1.7, 3.1, 4.5):
        casement_u(u, -6.3)
        casement_u(u, -6.3, h0=4.0, h1=5.3)
    lanai_set_u(6.9, -6.3)
    casement_u(6.9, -6.3, w=1.5, h0=4.0, h1=5.3)
    # Wrap lanai continues around the east side wall; west gable side
    # gets the living-room French doors + casements (no blank gables)
    lanai_set_v(13.1, -4.6)
    lanai_set_v(13.1, -1.9)
    casement_v(13.1, 1.6); casement_v(13.1, 1.6, h0=4.0, h1=5.3)
    casement_v(13.1, -4.6, h0=4.0, h1=5.3); casement_v(13.1, -1.9, h0=4.0, h1=5.3)
    _pv(s, 0, -3.4, 1.7, 0.3, 3.3, mv=1, mh=4)  # French doors, west side
    casement_v(0, 0.2); casement_v(0, 2.6)
    casement_v(0, -3.4, h0=4.0, h1=5.3); casement_v(0, 0.2, h0=4.0, h1=5.3)
    casement_v(0, 2.6, h0=4.0, h1=5.3)
    # Rear: regular double-hung rhythm both floors
    for u in (1.8, 4.4, 7.0, 9.6, 12.0):
        _pu(s, u, 4.1, 0.95, 1.5, 3.4, mh=1)
        _pu(s, u, 4.1, 0.95, 4.0, 5.3, mh=1)

    def shed_dormer(u, v, face, w):
        """Shed-roof dormer (not gabled): cheeks, sloped cap, casement pair."""
        sgn = 1 if face == "S" else -1
        v_out, v_in = v, v + sgn * 1.7
        s.walls(u - w / 2, u + w / 2, min(v_out, v_in), max(v_out, v_in),
                5.75, 7.05, sides="EW" + ("S" if face == "S" else "N"))
        s.roof_shed_v(u - w / 2, u + w / 2, min(v_out, v_in) - 0.15,
                      max(v_out, v_in) + 0.15,
                      7.05 if face == "S" else 7.55,
                      7.55 if face == "S" else 7.05, over=0.12)
        _pu(s, u, v_out, w * 0.72, 5.95, 6.9, mv=1, mh=2)

    shed_dormer(3.4, -6.05, "S", 1.5)   # small dormer, front left of centre
    shed_dormer(9.6, -6.05, "S", 2.2)   # larger former-balcony dormer
    shed_dormer(3.4, 3.85, "N", 1.5)    # matching rear dormer

    # --- Off-centre entry portico: open, skewed gable, half-timbering ---
    # Plank door with three diminutive keep windows on the diagonal
    _pu(s, 10.0, -6.3, 1.15, 0.35, 3.15, mat="accent", mv=3, bar="accent")
    for k in range(3):
        s.box(9.72 + 0.28 * k, 9.9 + 0.28 * k, -6.42, -6.3,
              2.55 - 0.42 * k, 2.73 - 0.42 * k, "trim")
    for u in (8.75, 11.25):  # hewn timber posts
        s.box(u - 0.15, u + 0.15, -8.55, -8.25, 0.35, 3.15, "accent")
    s.box(8.45, 11.55, -8.7, -8.1, 3.15, 3.4, "accent")  # portico beam
    # Skewed gable roof: ridge offset toward the lanai side, front gable
    # triangle carries curvilinear half-timbering (diagonal strips)
    ridge_u, eave_z, ridge_z = 9.55, 3.4, 5.05
    s.B.roof_quad("roof", (s.T(8.35, -8.85), eave_z), (s.T(8.35, -6.1), eave_z),
                  (s.T(ridge_u, -6.1), ridge_z), (s.T(ridge_u, -8.85), ridge_z))
    s.B.roof_quad("roof", (s.T(11.65, -6.1), eave_z), (s.T(11.65, -8.85), eave_z),
                  (s.T(ridge_u, -8.85), ridge_z), (s.T(ridge_u, -6.1), ridge_z))
    s.B.g.triangle("wall", P(s.T(8.6, -8.55), eave_z), P(s.T(11.4, -8.55), eave_z),
                   P(s.T(ridge_u, -8.55), ridge_z))

    def timber_strip(p, q, w=0.13):
        """Thin half-timber strip on the portico gable plane v=-8.62."""
        (u0, z0), (u1, z1) = p, q
        du, dz = u1 - u0, z1 - z0; L = math.hypot(du, dz)
        nu, nz = -dz / L * w / 2, du / L * w / 2
        s.B.g.quad("accent", P(s.T(u0 + nu, -8.62), z0 + nz),
                   P(s.T(u1 + nu, -8.62), z1 + nz), P(s.T(u1 - nu, -8.62), z1 - nz),
                   P(s.T(u0 - nu, -8.62), z0 - nz), u=1, v=1)

    timber_strip((8.7, 3.5), (11.3, 3.5))
    timber_strip((ridge_u, 3.5), (ridge_u, 4.9))
    timber_strip((8.85, 3.55), (ridge_u - 0.1, 4.55))   # curvilinear pair
    timber_strip((11.15, 3.55), (ridge_u + 0.35, 4.55))
    timber_strip((9.15, 3.5), (9.15, 4.15)); timber_strip((10.7, 3.5), (10.7, 4.0))
    # Scalloped bargeboards: small discs stepped along both gable slopes
    for (u0, z0), (u1, z1) in (((8.45, 3.45), (ridge_u, 5.1)),
                               ((11.55, 3.45), (ridge_u, 5.1))):
        for k in range(6):
            t = k / 5
            s.win(((u0, -8.7), (u1, -8.7)), t, 0.34,
                  z0 + (z1 - z0) * t - 0.17, z0 + (z1 - z0) * t + 0.17, "disc")
    s.steps(((8.6, -8.6), (11.4, -8.6)), 0.5, w=1.9, top=0.35, n=2)

    # Lava-rock foundation: tall dark band + irregular rock blocks on the
    # street face, lattice screening over the foundation openings
    s.band(0, 13.1, -6.3, 4.1, 0, 1.05, mat="accent", off=0.12)
    rocks = [(0.7, 0.15, 1.1), (2.1, 0.55, 0.9), (3.4, 0.1, 1.3), (5.0, 0.5, 1.0),
             (6.4, 0.15, 1.2), (7.9, 0.55, 0.85), (11.9, 0.2, 1.1), (12.6, 0.6, 0.7)]
    for u, z, w in rocks:
        s.box(u - w / 2, u + w / 2, -6.52, -6.38, z, z + 0.42, "accent")
    for u in (2.4, 5.6, 12.2):  # lattice-screened foundation openings
        _pu(s, u, -6.45, 0.85, 0.25, 0.85, mat="trim", mv=3, mh=2, bar="accent")

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 5.6 m / total 8.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
