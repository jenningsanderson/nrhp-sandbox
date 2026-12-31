#!/usr/bin/env python3
"""US Post Office--Kemmerer Main, Sapphire Ave. and Cedar St., Kemmerer (87000786).
Evidence read/seen: nomination Section 7 + photos (see README). 1936 two-story red-brick neoclassical post office on raised reinforced-concrete basement, flat built-up roof, symmetrical 5-bay north facade, centred entry with sandstone Gibbs surround approached by 11 concrete steps, flanking Palladian/semicircular-arched windows, 5 flat-arched second-floor windows, brick corner quoins, sandstone belt course/water table, sandstone entablature + projecting cornice, solid brick parapet with sandstone coping, flowered festoons, 1942 entry porch NW corner. Photos: arched 1st-floor windows with panels below, inscription frieze, side elevation 4 arched + 4 flat windows, small NW porch.
Match: Top candidate accepted: Overture name United States Post Office, 0.8 m from NRHP point, 19.8x18.8 m / 372 m2, height 6.33 m in Overture (understates 2-story+basement); plan matches 5-bay facade proportion in photos. Anchor unverified.
Local frame u at 26 deg from east. Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '42de4bad-b862-4fbe-bbdc-aa09ea15ac42', 'version': 2, 'outline': [[-110.5390375, 41.7943181], [-110.5391352, 41.7944697], [-110.5393503, 41.7943926], [-110.5392526, 41.794241], [-110.5390375, 41.7943181]]},
]
import math, sys
from pathlib import Path
REF = "87000786"; NAME = "US Post Office--Kemmerer Main"
GERS = "42de4bad-b862-4fbe-bbdc-aa09ea15ac42"
ANG = 26; EAVE = 9.5; TOTAL = 10.35
WALL = [0.58, 0.3, 0.24, 1]; ROOF = [0.35, 0.33, 0.31, 1]; ACCENT = [0.2, 0.2, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-110.5391939, 41.794355350000004)
WKB = "01030000000100000005000000547424977fa25bc0780f2b37ace54440d607ed3081a25bc0db94e12eb1e544409ee51eb784a25bc09b971ea8aee544401c52561d83a25bc0381268b0a9e54440547424977fa25bc0780f2b37ace54440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    def palladian(seg, t, w=2.3):
        # sandstone surround, central arched light, narrow sidelights, panel below
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        r_ = w / 2; spring = 5.5 - r_
        outline = [(-.5, 1.95), (.5, 1.95), (.5, spring)] + [
            (0.5 * math.cos(math.pi * i / 8), spring + r_ * math.sin(math.pi * i / 8))
            for i in range(1, 9)] + [(-.5, spring)]
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, outline, "wall", 0.02)  # brick surround field
        s.win(seg, t, w * 0.4, 2.55, 5.35, "arch")             # central arched light
        for d in (-w * 0.35, w * 0.35):
            s.win(seg, t + d / L, w * 0.17, 2.55, 4.55)        # sidelights
        strip(seg, t, w * 0.92, 2.02, 2.48, mat="wall")        # panel below
        strip(seg, t, w * 0.92, 2.48, 2.56)                    # panel rail / sill
    s.walls(-9.9, 9.9, -9.4, 9.4, 0, 1.3, mat="roof")          # concrete-grey raised basement
    s.walls(-9.9, 9.9, -9.4, 9.4, 1.3, 8.9)                    # two brick stories
    s.band(-9.9, 9.9, -9.4, 9.4, 8.82, 9.42, mat="trim", off=0.26)  # deep sandstone entablature
    s.band(-9.9, 9.9, -9.4, 9.4, 9.42, 9.62, mat="trim", off=0.38)  # projecting cornice
    s.band(-9.9, 9.9, -9.4, 9.4, 9.62, 10.2, mat="wall", off=0.04)  # solid brick parapet
    s.box(-9.7, 9.7, -9.2, 9.2, 9.55, 9.72, "roof")            # flat built-up roof behind parapet
    s.band(-9.9, 9.9, -9.4, 9.4, 1.25, 1.55, mat="trim", off=0.10)  # water table
    s.band(-9.9, 9.9, -9.4, 9.4, 10.15, 10.35, mat="trim", off=0.10)  # parapet coping
    F = ((-9.9, 9.4), (9.9, 9.4))                              # north facade, 5 bays
    for u in (-7.6, -3.8, 3.8, 7.6):
        palladian(F, (u + 9.9) / 19.8)
    for u in (-7.6, -3.8, 0, 3.8, 7.6):
        s.win(F, (u + 9.9) / 19.8, 1.35, 6.35, 8.55)           # flat-arched 2nd floor
        strip(F, (u + 9.9) / 19.8, 1.6, 8.58, 8.74)            # flat arch head
    # inscription frieze on the entablature front + letter ticks
    strip(F, 0.5, 15.5, 8.98, 9.34, mat="trim", off=0.3)
    for i in range(30):
        strip(F, 0.14 + i * 0.0245, 0.22, 9.06, 9.27, mat="accent", off=0.34)
    for u in (-5.7, -1.9, 1.9, 5.7):                           # flowered festoon reliefs
        t = (u + 9.9) / 19.8
        strip(F, t, 1.5, 7.55, 8.15, mat="trim")
        s.win(F, t, 0.55, 7.68, 8.02, "disc", mat="wall")      # swag medallion
    # Gibbs surround: rusticated jamb blocks, moulded lintel, pediment
    for du in (-1.32, 1.32):
        for i in range(5):
            off = 0.5 if i % 2 else 0.34
            s.box(du - 0.3, du + 0.3, 9.4, 9.4 + off, 1.35 + i * 0.72, 1.98 + i * 0.72, "trim")
    s.box(-1.72, 1.72, 9.4, 9.92, 4.95, 5.38, "trim")          # lintel
    s.box(-0.22, 0.22, 9.4, 9.98, 4.55, 5.38, "trim")          # tripart keystone
    for v in (9.42, 10.02):                                    # triangular pediment faces
        s.B.g.triangle("trim", P(s.T(-1.95, v), 5.38), P(s.T(1.95, v), 5.38), P(s.T(0, v), 6.28))
    s.B.g.quad("trim", P(s.T(-1.95, 9.42), 5.38), P(s.T(0, 9.42), 6.28),
               P(s.T(0, 10.02), 6.28), P(s.T(-1.95, 10.02), 5.38))
    s.B.g.quad("trim", P(s.T(0, 9.42), 6.28), P(s.T(1.95, 9.42), 5.38),
               P(s.T(1.95, 10.02), 5.38), P(s.T(0, 10.02), 6.28))
    s.win(F, 0.5, 1.9, 1.35, 4.55, "door")                     # double doors
    for d in (-0.48, 0.48):                                    # 6-light door panels
        for h in (2.0, 2.9, 3.8):
            strip(F, 0.5 + d / 19.8, 0.72, h, h + 0.62, mat="trim", off=0.2)
    s.win(F, 0.5, 1.9, 4.62, 4.92)                             # transom lights
    s.steps(F, 0.5, w=3.2, top=1.35, n=11)                     # 11 concrete steps
    s.box(-1.7, 1.7, 9.4, 10.15, 1.22, 1.38, "trim")           # landing
    for du in (-1.78, 1.78):                                   # wrought-iron balustrades
        s.rail(((du, 9.6), (du, 13.4)), 0.15, 1.05, n=11)
    for u0, sgn in ((-9.9, 1), (9.9, -1)):                     # side elevations
        seg = ((u0, -9.4), (u0, 9.4)) if sgn > 0 else ((u0, 9.4), (u0, -9.4))
        for v in (-6.6, -2.2, 2.2, 6.6):
            t = (v - seg[0][1]) / (seg[1][1] - seg[0][1])
            palladian(seg, t, w=2.0)
            s.win(seg, t, 1.25, 6.35, 8.55)
            s.win(seg, t, 1.0, 0.32, 1.08)                     # basement windows (photos)
    Bk = ((9.9, -9.4), (-9.9, -9.4))                           # rear: evidenced bays, no invented loading door
    for u in (-7.6, -3.8, 3.8, 7.6):
        palladian(Bk, (9.9 - u) / 19.8, w=2.0)
        s.win(Bk, (9.9 - u) / 19.8, 1.0, 0.32, 1.08)
    for u in (-7.6, -3.8, 0, 3.8, 7.6):
        s.win(Bk, (9.9 - u) / 19.8, 1.3, 6.35, 8.55)
    s.win(Bk, 0.5, 1.2, 1.35, 3.6, "door")                     # plain rear door
    for u in (-7.6, -3.8, 3.8, 7.6):                           # front basement windows
        s.win(F, (u + 9.9) / 19.8, 1.0, 0.32, 1.08)
    # flush alternating brick quoins (not protruding log-notching blocks)
    for (u, v) in [(-9.9, -9.4), (-9.9, 9.4), (9.9, -9.4), (9.9, 9.4)]:
        for i in range(7):
            w = 0.5 if i % 2 else 0.34
            s.box(u - w / 2, u + w / 2, v - 0.18, v + 0.18, 1.6 + i * 1.04, 2.12 + i * 1.04, "wall")
    # 1942 NW entry porch: recessed bay against west wall, flat roof on
    # posts, only the roof/posts project (inside the footprint line)
    W = ((-9.9, 8.2), (-9.9, 4.6))
    strip(W, 0.5, 3.4, 0.1, 3.85, mat="accent", off=0.02)       # shadowed recess
    s.win(W, 0.5, 1.15, 0.35, 3.1, "door")
    s.box(-10.42, -9.82, 4.55, 8.25, 3.85, 4.08, "trim")       # flat porch roof
    for v in (4.85, 7.95):
        s.column(-10.28, v, 0, 3.85, r=0.1)
    s.steps(W, 0.5, w=1.8, top=0.35, n=3)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Red brick, sandstone trim/entablature/coping, dark openings, flat tar roof. Basement to 1.3 m, 1st floor arches to 5.4 m, 2nd floor to 8.6 m, entablature 9.5 m, parapet coping 10.35 m (photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge", "heldReason": "pending-rejudge after stage-5 fix; Top candidate accepted: Overture name United States Post Office, 0.8 m from NRHP point, 19.8x18.8 m / 372 m2, height 6.33 m in Overture (understates 2-story+basement); plan matches"}))
