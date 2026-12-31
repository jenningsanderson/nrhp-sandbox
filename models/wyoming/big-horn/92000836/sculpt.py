#!/usr/bin/env python3
"""Evidence: nomination Section 7 + Photos viewed (bunkhouse south elevation;
oblique with log corner foreground; setting views). ML Ranch = 4 contributing
buildings: bunkhouse (main resource, 1883-95, three log cabins joined by open
breezeways/dogtrots, 88x19 ft, single-story low-pitch gable, board-and-batten
roof over log purlins, east cabin original line camp with long low south
window, center kitchen/mess, west Lovell office/quarters, breezeways open
north+south), blacksmith shop 17x17.5 ft, north cabin 15x17 ft, south cabin
17x16.5 ft. Complex modelled as matched building only (bunkhouse); other
three flagged in README, not modelled.
Match REASSIGNED from first-listed candidate: see README. Bunkhouse candidate
8bd167da 23.59x6.85 m (nomination 26.8x5.8 m, area 162.9 vs 155 m2), long axis
ENE; three square candidates match north cabin/blacksmith/south cabin in
documented relative positions. NRHP point is ~148 m NE of bunkhouse centroid
(boundary/UTM point, not a building point). u ENE along bunkhouse (east cabin
at +u), v NNW. Sculpt origin = footprint ring vertex-mean anchor, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no
photo textures."""
FOOTPRINTS=[
 {'gersId': '8bd167da-24d9-4f16-a6e8-e989c8be07f0', 'version': 4, 'outline': [[-108.1598348, 44.8295068], [-108.15986, 44.8295661], [-108.1601463, 44.8295049], [-108.1601211, 44.8294456], [-108.1598348, 44.8295068]]},
]
import math, sys
from pathlib import Path

REF = "92000836"; NAME = "M L Ranch"
GERS = "8bd167da-24d9-4f16-a6e8-e989c8be07f0"
ANG = 16.7; EAVE = 2.7; TOTAL = 3.95
WALL = [0.48, 0.36, 0.24, 1]; ROOF = [0.55, 0.48, 0.38, 1]  # palette in README
ACCENT = [0.2, 0.18, 0.16, 1]; TEXTURE = "clapboard"
ANCHOR = (-108.15999055, 44.82950585)
WKB = "01030000000100000005000000d0b0bdbb3a0a5bc0a1e760472d6a464011fc6f253b0a5bc065afd2382f6a4640d34444d63f0a5bc096af70372d6a464092f9916c3f0a5bc0d2e7fe452b6a4640d0b0bdbb3a0a5bc0a1e760472d6a4640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    # Stage 5 re-proportion (judge fix 1): nomination 88x19 ft = 26.8x5.8 m
    # (aspect 4.62) vs outline 23.6x6.84 m (3.45). Compromise rooted in the
    # outline: 24.8x6.0 m (aspect 4.13), slight length overhang, narrower
    # than outline. Cabins west 5.3 / centre 6.4 / east 5.5 m (west~east <
    # centre, per interior dims); breezeways 3.96 m (13 ft) + 3.66 m (12 ft).
    CAB = ((-12.4, -7.1), (-3.14, 3.26), (6.92, 12.42))
    HV = 3.0  # half width
    for u0, u1 in CAB:
        s.walls(u0, u1, -HV, HV, 0, EAVE)
    for u in (-7.1, -3.14, 3.26, 6.92):                  # breezeway posts (open N+S)
        for v in (-2.85, 2.85):
            s.column(u, v, 0, EAVE, r=0.14, mat="wall")
    s.roof_gable(-12.4, 12.42, -HV, HV, EAVE, TOTAL, axis="u", over=0.45, gable="wall")
    # Openings (south = -v face, as photographed)
    south = ((-12.4, -HV), (12.42, -HV)); north = ((12.42, HV), (-12.4, HV))
    east = ((12.42, -HV), (12.42, HV)); west = ((-12.4, HV), (-12.4, -HV))
    def U(u): return (u + 12.4) / 24.82
    def UN(u): return (12.42 - u) / 24.82
    s.win(south, U(9.67), 2.6, 1.15, 2.05)               # east cabin long low south window
    s.win(south, U(0.06), 1.05, 0.12, 2.28, "door")      # centre south doorway ONLY (ex-window, S.7)
    s.win(south, U(-9.75), 1.05, 0.1, 2.3, "door")       # west cabin south door (enlarged 6ft8)
    # centre cabin new window in its WEST wall (Section 7), onto breezeway
    s.win(((-3.14, HV), (-3.14, -HV)), 0.5, 0.9, 1.25, 2.15)
    # east cabin north window BOARDED UP: dark recess + pale planks
    strip(north, UN(9.67), 0.95, 1.28, 2.22, mat="accent", off=0.06)
    for i in range(3):
        strip(north, UN(9.67), 1.0, 1.34 + i * 0.3, 1.52 + i * 0.3, mat="trim", off=0.1)
    s.win(north, UN(0.06), 0.9, 1.3, 2.2)                # centre north window
    s.win(north, UN(-9.75), 0.9, 1.3, 2.2)               # west north window
    # covered willow-chimney opening, east wall: small dark sawn opening
    strip(east, 0.5, 1.05, 0.55, 1.95, mat="trim", off=0.06)
    strip(east, 0.5, 0.88, 0.65, 1.85, mat="accent", off=0.1)
    for u, sgn in ((-7.1, 1), (-3.14, -1), (3.26, 1), (6.92, -1)):  # dogtrot doors
        seg = ((u, -HV), (u, HV)) if sgn > 0 else ((u, HV), (u, -HV))
        s.win(seg, 0.5, 1.0, 0.15, 2.2, "door")
    # Log courses on ALL faces incl. gable + breezeway end walls (fix 3)
    def courses(seg, t0, wdt):
        for i in range(7):
            strip(seg, t0, wdt, 0.38 + i * 0.34, 0.43 + i * 0.34, mat="accent", off=0.05)
    for u0, u1 in CAB:
        courses(south, U((u0 + u1) / 2), (u1 - u0) - 0.15)
        courses(north, UN((u0 + u1) / 2), (u1 - u0) - 0.15)
        for u in (u0, u1):                              # end walls
            seg = ((u, -HV), (u, HV)) if u == u1 else ((u, HV), (u, -HV))
            courses(seg, 0.5, 2 * HV - 0.15)
        s.band(u0, u1, -HV, HV, 0, 0.3, mat="accent", off=0.08)  # sill-log foundation
        for u in (u0, u1):                              # corner notching / log ends
            for v in (-HV, HV):
                for i in range(6):
                    du = 0.3 if i % 2 == 0 else 0.14
                    dv = 0.14 if i % 2 == 0 else 0.3
                    s.box(u - du, u + du, v - dv, v + dv,
                          0.28 + i * 0.42, 0.46 + i * 0.42, "wall")
    # Board-and-batten roof: seams following both slopes + purlin ends
    for i in range(17):
        u = -12.0 + i * 1.5
        for sgn in (-1, 1):
            s.B.roof_quad("accent", (s.T(u, sgn * (HV + 0.45)), EAVE + 0.03),
                          (s.T(u + 0.09, sgn * (HV + 0.45)), EAVE + 0.03),
                          (s.T(u + 0.09, 0), TOTAL + 0.03), (s.T(u, 0), TOTAL + 0.03))
    for u, sgn in ((-12.4, -1), (12.42, 1)):             # purlin ends at gables
        for v in (-2.2, -1.1, 0, 1.1, 2.2):
            h = TOTAL - (TOTAL - EAVE) * abs(v) / HV - 0.18
            s.box(min(u, u + sgn * 0.55), max(u, u + sgn * 0.55),
                  v - 0.09, v + 0.09, h - 0.09, h + 0.09, "accent")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Bunkhouse only (main resource of 4-building complex): log eave 2.7 m, low-pitch gable ridge 3.95 m; photo proportion, sod/board roof pitch.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "heldReason": 'stage-5 fix round pending independent re-judge; COMPLEX-PARTIAL bunkhouse only, other 3 contributing buildings unmodelled; bunkhouse reassigned to long candidate 8bd167da in 4-building complex (other 3 candidates = other contributing buildings, not modelled); NRHP point ~148 m NE is boundary point; anchor unverified'}))
